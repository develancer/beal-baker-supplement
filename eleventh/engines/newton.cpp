#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <gmpxx.h>
#include <iomanip>
#include <iostream>
#include <memory>
#include <numeric>
#include <openssl/evp.h>
#include <sstream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace {
using U64 = std::uint64_t;
using U128 = __uint128_t;
using I128 = __int128_t;
using Big = mpz_class;

constexpr unsigned PrimeCap = 761;

void require(bool valid, const char* message) {
    if (!valid)
        throw std::runtime_error(message);
}

template <class Int>
Int power(Int x, unsigned degree) {
    Int result = 1;
    while (degree-- != 0)
        result *= x;
    return result;
}

U64 power_mod(U64 x, unsigned exponent, U64 mod) {
    U64 result = 1;
    while (exponent != 0) {
        if ((exponent & 1) != 0)
            result = U128(result) * x % mod;
        x = U128(x) * x % mod;
        exponent >>= 1;
    }
    return result;
}

U64 inverse(U64 element, U64 modulus) {
    I128 a = element % modulus, b = modulus, x = 1, y = 0;
    while (b != 0) {
        const I128 quotient = a / b;
        const I128 remainder = a - quotient * b;
        a = b;
        b = remainder;
        const I128 next = x - quotient * y;
        x = y;
        y = next;
    }
    require(a == 1, "inverse of a nonunit");
    return (x % I128(modulus) + modulus) % modulus;
}

bool coprime(const Big& a, const Big& b) {
    Big common;
    mpz_gcd(common.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
    return common == 1;
}

U64 residue_of(const Big& n, U64 mod) {
    return mpz_fdiv_ui(n.get_mpz_t(),mod);
}

std::string decimal(U128 x) {
    std::array<char, 40> storage{};
    auto ptr = storage.end();
    do {
        *--ptr = '0' + x % 10;
        x /= 10;
    } while (x != 0);
    return std::string(ptr,storage.end());
}

Big widen(U128 n) {
    const Big top(U64(n >> 64));
    return (top << 64) + U64(n);
}

U128 narrow(const Big& n) {
    require(n >= 0 && mpz_sizeinbase(n.get_mpz_t(),2) <= 128,"exact root width");
    std::array<U64,2> words{};
    std::size_t written = 0;
    mpz_export(words.data(),&written,-1,sizeof(U64),0,0,n.get_mpz_t());
    return (U128(words[1]) << 64) | words[0];
}

U128 floor_root(const Big& n, unsigned exponent) {
    if (n == 0)
        return 0;
    Big x = Big(1) << ((mpz_sizeinbase(n.get_mpz_t(),2) + exponent - 1) / exponent);
    for (;;) {
        const Big next = ((exponent-1)*x + n / power(x, exponent-1)) / exponent;
        if (next >= x) {
            require(power(x,exponent) <= n && n < power(Big(x+1),exponent),
                    "invalid integer root bracket");
            return narrow(x);
        }
        x = next;
    }
}

class Digest {
    std::unique_ptr<EVP_MD_CTX, decltype(&EVP_MD_CTX_free)> context_{EVP_MD_CTX_new(),EVP_MD_CTX_free};
public:
    Digest() {
        require(context_ && EVP_DigestInit_ex(context_.get(),EVP_sha256(),nullptr) == 1,
                "initialize digest");
    }
    void add(const std::string& line) {
        require(EVP_DigestUpdate(context_.get(),line.data(),line.size()) == 1,"digest update");
    }
    std::string finish() {
        unsigned length = 0;
        std::array<unsigned char,EVP_MAX_MD_SIZE> output{};
        require(EVP_DigestFinal_ex(context_.get(),output.data(),&length) == 1 && length == 32,
                "finalize digest");
        std::ostringstream result;
        result << std::hex << std::setfill('0');
        for (unsigned i = 0; i < length; ++i)
            result << std::setw(2) << unsigned(output[i]);
        return result.str();
    }
};

struct Divisor {
    U64 value;
    std::vector<unsigned> primes;
};

bool prime(unsigned p) {
    for (unsigned d = 2; d*d <= p; ++d)
        if (p % d == 0)
            return false;
    return p >= 2;
}

std::vector<Divisor> read_divisors(const std::string& path, const Big& height) {
    std::ifstream file(path);
    require(bool(file),"open divisor bank");
    std::string line;
    std::vector<Divisor> bank;
    while (std::getline(file,line)) {
        Divisor row{};
        std::istringstream input(line);
        require(bool(input >> row.value) && row.value > 0,"invalid divisor");
        unsigned q = 0, previous = 5;
        U64 product = 1;
        while (input >> q) {
            require(q > previous && q <= PrimeCap && prime(q) && product <= row.value/q,
                    "invalid divisor factors");
            row.primes.push_back(q);
            previous = q;
            product *= q;
        }
        require(input.eof() && product == row.value && power(Big(product),15) > height,
                "invalid factor product or height");
        require(!row.primes.empty(),"empty divisor support");
        const Big sum_bound = row.primes.size() * power(Big(row.value),5);
        require(mpz_sizeinbase(sum_bound.get_mpz_t(),2) <= 128,"CRT accumulator width");
        require(bank.empty() || bank.back().value < row.value,"unordered divisors");
        bank.push_back(std::move(row));
    }
    require(!bank.empty() && file.eof(),"empty or invalid divisor bank");
    return bank;
}

std::vector<Big> read_pivots(const std::string& path) {
    std::ifstream file(path);
    require(bool(file),"open pivot bank");
    std::vector<Big> b;
    Big next = 0;
    while (file >> next) {
        require(next > 0 && mpz_sizeinbase(next.get_mpz_t(),2) <= 256 &&
                (b.empty() || b.back() < next),"invalid pivot");
        b.push_back(next);
    }
    require(!b.empty() && file.eof(),"empty or invalid pivot bank");
    return b;
}

struct LocalRoots {
    std::array<U64,5> values{};
    unsigned size = 0;
};

struct LocalTable {
    U64 modulus;
    std::vector<LocalRoots> unit_roots;
};

LocalTable root_of_base(unsigned prime, unsigned exponent, unsigned b_exponent,
                        const std::vector<Big>& pivots) {
    const unsigned order = prime-1, depth = 15/exponent;
    std::vector<unsigned> logs(prime);
    std::vector<unsigned> powers(order);
    for (unsigned generator = 2; generator < prime; ++generator) {
        unsigned current = 1;
        unsigned size = 0;
        do {
            logs[current] = size;
            powers[size++] = current;
            current = (current*generator) % prime;
        } while (current != 1);
        if (size == order)
            break;
    }
    const unsigned multiplicity = std::gcd(order,exponent);
    const unsigned reduced_order = order/multiplicity;
    const unsigned inv_exp = inverse(exponent/multiplicity,reduced_order);
    std::array<U64,6> powers_prime{1};
    for (unsigned i = 1; i <= depth; ++i)
        powers_prime[i] = powers_prime[i-1]*prime;
    const U64 modulus = powers_prime[depth];
    LocalTable table{modulus,std::vector<LocalRoots>(pivots.size())};

    for (std::size_t i = 0; i < pivots.size(); ++i) {
        const Big& b = pivots[i];
        const unsigned residue = residue_of(b,prime);
        if (residue == 0 || logs[residue] % multiplicity != 0)
            continue;
        const unsigned first = ((logs[residue]/multiplicity)*inv_exp) % reduced_order;
        LocalRoots& output = table.unit_roots[i];
        for (unsigned k = 0; k < multiplicity; ++k) {
            U64 y = powers[first+k*reduced_order];
            for (unsigned precision = 1; precision < depth; precision *= 2) {
                const U64 next_mod = powers_prime[std::min(depth,2*precision)];
                const U64 residual = (power_mod(y,exponent,next_mod) + next_mod - residue_of(b,next_mod)) % next_mod;
                const U64 derivative = (exponent*power_mod(y,exponent-1,next_mod)) % next_mod;
                const U64 adjustment = U128(residual)*inverse(derivative,next_mod) % next_mod;
                y = (y + next_mod - adjustment) % next_mod;
            }
            require(power_mod(y,exponent,modulus) == residue_of(b,modulus),"Newton lifting failure");
            output.values[output.size++] = power_mod(y,b_exponent,modulus);
        }
    }
    return table;
}

struct CRTComponent {
    const LocalTable* table;
    U128 quotient;
    U64 inverse;
};

struct Counts {
    U64 coprime = 0, roots = 0, plus = 0, minus = 0, witnesses = 0;
};

struct Spec {
    unsigned b_exponent;
    Big lower, upper;
    bool dump;
};

void check_witness(const Spec& spec, unsigned exponent, const Big& b, U64 d,
                   U128 unit, const Big& single, const Big& marked_scale,
                   int sign, Counts& counts) {
    const Big unit_value = power(widen(unit),exponent);
    const bool bigger = unit_value > single;
    Big value, height;
    unsigned chart;
    if (sign < 0) {
        value = unit_value + single;
        height = value;
        chart = exponent == 3 ? 0 : 2;
    } else {
        value = bigger ? Big(unit_value-single) : Big(single-unit_value);
        height = bigger ? unit_value : single;
        chart = bigger ? (exponent == 3 ? 2 : 0) : 1;
    }
    if (value == 0 || height <= spec.lower || height > spec.upper)
        return;
    const Big normalized = value / marked_scale;
    require(normalized*marked_scale == value,"CRT root failed integral quotient");
    const unsigned degree = 15/exponent;
    const U128 reduced = floor_root(normalized,degree);
    if (reduced == 0 || power(widen(reduced),degree) != normalized)
        return;
    const U128 other = U128(d)*reduced;
    const U128 a = exponent == 3 ? other : unit, c = exponent == 3 ? unit : other;
    if (!coprime(widen(a),b) || !coprime(widen(c),b) || !coprime(widen(a),widen(c)))
        return;
    ++counts.witnesses;
    std::cout << "W " << d << ' ' << b << ' ' << exponent << ' ' << sign << ' ' << chart
              << ' ' << decimal(a) << ' ' << decimal(c) << '\n';
}

void check_divisor(const Spec& spec, const Divisor& divisor, unsigned exponent,
                   const std::vector<Big>& pivots, const std::vector<Big>& powered,
                   const std::array<LocalTable,PrimeCap+1>& tables) {
    const U128 modulus = power(U128(divisor.value),15/exponent);
    const U128 cap = floor_root(spec.upper,exponent);
    const Big marked_scale = widen(modulus);
    require(modulus > cap,"nonunique representative");
    std::vector<CRTComponent> parts;
    for (unsigned p : divisor.primes) {
        const LocalTable& table = tables[p];
        const U128 quotient = modulus / table.modulus;
        parts.push_back({&table,quotient,inverse(quotient%table.modulus,table.modulus)});
    }

    Digest collected;
    Counts counts;
    std::array<std::vector<U128>,2> representatives;
    for (std::size_t k = 0; k < pivots.size(); ++k) {
        const Big& b = pivots[k];
        if (std::gcd(residue_of(b,divisor.value),divisor.value) != 1)
            continue;
        ++counts.coprime;
        auto visit = [&](const auto& next,std::size_t index,U128 sum) -> void {
            if (index == parts.size()) {
                const U128 value = sum%modulus;
                require(value != 0,"zero merged unit");
                ++counts.roots;
                if (value <= cap)
                    representatives[0].push_back(value);
                if (modulus-value <= cap)
                    representatives[1].push_back(modulus-value);
                return;
            }
            const CRTComponent& part = parts[index];
            const LocalRoots& roots = part.table->unit_roots[k];
            const U64 local = part.table->modulus;
            for (unsigned j = 0; j < roots.size; ++j) {
                const U64 reduced = U128(roots.values[j])*part.inverse % local;
                next(next,index+1,sum+part.quotient*reduced);
            }
        };
        visit(visit,0,0);
        counts.plus += representatives[0].size();
        counts.minus += representatives[1].size();
        for (unsigned side = 0; side < 2; ++side) {
            const int sign = side == 0 ? 1 : -1;
            auto& roots = representatives[side];
            std::sort(roots.begin(),roots.end());
            for (U128 unit : roots) {
                const std::string row = b.get_str() + ' ' + std::to_string(exponent) + ' ' +
                    std::to_string(sign) + ' ' + decimal(unit) + '\n';
                collected.add(row);
                if (spec.dump)
                    std::cout << "P " << divisor.value << ' ' << row;
                check_witness(spec,exponent,b,divisor.value,unit,powered[k],marked_scale,sign,counts);
            }
            roots.clear();
        }
    }
    std::cout << "C " << divisor.value << ' ' << exponent << ' ' << pivots.size() << ' '
              << counts.coprime << ' ' << counts.roots << ' ' << counts.plus << ' ' << counts.minus << ' '
              << counts.witnesses << ' ' << collected.finish() << '\n';
}
}

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string(argv[1]) == "--version") {
            std::cout << "Alternate base-root Newton search, GMP " << gmp_version << '\n';
            return 0;
        }
        require(argc == 6 || (argc == 7 && std::string(argv[6]) == "--dump"),"wrong arguments");
        const auto b_exponent = unsigned(std::stoul(argv[3]));
        require(b_exponent == 1 || b_exponent == 11,"unrecognized pivot exponent");
        const Spec spec{b_exponent,Big(argv[4]),Big(argv[5]),argc == 7};
        require(spec.lower >= 0 && spec.lower < spec.upper && spec.upper <= (Big(1)<<255),"height width");
        const auto divisors = read_divisors(argv[1],spec.upper);
        const auto pivots = read_pivots(argv[2]);
        std::vector<Big> powered;
        for (const Big& b : pivots)
            powered.push_back(power(b,spec.b_exponent));
        std::array<std::array<LocalTable,PrimeCap+1>,2> tables;
        std::array<bool,PrimeCap+1> used{};
        for (const Divisor& divisor : divisors)
            for (unsigned p : divisor.primes)
                used[p] = true;
        for (unsigned p = 7; p <= PrimeCap; ++p)
            if (used[p]) {
                tables[0][p] = root_of_base(p,3,spec.b_exponent,pivots);
                tables[1][p] = root_of_base(p,5,spec.b_exponent,pivots);
            }
        for (const Divisor& divisor : divisors) {
            check_divisor(spec,divisor,3,pivots,powered,tables[0]);
            check_divisor(spec,divisor,5,pivots,powered,tables[1]);
        }
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
