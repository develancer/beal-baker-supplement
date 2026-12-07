#include <algorithm>
#include <array>
#include <charconv>
#include <cstdint>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <memory>
#include <numeric>
#include <openssl/evp.h>
#include <sstream>
#include <stdexcept>
#include <string>
#include <string_view>
#include <vector>

namespace {
using Word = unsigned long;
using Wide = unsigned __int128;
static_assert(sizeof(Word) == 8);
constexpr Word prime_cap = 761;

void require(bool condition, std::string_view message) {
    if (!condition) throw std::runtime_error(std::string(message));
}

bool decimal(std::string_view text) {
    return !text.empty() && (text.size() == 1 || text.front() != '0') &&
           std::all_of(text.begin(), text.end(), [](char c) { return '0' <= c && c <= '9'; });
}

Word word(std::string_view text) {
    require(decimal(text), "noncanonical decimal input");
    Word value = 0;
    const auto parsed = std::from_chars(text.data(), text.data() + text.size(), value);
    require(parsed.ec == std::errc{} && parsed.ptr == text.data() + text.size(), "word outside range");
    return value;
}

mpz_class integer(std::string_view text) {
    require(decimal(text), "noncanonical integer input");
    return mpz_class(std::string(text), 10);
}

mpz_class power(const mpz_class& value, unsigned degree) {
    mpz_class result;
    mpz_pow_ui(result.get_mpz_t(), value.get_mpz_t(), degree);
    return result;
}

Wide wide(const mpz_class& value) {
    require(value >= 0 && mpz_sizeinbase(value.get_mpz_t(), 2) <= 128, "wide value out of range");
    Wide result = 0;
    mpz_export(&result, nullptr, 1, sizeof(result), 0, 0, value.get_mpz_t());
    return result;
}

mpz_class integer(Wide value) {
    mpz_class result;
    mpz_import(result.get_mpz_t(), 1, 1, sizeof(value), 0, 0, &value);
    return result;
}

std::string digits(Wide value) {
    std::string result;
    do {
        result.push_back('0' + value % 10);
        value /= 10;
    } while (value);
    std::reverse(result.begin(), result.end());
    return result;
}

Word mulmod(Word a, Word b, Word modulus) {
    return (Wide(a) * b) % modulus;
}

Word powmod(Word value, Word exponent, Word modulus) {
    Word result = 1;
    while (exponent) {
        if (exponent % 2) result = mulmod(result, value, modulus);
        value = mulmod(value, value, modulus);
        exponent /= 2;
    }
    return result;
}

Word inverse(Word residue, Word modulus) {
    mpz_class a(residue), m(modulus), result;
    require(mpz_invert(result.get_mpz_t(), a.get_mpz_t(), m.get_mpz_t()) != 0, "CRT nonunit");
    return result.get_ui();
}

bool prime(Word n) {
    for (Word p = 2; p * p <= n; ++p)
        if (n % p == 0) return false;
    return n >= 2;
}

struct Divisor {
    Word value;
    std::vector<Word> factors;
};

struct Pivot {
    mpz_class value, powered;
    std::string label;
    bool fits_word;
};

std::vector<Divisor> read_divisors(const char* path, const mpz_class& height) {
    std::ifstream input(path);
    require(input.good(), "cannot open divisor input");
    std::vector<Divisor> result;
    std::string line;
    while (std::getline(input, line)) {
        std::istringstream row(line);
        std::string token;
        require(bool(row >> token), "empty divisor row");
        Divisor item{word(token), {}};
        Word product = 1;
        while (row >> token) {
            const Word p = word(token);
            require(7 <= p && p <= prime_cap && prime(p), "nontame factor");
            require(item.factors.empty() || item.factors.back() < p, "unordered prime factors");
            require(product <= item.value / p, "factor product exceeds divisor");
            product *= p;
            item.factors.push_back(p);
        }
        require(!item.factors.empty() && product == item.value, "incorrect divisor factorization");
        require(result.empty() || result.back().value < item.value, "unordered divisors");
        require(power(mpz_class(item.value), 15) > height, "divisor fails strict height cutoff");
        result.push_back(std::move(item));
    }
    require(input.eof() && !result.empty(), "incomplete divisor input");
    return result;
}

std::vector<Pivot> read_pivots(const char* path, unsigned degree) {
    std::ifstream input(path);
    require(input.good(), "cannot open pivot input");
    std::vector<Pivot> result;
    std::string line;
    while (std::getline(input, line)) {
        auto value = integer(line);
        require(value > 0 && (result.empty() || result.back().value < value), "nonpositive or unordered pivot");
        auto powered = power(value, degree);
        const bool fits_word = value.fits_ulong_p();
        result.push_back({std::move(value), std::move(powered), line, fits_word});
    }
    require(input.eof() && !result.empty(), "incomplete pivot input");
    return result;
}

class Sha256 {
    std::unique_ptr<EVP_MD_CTX, decltype(&EVP_MD_CTX_free)> context_{EVP_MD_CTX_new(), EVP_MD_CTX_free};

public:
    Sha256() {
        require(context_ && EVP_DigestInit_ex(context_.get(), EVP_sha256(), nullptr) == 1, "SHA-256 initialization");
    }

    void add(std::string_view line) {
        require(EVP_DigestUpdate(context_.get(), line.data(), line.size()) == 1, "SHA-256 update");
    }

    std::string finish() {
        std::array<unsigned char, 32> bytes{};
        unsigned size = 0;
        require(EVP_DigestFinal_ex(context_.get(), bytes.data(), &size) == 1 && size == bytes.size(),
                "SHA-256 finalization");
        const std::string hex = "0123456789abcdef";
        std::string result;
        for (auto v : bytes) {
            result.push_back(hex[v >> 4]);
            result.push_back(hex[v & 15]);
        }
        return result;
    }
};

struct RootRow {
    std::array<Word, 5> values{};
    unsigned size = 0;
};

struct Component {
    Word modulus;
    std::vector<RootRow> rows;
};

Component lift_components(Word p, unsigned degree, const std::vector<Pivot>& pivots) {
    const unsigned precision = 15 / degree;
    const Word modulus = power(mpz_class(p), precision).get_ui();
    std::vector<RootRow> seeds(p);
    std::vector<Word> inverse_derivative(p);
    for (Word r = 1; r < p; ++r) {
        auto& row = seeds[powmod(r, degree, p)];
        require(row.size < row.values.size(), "too many field roots");
        row.values[row.size++] = r;
        inverse_derivative[r] = powmod(mulmod(degree, powmod(r, degree - 1, p), p), p - 2, p);
    }
    Component result{modulus, {}};
    result.rows.reserve(pivots.size());
    for (const auto& pivot : pivots) {
        const Word target = mpz_fdiv_ui(pivot.powered.get_mpz_t(), modulus);
        auto row = seeds[target % p];
        for (unsigned i = 0; i < row.size; ++i) {
            Word root = row.values[i];
            const Word slope = inverse_derivative[root];
            for (Word place = p; place < modulus; place *= p) {
                const Word next = place * p;
                const Word gap = (target % next + next - powmod(root, degree, next)) % next;
                require(gap % place == 0, "incorrect lower Hensel digit");
                root += place * mulmod(gap / place, slope, p);
            }
            row.values[i] = root;
        }
        result.rows.push_back(row);
    }
    return result;
}

struct CRTStep {
    const Component* component;
    Wide prefix;
    Word inverse_prefix;
};

using ComponentCache = std::array<std::unique_ptr<Component>, prime_cap + 1>;

std::vector<CRTStep> crt_steps(const Divisor& divisor, unsigned degree, const std::vector<Pivot>& pivots,
                               ComponentCache& cache, Wide modulus) {
    std::vector<CRTStep> steps;
    Wide prefix = 1;
    for (Word p : divisor.factors) {
        if (!cache[p]) cache[p] = std::make_unique<Component>(lift_components(p, degree, pivots));
        const Word mod = cache[p]->modulus;
        steps.push_back({cache[p].get(), prefix, inverse(prefix % mod, mod)});
        require(prefix <= modulus / mod, "CRT prefix overflow");
        prefix *= mod;
    }
    require(prefix == modulus, "CRT did not exhaust divisor factors");
    return steps;
}

void restore_roots(const std::vector<CRTStep>& steps, std::size_t pivot, std::vector<Wide>& roots,
                   std::vector<Wide>& buffer) {
    roots.clear();
    for (const auto& step : steps)
        if (step.component->rows[pivot].size == 0) return;
    roots.push_back(0);
    for (const auto& step : steps) {
        const Word m = step.component->modulus;
        const auto& row = step.component->rows[pivot];
        buffer.clear();
        for (Wide x : roots) {
            const Word reduced = x % m;
            for (unsigned i = 0; i < row.size; ++i) {
                const Word gap = (row.values[i] + m - reduced) % m;
                buffer.push_back(x + step.prefix * mulmod(gap, step.inverse_prefix, m));
            }
        }
        roots.swap(buffer);
    }
}

bool coprime(const mpz_class& a, const mpz_class& b) {
    mpz_class g;
    mpz_gcd(g.get_mpz_t(), a.get_mpz_t(), b.get_mpz_t());
    return g == 1;
}

bool report_witness(const Pivot& b, Wide candidate, unsigned degree, int sign, Word divisor,
                    const mpz_class& lower, const mpz_class& upper) {
    if (b.powered > upper) return false;
    const auto opposite = integer(candidate);
    const auto unit_power = power(opposite, degree);
    mpz_class missing, actual_height;
    unsigned placement;
    if (sign < 0) {
        missing = unit_power + b.powered;
        actual_height = missing;
        placement = degree == 3 ? 0 : 2;
    } else if (unit_power > b.powered) {
        missing = unit_power - b.powered;
        actual_height = unit_power;
        placement = degree == 3 ? 2 : 0;
    } else {
        missing = b.powered - unit_power;
        actual_height = b.powered;
        placement = 1;
    }
    if (missing == 0 || actual_height <= lower || actual_height > upper) return false;
    mpz_class marked;
    if (mpz_root(marked.get_mpz_t(), missing.get_mpz_t(), 15 / degree) == 0) return false;
    require(mpz_divisible_ui_p(marked.get_mpz_t(), divisor) != 0, "reconstructed base missed carrier");
    if (!(coprime(marked, b.value) && coprime(opposite, b.value) && coprime(marked, opposite))) return false;
    const auto& a = degree == 3 ? marked : opposite;
    const auto& c = degree == 3 ? opposite : marked;
    std::cout << "W " << divisor << ' ' << b.label << ' ' << degree << ' ' << sign << ' ' << placement
              << ' ' << a << ' ' << c << '\n';
    return true;
}

struct Totals {
    std::uint64_t coprime = 0, roots = 0, plus = 0, minus = 0, witnesses = 0;
};

void search(const Divisor& divisor, unsigned degree, const std::vector<Pivot>& pivots,
            const mpz_class& lower, const mpz_class& upper, Wide cap, ComponentCache& components,
            bool dump) {
    const Wide modulus = wide(power(mpz_class(divisor.value), 15 / degree));
    require(cap < modulus, "opposite-coordinate cap not below modulus");
    const auto steps = crt_steps(divisor, degree, pivots, components, modulus);
    Totals counts;
    Sha256 digest;
    std::vector<Wide> roots, buffer;
    for (std::size_t i = 0; i < pivots.size(); ++i) {
        const auto& b = pivots[i];
        const Word reduced = b.fits_word ? b.value.get_ui() : mpz_fdiv_ui(b.value.get_mpz_t(), divisor.value);
        if (std::gcd(reduced, divisor.value) != 1) continue;
        ++counts.coprime;
        restore_roots(steps, i, roots, buffer);
        counts.roots += roots.size();
        if (roots.empty()) continue;
        const bool possible = std::any_of(roots.begin(), roots.end(), [&](Wide root) {
            return root <= cap || modulus - root <= cap;
        });
        if (!possible) continue;
        std::sort(roots.begin(), roots.end());
        const auto emit = [&](Wide x, int sign) {
            require(x != 0 && x < modulus, "nonunit reconstructed CRT class");
            const std::string row = b.label + ' ' + std::to_string(degree) + ' ' + std::to_string(sign) +
                                    ' ' + digits(x) + '\n';
            digest.add(row);
            if (dump) std::cout << "P " << divisor.value << ' ' << row;
            counts.witnesses += report_witness(b, x, degree, sign, divisor.value, lower, upper);
        };
        for (Wide x : roots) {
            if (x > cap) break;
            emit(x, 1);
            ++counts.plus;
        }
        for (auto at = roots.rbegin(); at != roots.rend(); ++at) {
            const Wide x = modulus - *at;
            if (x > cap) break;
            emit(x, -1);
            ++counts.minus;
        }
    }
    std::cout << "C " << divisor.value << ' ' << degree << ' ' << pivots.size() << ' ' << counts.coprime
              << ' ' << counts.roots << ' ' << counts.plus << ' ' << counts.minus << ' ' << counts.witnesses
              << ' ' << digest.finish() << '\n';
}
}

int main(int argc, char** argv) try {
    if (argc == 2 && std::string_view(argv[1]) == "--version") {
        std::cout << "GMP " << gmp_version << '\n';
        return 0;
    }
    const bool dump = argc == 7 && std::string_view(argv[6]) == "--dump";
    require(argc == 6 || dump, "expected divisors.tsv pivots.tsv q lower upper [--dump]");
    const Word q = word(argv[3]);
    require(q == 1 || q == 11, "unsupported pivot exponent");
    const auto lower = integer(argv[4]);
    const auto upper = integer(argv[5]);
    require(lower < upper, "empty height band");
    const auto divisors = read_divisors(argv[1], upper);
    const auto pivots = read_pivots(argv[2], q);
    std::array<ComponentCache, 2> caches;
    std::array<Wide, 2> caps;
    const std::array<unsigned, 2> degrees{3, 5};
    for (std::size_t i = 0; i < degrees.size(); ++i) {
        mpz_class cap;
        mpz_root(cap.get_mpz_t(), upper.get_mpz_t(), degrees[i]);
        caps[i] = wide(cap);
    }
    std::ios::sync_with_stdio(false);
    for (const auto& divisor : divisors)
        for (std::size_t i = 0; i < degrees.size(); ++i)
            search(divisor, degrees[i], pivots, lower, upper, caps[i], caches[i], dump);
    return 0;
} catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 2;
}
