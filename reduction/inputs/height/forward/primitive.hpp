#ifndef T1084_PRIMITIVE_HPP
#define T1084_PRIMITIVE_HPP

#include <gmpxx.h>

#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace primitive {

using Number = std::uint64_t;
using Counts = std::array<Number, 3>;
using Ranges = std::array<std::pair<Number, Number>, 3>;
using Mask = std::array<bool, 3>;

inline bool source_pivot(unsigned s, Number b) {
    return s == 3 ? std::gcd(b, Number(30)) == 1 : !std::has_single_bit(b);
}

inline Mask modular_mask(unsigned s, const mpz_class& y) {
    if (s == 3) {
        const auto r = mpz_fdiv_ui(y.get_mpz_t(), 31);
        const bool ok = r != 12 && r != 19;
        return {ok, ok, ok};
    }
    const auto r = mpz_fdiv_ui(y.get_mpz_t(), 11);
    const auto v = mpz_fdiv_ui(y.get_mpz_t(), 41);
    const bool ok = v != 6 && v != 12 && v != 29 && v != 35;
    return {ok && r != 7, ok && r != 4, ok && r != 7};
}

inline bool base_pair(unsigned s, Number a, Number b) {
    return (s == 3 || !std::has_single_bit(a)) && std::gcd(a, b) == 1;
}

using Divisors = std::vector<std::pair<Number, bool>>;

inline Divisors mobius_divisors(Number b) {
    Divisors result{{1, true}};
    const auto add = [&result](Number prime) {
        const auto size = result.size();
        for (std::size_t i = 0; i < size; ++i) {
            const auto [divisor, positive] = result[i];
            result.emplace_back(divisor*prime, !positive);
        }
    };
    for (Number d = 2; d <= b/d; ++d) {
        if (b % d) continue;
        add(d);
        do {
            b /= d;
        } while (b % d == 0);
    }
    if (b > 1) add(b);
    return result;
}

inline Number coprime_count(Number lo, Number hi, const Divisors& divisors) {
    std::int64_t count = 0;
    for (const auto& [d, positive] : divisors) {
        const auto multiples = static_cast<std::int64_t>(hi/d - (lo-1)/d);
        count += positive ? multiples : -multiples;
    }
    if (count < 0 || static_cast<Number>(count) > hi-lo+1)
        throw std::logic_error("invalid primitive interval count");
    return static_cast<Number>(count);
}

inline void write_array(const char* label, const Counts& counts) {
    std::cout << ",\"" << label << "\":[" << counts[0] << ',' << counts[1] << ',' << counts[2] << ']';
}

struct Geometry {
    Number source_pivots = 0;
    Counts unfiltered{}, modular{}, after_pivot{}, coprime{}, candidates{};

    Mask record(unsigned s, Number b, const mpz_class& y, const Ranges& ranges) {
        for (unsigned i = 0; i < ranges.size(); ++i) {
            const auto [lo, hi] = ranges[i];
            if (lo <= hi) unfiltered[i] += hi-lo+1;
        }
        if (!source_pivot(s, b)) return {};
        ++source_pivots;
        const Mask admitted = modular_mask(s, y);
        const Divisors divisors = mobius_divisors(b);
        for (unsigned i = 0; i < ranges.size(); ++i) {
            if (!admitted[i]) continue;
            ++modular[i];
            const auto [lo, hi] = ranges[i];
            if (lo > hi) continue;
            after_pivot[i] += hi-lo+1;
            const Number count = coprime_count(lo, hi, divisors);
            coprime[i] += count;
            const Number dyadic = s == 4 && b % 2 ? std::bit_width(hi)-std::bit_width(lo-1) : 0;
            if (dyadic > count) throw std::logic_error("invalid dyadic primitive interval count");
            candidates[i] += count-dyadic;
        }
        return admitted;
    }

    void write() const {
        std::cout << ",\"source_pivots\":" << source_pivots;
        write_array("unfiltered_signed_counts", unfiltered);
        write_array("source_and_modular_pivots", modular);
        write_array("signed_counts_after_pivot_tests", after_pivot);
        write_array("coprime_pair_counts", coprime);
        write_array("primitive_candidate_counts", candidates);
    }
};

inline int probe(int argc, char** argv) {
    if (argc != 7) throw std::invalid_argument("expected predicate S Q A B SIGN");
    const auto s = std::stoul(argv[2]), q = std::stoul(argv[3]), a = std::stoul(argv[4]);
    const auto b = std::stoul(argv[5]), sign = std::stoul(argv[6]);
    if ((s != 3 && s != 4) || q < 7 || q > 176 || a < 2 || b < 2 || sign >= 3)
        throw std::invalid_argument("bad primitive predicate probe");
    mpz_class y;
    mpz_ui_pow_ui(y.get_mpz_t(), b, q);
    const bool source = source_pivot(s, b), modular = modular_mask(s, y)[sign], pair = base_pair(s, a, b);
    std::cout << "{\"source\":" << source << ",\"modular\":" << modular << ",\"pair\":" << pair
              << ",\"admitted\":" << (source && modular && pair) << "}\n";
    return 0;
}

[[noreturn]] inline void witness(unsigned s, unsigned q, Number a, Number b, const mpz_class& c, unsigned sign) {
    std::cerr << "PRIMITIVE_CANDIDATE {\"s\":" << s << ",\"q\":" << q << ",\"witness\":["
              << a << ',' << b << ',' << c << ',' << sign << "]}\n" << std::flush;
    std::exit(42);
}

}

#endif
