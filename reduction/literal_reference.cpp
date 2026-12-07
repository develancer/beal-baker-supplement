// Count modular survivors in the two literal searches without their root kernel.
#include <gmpxx.h>

#include <algorithm>
#include <array>
#include <bit>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string_view>
#include <utility>
#include <vector>

using Integer = std::uint64_t;
using Counts = std::array<Integer, 3>;
constexpr Integer all_bits = ~Integer{0};
constexpr unsigned word_bits = 64;
constexpr unsigned max_tail = 10;

unsigned argument(const char *text) {
    std::string_view word(text);
    unsigned value = 0;
    auto result = std::from_chars(word.begin(), word.end(), value);
    if (result.ec != std::errc{} || result.ptr != word.end())
        throw std::invalid_argument("expected an unsigned integer");
    return value;
}

unsigned residue_power(unsigned residue, unsigned exponent, unsigned modulus) {
    unsigned result = 1 % modulus;
    for (unsigned i = 0; i < exponent; ++i) result = result * residue % modulus;
    return result;
}

unsigned inverse(unsigned residue, unsigned modulus) {
    for (unsigned x = 1; x < modulus; ++x)
        if (x * residue % modulus == 1) return x;
    throw std::invalid_argument("moduli must be relatively prime");
}

Integer fifth_root(const mpz_class& value) {
    mpz_class root;
    mpz_root(root.get_mpz_t(), value.get_mpz_t(), 5);
    if (!root.fits_ulong_p()) throw std::overflow_error("fifth-root endpoint exceeds a word");
    return root.get_ui();
}

struct Interval {
    Integer first, last;

    Integer size() const { return last < first ? 0 : last - first + 1; }
};

struct Modulus {
    unsigned m;
    std::vector<unsigned> pivot, fifth;
    std::vector<bool> cubes;

    Modulus(unsigned m, unsigned q) : m(m), pivot(m), fifth(m), cubes(m) {
        for (unsigned x = 0; x < m; ++x) {
            pivot[x] = residue_power(x, q, m);
            fifth[x] = residue_power(x, 5, m);
            cubes[residue_power(x, 3, m)] = true;
        }
    }

    unsigned shift(unsigned b, bool difference) const {
        const unsigned y = pivot[b % m];
        return difference && y ? m - y : y;
    }
};

// Form the head classes from fifth-base residues satisfying each modulus in
// isolation, using successive CRT lifts. Cubes are closed under negation, so
// the two differences use the same local tests.
struct Head {
    Modulus local;
    unsigned place, unit;

    Head(unsigned m, unsigned q, unsigned place)
        : local(m, q), place(place), unit(inverse(place % m, m)) {}

    std::vector<unsigned> lift(const std::vector<unsigned>& classes, unsigned b, bool difference) const {
        const unsigned m = local.m;
        const unsigned shift = local.shift(b, difference);
        std::vector<unsigned> local_classes;
        for (unsigned r = 0; r < m; ++r)
            if (local.cubes[(local.fifth[r] + shift) % m]) local_classes.push_back(r);
        std::vector<unsigned> next;
        next.reserve(classes.size() * local_classes.size());
        for (const unsigned a : classes) {
            const unsigned am = a % m;
            for (const unsigned r : local_classes)
                next.push_back(a + place * (((r + m - am) * unit) % m));
        }
        return next;
    }
};

// On a head class alpha + period*k, translate k by alpha/period modulo m.
// The duplicated cycle lets a whole word be looked up at any starting phase.
struct Tail {
    Modulus local;
    unsigned unit;
    std::vector<Integer> words;

    Tail(unsigned m, unsigned q, unsigned period)
        : local(m, q), unit(inverse(period % m, m)), words(2 * m * m) {
        for (unsigned shift = 0; shift < m; ++shift) {
            std::vector<bool> cycle(m);
            for (unsigned k = 0; k < m; ++k)
                cycle[k] = local.cubes[(local.fifth[k * (period % m) % m] + shift) % m];
            Integer bits = 0;
            for (unsigned bit = 0; bit < word_bits; ++bit)
                bits |= Integer(cycle[bit % m]) << bit;
            for (unsigned k = 0; k < m; ++k) {
                words[2 * m * shift + k] = words[2 * m * shift + k + m] = bits;
                bits = (bits >> 1) | (Integer(cycle[(k + word_bits) % m]) << (word_bits - 1));
            }
        }
    }

    const Integer *at(unsigned alpha, unsigned b, bool difference) const {
        const unsigned m = local.m;
        return words.data() + 2 * m * local.shift(b, difference) + (alpha % m) * unit % m;
    }
};

struct Counter {
    unsigned q, period = 1;
    mpz_class cap;
    Integer last_a;
    std::vector<Head> head;
    std::vector<Tail> tail;
    std::vector<std::array<unsigned, max_tail>> phases;

    Counter(unsigned q, unsigned h) : q(q), cap(mpz_class(1) << h), last_a(fifth_root(cap)) {
        // The large search has the same local conditions as the signed kernel,
        // with 43 in the CRT basis and 61 among the remaining factors.
        const auto first = h <= 37 ? std::vector<unsigned>{7, 9} : std::vector<unsigned>{7, 9, 13, 19, 43};
        const auto remaining = h <= 37 ? std::vector<unsigned>{2, 13, 19} :
            std::vector<unsigned>{139, 67, 73, 79, 97, 103, 109, 127, 61, 64};
        for (const unsigned m : first) {
            head.emplace_back(m, q, period);
            period *= m;
        }
        for (const unsigned m : remaining) tail.emplace_back(m, q, period);
        phases.resize(last_a / period / word_bits + 1);
        for (Integer block = 0; block < phases.size(); ++block)
            for (unsigned i = 0; i < tail.size(); ++i)
                phases[block][i] = block * word_bits % tail[i].local.m;
    }

    Integer count(unsigned b, bool difference, const std::vector<unsigned>& classes, Interval interval) const {
        if (!interval.size()) return 0;
        Integer result = 0;
        for (const unsigned alpha : classes) {
            if (alpha > interval.last) continue;
            const Integer first = (interval.first + period - 1 - alpha) / period;
            const Integer last = (interval.last - alpha) / period;
            if (first > last) continue;
            std::array<const Integer *, max_tail> allowed{};
            for (unsigned i = 0; i < tail.size(); ++i)
                allowed[i] = tail[i].at(alpha, b, difference);
            const Integer left = first / word_bits, right = last / word_bits;
            for (Integer block = left; block <= right; ++block) {
                Integer overlap = all_bits;
                if (block == left) overlap <<= first % word_bits;
                if (block == right) overlap &= all_bits >> (word_bits - 1 - last % word_bits);
                const auto& phase = phases[block];
                for (unsigned i = 0; overlap && i < tail.size(); ++i)
                    overlap &= allowed[i][phase[i]];
                result += std::popcount(overlap);
            }
        }
        return result;
    }

    std::pair<Counts, Counts> search(unsigned begin, unsigned end) const {
        Counts geometry{}, survivors{};
        for (unsigned b = begin; b < end; ++b) {
            mpz_class y;
            mpz_ui_pow_ui(y.get_mpz_t(), b, q);
            if (y > cap) throw std::invalid_argument("literal pivot power exceeds the cap");
            const std::array<Interval, 3> intervals{{
                {2, fifth_root(cap-y)},
                {fifth_root(y)+1, last_a},
                {2, fifth_root(y-1)},
            }};
            for (bool difference : {false, true}) {
                std::vector<unsigned> classes{0};
                for (const Head& factor : head) classes = factor.lift(classes, b, difference);
                const unsigned start = difference ? 1 : 0, stop = difference ? 3 : 1;
                for (unsigned sign = start; sign < stop; ++sign) {
                    geometry[sign] += intervals[sign].size();
                    survivors[sign] += count(b, difference, classes, intervals[sign]);
                }
            }
        }
        return {geometry, survivors};
    }
};

int main(int argc, char **argv) try {
    if (argc != 5 && argc != 6)
        throw std::invalid_argument("usage: literal-reference Q HEIGHT_BITS BEGIN END [CHUNK_WIDTH]");
    const unsigned q = argument(argv[1]), h = argument(argv[2]);
    const unsigned begin = argument(argv[3]), end = argument(argv[4]);
    const unsigned width = argc == 6 ? argument(argv[5]) : end - begin;
    if ((q != 13 && q != 14) || h < 14 || h > (q == 13 ? 178 : 147) ||
        begin < 2 || end <= begin || width == 0)
        throw std::invalid_argument("unsupported literal scope");
    const Counter counter(q, h);
    for (unsigned first = begin; first < end;) {
        const unsigned last = first + std::min(width, end - first);
        const auto [intervals, survivors] = counter.search(first, last);
        std::cout << q << ' ' << h << ' ' << first << ' ' << last;
        for (auto number : intervals) std::cout << ' ' << number;
        for (auto number : survivors) std::cout << ' ' << number;
        std::cout << std::endl;
        first = last;
    }
    return 0;
} catch (const std::exception& error) {
    std::cerr << error.what() << '\n';
    return 1;
}
