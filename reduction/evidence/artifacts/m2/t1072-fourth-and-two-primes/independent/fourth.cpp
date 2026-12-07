#include <gmpxx.h>

#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>

using Word = std::uint64_t;
using Triple = std::array<mpz_class, 3>;
using Hits = std::set<Triple>;

bool prime(unsigned n) {
    if (n < 2) return false;
    for (unsigned d = 2; d <= n / d; ++d)
        if (n % d == 0) return false;
    return true;
}

unsigned power_mod(unsigned x, unsigned exponent, unsigned modulus) {
    Word value = 1 % modulus, square = x % modulus;
    for (; exponent; exponent >>= 1) {
        if (exponent & 1) value = value * square % modulus;
        square = square * square % modulus;
    }
    return static_cast<unsigned>(value);
}

std::vector<unsigned char> fourth_image(unsigned modulus) {
    std::vector<unsigned char> image(modulus);
    for (unsigned base = 0; base < modulus; ++base) image[power_mod(base, 4, modulus)] = 1;
    return image;
}

mpz_class power(unsigned base, unsigned exponent) {
    mpz_class answer;
    mpz_ui_pow_ui(answer.get_mpz_t(), base, exponent);
    return answer;
}

unsigned root_floor(const mpz_class &bound, unsigned exponent) {
    mpz_class root;
    mpz_root(root.get_mpz_t(), bound.get_mpz_t(), exponent);
    if (!root.fits_uint_p() || root.get_ui() >= std::numeric_limits<unsigned>::max())
        throw std::runtime_error("base bound outside unsigned range");
    return static_cast<unsigned>(root.get_ui());
}

bool fourth(const mpz_class &value) {
    if (value <= 0) return false;
    mpz_class root;
    return mpz_root(root.get_mpz_t(), value.get_mpz_t(), 4) != 0;
}

struct Label {
    unsigned exponent, last;
    unsigned count() const { return last - 1; }
};

struct Domain {
    unsigned floor, low_bits, high_bits;
    mpz_class low, high;
    std::vector<Label> labels;

    Domain(unsigned floor_, unsigned low_, unsigned high_)
        : floor(floor_), low_bits(low_), high_bits(high_) {
        if (floor < 3 || low_bits >= high_bits || high_bits > 324)
            throw std::runtime_error("unsupported height or mark bounds");
        low = mpz_class(1) << low_bits;
        high = mpz_class(1) << high_bits;
        for (unsigned p = floor | 1; p <= high_bits; p += 2)
            if (prime(p)) labels.push_back({p, root_floor(high, p)});
    }

    std::size_t label_index(unsigned exponent) const {
        for (std::size_t i = 0; i < labels.size(); ++i)
            if (labels[i].exponent == exponent) return i;
        throw std::runtime_error("invalid label for this domain");
    }

    Word count_from(std::size_t start) const {
        Word total = 0;
        for (std::size_t i = start; i < labels.size(); ++i) total += labels[i].count();
        return total;
    }
};

enum class Sign { sum, left_minus_right, right_minus_left };

unsigned signed_residue(unsigned left, unsigned right, unsigned modulus, Sign sign) {
    unsigned z = sign == Sign::sum ? left + right : sign == Sign::left_minus_right
                                    ? left + modulus - right : right + modulus - left;
    if (z >= modulus) z -= modulus;
    return z;
}

constexpr std::array<unsigned, 6> head_moduli{16, 5, 13, 17, 29, 37};
constexpr std::array<unsigned, 3> tail_moduli{41 * 53, 61 * 73, 89 * 97};

struct Entry {
    unsigned base;
    std::array<std::uint16_t, 3> tail;
    // The odd part modulo 256 has a fixed low bit, leaving nine bits
    // of this word for the valuation under every declared height cap.
    std::uint16_t dyadic;
    unsigned valuation() const { return dyadic >> 7; }
    unsigned odd_residue() const { return 2 * (dyadic & 127) + 1; }
};

unsigned head_depth(Word raw) {
    if (raw >= 50000000000ULL) return 6;
    if (raw >= 100000000ULL) return 5;
    if (raw >= 1000000ULL) return 4;
    if (raw >= 100000ULL) return 3;
    if (raw >= 4096ULL) return 2;
    return 0;
}

struct Sieve {
    unsigned depth, modulus = 1;
    std::vector<unsigned> targets;
    std::array<std::vector<unsigned char>, 3> tail_images;
    std::array<std::array<unsigned char, 256>, 4> dyadic{};

    explicit Sieve(Word raw) : depth(head_depth(raw)) {
        std::array<std::vector<unsigned char>, 6> head_images;
        for (unsigned i = 0; i < depth; ++i) {
            const unsigned m = head_moduli[i];
            modulus *= m;
            head_images[i] = fourth_image(m);
        }
        for (unsigned t = 0; t < modulus; ++t) {
            bool good = true;
            for (unsigned i = 0; i < depth; ++i)
                if (!head_images[i][t % head_moduli[i]]) {
                    good = false;
                    break;
                }
            if (good) targets.push_back(t);
        }
        for (unsigned i = 0; i < tail_moduli.size(); ++i)
            tail_images[i] = fourth_image(tail_moduli[i]);
        for (unsigned k = 0; k < dyadic.size(); ++k) {
            const auto image = fourth_image(256 << k);
            for (unsigned t = 0; t < 256; ++t) dyadic[k][t] = image[t << k];
        }
    }

    bool passes(const Entry &x, const Entry &y, Sign sign) const {
        for (unsigned i = 0; i < tail_moduli.size(); ++i) {
            const unsigned t = signed_residue(x.tail[i], y.tail[i], tail_moduli[i], sign);
            if (!tail_images[i][t]) return false;
        }
        const unsigned v = std::min(x.valuation(), y.valuation());
        const unsigned e = x.valuation() - v, f = y.valuation() - v;
        const unsigned u = e < 8 ? (x.odd_residue() << e) & 255 : 0;
        const unsigned w = f < 8 ? (y.odd_residue() << f) & 255 : 0;
        return dyadic[v % 4][signed_residue(u, w, 256, sign)];
    }
};

struct Tables {
    std::array<std::vector<std::uint16_t>, 3> tails;
    std::array<std::uint8_t, 256> odd_powers{};

    explicit Tables(unsigned exponent) {
        for (unsigned i = 0; i < tail_moduli.size(); ++i) {
            const unsigned m = tail_moduli[i];
            tails[i].resize(m);
            for (unsigned a = 0; a < m; ++a) tails[i][a] = power_mod(a, exponent, m);
        }
        for (unsigned a = 1; a < 256; a += 2) odd_powers[a] = power_mod(a, exponent, 256);
    }

    Entry entry(unsigned a, unsigned exponent) const {
        const unsigned v = std::countr_zero(a);
        if (v * exponent >= 512) throw std::runtime_error("valuation exceeds packed capacity");
        const unsigned packed = ((v * exponent) << 7) + (odd_powers[(a >> v) & 255] >> 1);
        Entry row{a, {}, static_cast<std::uint16_t>(packed)};
        for (unsigned i = 0; i < tail_moduli.size(); ++i) row.tail[i] = tails[i][a % tail_moduli[i]];
        return row;
    }
};

struct Buckets {
    std::vector<unsigned> offsets;
    std::vector<Entry> entries;

    Buckets(const Sieve &sieve, const Label &p)
        : offsets(std::size_t(sieve.modulus) + 1), entries(p.count()) {
        const Tables tables(p.exponent);
        // The powering function is periodic in the base modulo the CRT modulus.
        std::vector<unsigned> keys(std::min(sieve.modulus, p.last + 1));
        for (unsigned a = 0; a < keys.size(); ++a) keys[a] = power_mod(a, p.exponent, sieve.modulus);
        for (unsigned a = 2; a <= p.last; ++a) ++offsets[keys[a % sieve.modulus] + 1];
        std::partial_sum(offsets.begin(), offsets.end(), offsets.begin());
        std::vector<unsigned> cursor(offsets.begin(), offsets.end() - 1);
        for (unsigned a = 2; a <= p.last; ++a)
            entries[cursor[keys[a % sieve.modulus]]++] = tables.entry(a, p.exponent);
    }
};

struct Row {
    const Domain &domain;
    Hits &hits;
    const Label &left;
    Sieve sieve;
    Buckets buckets;
    Word visits[3]{}, exact[3]{};
    std::array<Word, 3> root_tests{};
    std::vector<std::pair<unsigned, std::array<Word, 3>>> roots_by_mark;

    Row(const Domain &domain_, Hits &hits_, const Label &left_, Word pivots)
        : domain(domain_), hits(hits_), left(left_), sieve(pivots * left.count()), buckets(sieve, left) {}

    void test(const Entry &x, const Entry &y, const mpz_class &power_y, Sign sign) {
        if (!sieve.passes(x, y, sign)) return;
        ++exact[static_cast<unsigned>(sign)];
        const mpz_class power_x = power(x.base, left.exponent);
        mpz_class w;
        if (sign == Sign::sum) w = power_x + power_y;
        else if (sign == Sign::left_minus_right) w = power_x - power_y;
        else w = power_y - power_x;
        const mpz_class &height = sign == Sign::sum ? w : std::max(power_x, power_y);
        if (w <= 0 || height <= domain.low || height > domain.high) return;
        ++root_tests[static_cast<unsigned>(sign)];
        if (!fourth(w)) return;
        const mpz_class &a = sign == Sign::sum ? power_x : std::min(power_x, power_y);
        const mpz_class &b = sign == Sign::sum ? power_y : w;
        hits.insert({std::min(a, b), std::max(a, b), height});
    }

    void visit(const Entry &y, const mpz_class &power_y, unsigned residue, unsigned cut, Sign sign) {
        const unsigned m = sieve.modulus;
        const auto begin = buckets.entries.begin();
        Word checked = 0;
        for (unsigned t : sieve.targets) {
            const unsigned k = sign == Sign::sum ? signed_residue(t, residue, m, Sign::left_minus_right)
                               : sign == Sign::left_minus_right ? signed_residue(residue, t, m, Sign::sum)
                                                               : signed_residue(residue, t, m, Sign::left_minus_right);
            auto first = begin + buckets.offsets[k], past = begin + buckets.offsets[k+1];
            if (first == past) continue;
            // Each bucket stores p-bases in ascending order. The exact p-root
            // cutoff selects the orientation before any sign-specific tests.
            if (sign == Sign::left_minus_right && first->base <= cut) {
                if ((past-1)->base <= cut) continue;
                first = std::upper_bound(first, past, cut,
                                         [](unsigned cap, const Entry &u) { return cap < u.base; });
            } else if (sign == Sign::right_minus_left && (past-1)->base > cut) {
                if (first->base > cut) continue;
                past = std::upper_bound(first, past, cut,
                                        [](unsigned cap, const Entry &u) { return cap < u.base; });
            }
            checked += past - first;
            for (auto it = first; it != past; ++it) test(*it, y, power_y, sign);
        }
        visits[static_cast<unsigned>(sign)] += checked;
    }

    void pivot(unsigned base, unsigned exponent, const Tables &tables) {
        const Entry y = tables.entry(base, exponent);
        const mpz_class exact_y = power(base, exponent);
        const unsigned residue = power_mod(base, exponent, sieve.modulus);
        const unsigned cut = root_floor(exact_y, left.exponent);
        visit(y, exact_y, residue, cut, Sign::sum);
        visit(y, exact_y, residue, cut, Sign::left_minus_right);
        visit(y, exact_y, residue, cut, Sign::right_minus_left);
    }

    void emit(unsigned p, Word begin, Word end) const {
        std::cout << "\"p\":" << p << ",\"base_count\":" << left.count()
                  << ",\"begin\":" << begin << ",\"end\":" << end
                  << ",\"raw_pairs\":" << Word(left.count()) * (end-begin)
                  << ",\"head_modulus\":" << sieve.modulus << ",\"head_moduli\":[";
        for (unsigned i = 0; i < sieve.depth; ++i) {
            if (i) std::cout << ',';
            std::cout << head_moduli[i];
        }
        std::cout << "],\"head_image\":" << sieve.targets.size()
                  << ",\"visits\":[" << visits[0] << ',' << visits[1] << ',' << visits[2]
                  << "],\"exact\":[" << exact[0] << ',' << exact[1] << ',' << exact[2]
                  << "],\"roots\":[" << root_tests[0] << ',' << root_tests[1] << ',' << root_tests[2]
                  << "],\"roots_by_mark\":[";
        bool first = true;
        for (const auto& [mark, counts] : roots_by_mark) {
            if (!first) std::cout << ',';
            first = false;
            std::cout << '[' << mark << ',' << counts[0] << ',' << counts[1] << ',' << counts[2] << ']';
        }
        std::cout << ']';
    }
};

void search_pairs(const Domain &domain, Hits &hits, unsigned p, Word begin, Word end) {
    const std::size_t index = domain.label_index(p);
    const Word total = domain.count_from(index + 1);
    if (begin >= end || end > total) throw std::runtime_error("invalid pair slice");
    Row row(domain, hits, domain.labels[index], total);
    Word offset = 0, processed = 0;
    for (std::size_t i = index + 1; i < domain.labels.size() && offset < end; ++i) {
        const Label &q = domain.labels[i];
        const Word next = offset + q.count();
        if (next > begin) {
            const unsigned first = static_cast<unsigned>(std::max(begin, offset) - offset + 2);
            const unsigned last = static_cast<unsigned>(std::min(end, next) - offset + 1);
            const Tables tables(q.exponent);
            const auto prior = row.root_tests;
            for (unsigned b = first; b <= last; ++b) row.pivot(b, q.exponent, tables);
            const auto after = row.root_tests;
            row.roots_by_mark.emplace_back(q.exponent, std::array<Word, 3>{
                after[0] - prior[0], after[1] - prior[1], after[2] - prior[2]});
            processed += Word(last) - first + 1;
        }
        offset = next;
    }
    if (processed != end - begin) throw std::runtime_error("incomplete pair slice");
    row.emit(p, begin, end);
}

Hits neighbors(const mpz_class &value, const mpz_class &low, const mpz_class &high,
               bool test_plus, bool test_minus) {
    Hits hits;
    const mpz_class plus = value+1, minus = value-1;
    if (test_plus && low < plus && plus <= high && fourth(plus)) hits.insert({1, value, plus});
    if (test_minus && minus > 1 && low < value && value <= high && fourth(minus)) hits.insert({1, minus, value});
    return hits;
}

void search_units(const Domain &domain, Hits &hits, Word begin, Word end) {
    if (begin >= end || end > domain.count_from(0)) throw std::runtime_error("invalid unit slice");
    constexpr unsigned modulus = 16 * 5 * 13 * 17;
    const auto image = fourth_image(modulus);
    Word offset = 0, processed = 0, tested[2]{};
    for (const Label &p : domain.labels) {
        const Word next = offset + p.count();
        if (offset >= end) break;
        if (next > begin) {
            const unsigned first = static_cast<unsigned>(std::max(begin, offset) - offset + 2);
            const unsigned last = static_cast<unsigned>(std::min(end, next) - offset + 1);
            std::vector<unsigned> residues(std::min(modulus, last + 1));
            for (unsigned a = 0; a < residues.size(); ++a) residues[a] = power_mod(a, p.exponent, modulus);
            for (unsigned a = first; a <= last; ++a) {
                const unsigned k = residues[a % modulus];
                const bool plus = image[(k + 1) % modulus], minus = image[(k + modulus - 1) % modulus];
                if (!plus && !minus) continue;
                tested[0] += plus;
                tested[1] += minus;
                const Hits candidates = neighbors(power(a, p.exponent), domain.low, domain.high, plus, minus);
                hits.insert(candidates.begin(), candidates.end());
            }
            processed += Word(last) - first + 1;
        }
        offset = next;
    }
    if (processed != end - begin) throw std::runtime_error("incomplete unit slice");
    std::cout << "\"begin\":" << begin << ",\"end\":" << end << ",\"unit_labels\":" << processed
              << ",\"unit_candidates\":[" << tested[0] << ',' << tested[1] << ']';
}

void write_hits(const Hits &hits) {
    bool first = true;
    std::cout << ",\"hits\":[";
    for (const auto &t : hits) {
        if (!first) std::cout << ',';
        first = false;
        std::cout << '[' << t[0] << ',' << t[1] << ',' << t[2] << ']';
    }
    std::cout << "]}\n";
}

int main(int argc, char **argv) {
    if (argc == 2 && std::string(argv[1]) == "controls") {
        if (neighbors(15, 1, 16, true, true) != Hits{{1, 15, 16}} ||
            neighbors(17, 1, 17, true, true) != Hits{{1, 16, 17}} ||
            !neighbors(15, 16, 17, true, true).empty() || !fourth(1) || fourth(0) || fourth(15))
            throw std::runtime_error("unit or exact fourth-power controls failed");
        std::cout << "{\"unit_neighbor_kernel\":3,\"fourth_root_kernel\":3}\n";
        return 0;
    }
    if (argc < 5) throw std::runtime_error("usage: fourth MODE FLOOR LOW_BITS HIGH_BITS [MODE_ARGS]");
    const std::string mode(argv[1]);
    const Domain domain(std::stoul(argv[2]), std::stoul(argv[3]), std::stoul(argv[4]));
    Hits hits;
    std::cout << "{\"mode\":\"" << mode << "\",\"floor\":" << domain.floor
              << ",\"low_bits\":" << domain.low_bits << ",\"high_bits\":" << domain.high_bits
              << ",\"gmp\":\"" << gmp_version << "\",";
    if (mode == "counts" && argc == 5) {
        std::cout << "\"labels\":[";
        for (std::size_t i = 0; i < domain.labels.size(); ++i) {
            if (i) std::cout << ',';
            const Label &p = domain.labels[i];
            std::cout << '[' << p.exponent << ',' << p.count() << ']';
        }
        std::cout << ']';
    } else if (mode == "units" && argc == 7) {
        search_units(domain, hits, std::stoull(argv[5]), std::stoull(argv[6]));
    } else if (mode == "pairs" && argc == 8) {
        search_pairs(domain, hits, std::stoul(argv[5]), std::stoull(argv[6]), std::stoull(argv[7]));
    } else {
        throw std::runtime_error("invalid mode or arguments");
    }
    write_hits(hits);
}
