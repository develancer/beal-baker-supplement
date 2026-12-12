#include <gmpxx.h>

#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <optional>
#include <stdexcept>
#include <string>
#include <vector>

using Word = unsigned long;
using Signed = long;

void require(bool property, const char *description) {
    if (!property) throw std::runtime_error(description);
}

bool prime(unsigned n) {
    if (n < 2) return false;
    for (unsigned d = 2; d <= n / d; ++d)
        if (n % d == 0) return false;
    return true;
}

Word word_power(Word x, unsigned exponent) {
    Word answer = 1;
    while (exponent--) answer *= x;
    return answer;
}

Word root_bound(const mpz_class &value, unsigned exponent, bool ceil = false) {
    mpz_class root;
    const bool exact = mpz_root(root.get_mpz_t(), value.get_mpz_t(), exponent);
    require(root.fits_ulong_p(), "root exceeds machine bound");
    return root.get_ui() + (ceil && !exact);
}

struct Evaluator {
    Signed sum;
    unsigned exponent;
    mpz_class first, second, result;

    const mpz_class &at(Signed x) {
        const Signed y = sum - x;
        require(y > 0 && x <= y, "attempt outside the positive-sum half-line");
        mpz_ui_pow_ui(first.get_mpz_t(), x < 0 ? -x : x, exponent);
        mpz_ui_pow_ui(second.get_mpz_t(), y, exponent);
        if (x < 0) result = second - first;
        else result = first + second;
        return result;
    }
};

std::optional<Signed> binary_inverse(Evaluator &ev, const mpz_class &target,
                                    Signed lo, Signed hi, Word &evaluations) {
    while (lo <= hi) {
        const Signed x = lo + (hi - lo) / 2;
        const int cmp = mpz_cmp(ev.at(x).get_mpz_t(), target.get_mpz_t());
        ++evaluations;
        if (cmp == 0) return x;
        if (cmp > 0) lo = x+1;
        else hi = x-1;
    }
    return std::nullopt;
}

struct Scope {
    unsigned bits, r, q;
    mpz_class height;
    Signed edge;

    Scope(unsigned bits_, unsigned r_, unsigned q_)
        : bits(bits_), r(r_), q(q_) {
        require(5 <= r && 5 <= q && r != q && r <= 120 && q <= 120 && prime(r) && prime(q),
                "scope requires distinct odd primes from 5 through 120");
        require(1 <= bits && bits <= 120, "unsupported height");
        height = mpz_class(1) << bits;
        edge = static_cast<Signed>(root_bound(height, r));
        require(edge >= 1 && edge <= (Signed(1) << 24), "repeated base bank outside size bound");
    }
};

struct Line {
    unsigned j;
    Word u, stride;
    Signed sum, left, right;
    mpz_class minimum, maximum, clipped;
    Word raw, below;
};

Line make_line(const Scope &scope, unsigned j, Word u, Word scale) {
    const Signed sum = static_cast<Signed>(scale * word_power(u, scope.q));
    const Word stride = u * word_power(scope.r, (j + scope.q - 1) / scope.q);
    const Signed left = sum - scope.edge, right = sum / 2;
    require(1 <= sum && sum <= 2*scope.edge && left <= right && stride > 0, "invalid factor line");
    Evaluator ev{sum, scope.r, {}, {}, {}};
    mpz_class minimum = ev.at(right), maximum = ev.at(left);
    mpz_class clipped = std::min(maximum, scope.height);
    const Word raw = root_bound(clipped, scope.q) / stride;
    const Word first = (root_bound(minimum, scope.q, true) + stride-1) / stride;
    require(first > 0, "nonpositive initial z multiplier");
    return {j, u, stride, sum, left, right, std::move(minimum), std::move(maximum),
            std::move(clipped), raw, std::min(raw, first-1)};
}

std::vector<Line> lines(const Scope &scope) {
    std::vector<Line> result;
    const Word cap = 2 * scope.edge;
    for (Word scale = 1, j = 0; scale <= cap; scale *= scope.r, ++j) {
        const Word max_u = root_bound(cap / scale, scope.q);
        for (Word u = 1; u <= max_u; ++u)
            if (u % scope.r) result.push_back(make_line(scope, j, u, scale));
    }
    return result;
}

struct Counts {
    Word evaluated = 0, targets = 0, equal = 0, zero = 0, nonprimitive = 0;
};

using Hit = std::array<Signed, 3>;

std::optional<Hit> accept(const Line &line, Signed x, Word z, Counts &counts) {
    ++counts.equal;
    const Signed y = line.sum - x;
    if (x == 0 || y == 0) {
        ++counts.zero;
        return std::nullopt;
    }
    if (std::gcd(std::gcd(x, y), static_cast<Signed>(z)) != 1) {
        ++counts.nonprimitive;
        return std::nullopt;
    }
    return Hit{x, y, static_cast<Signed>(z)};
}

std::optional<Hit> scan_binary(const Line &line, const Scope &scope, Counts &counts) {
    Evaluator ev{line.sum, scope.r, {}, {}, {}};
    mpz_class target;
    for (Word k = line.below+1; k <= line.raw; ++k) {
        const Word z = k * line.stride;
        mpz_ui_pow_ui(target.get_mpz_t(), z, scope.q);
        ++counts.targets;
        const auto x = binary_inverse(ev, target, line.left, line.right, counts.evaluated);
        if (x) {
            const auto result = accept(line, *x, z, counts);
            if (result) return result;
        }
    }
    return std::nullopt;
}

std::optional<Hit> scan_merge(const Line &line, const Scope &scope, Counts &counts) {
    Evaluator ev{line.sum, scope.r, {}, {}, {}};
    Signed x = line.right;
    mpz_class target;
    ev.at(x);
    ++counts.evaluated;
    for (Word k = line.below+1; k <= line.raw; ++k) {
        const Word z = k * line.stride;
        mpz_ui_pow_ui(target.get_mpz_t(), z, scope.q);
        ++counts.targets;
        while (ev.result < target && x > line.left) {
            ev.at(--x);
            ++counts.evaluated;
        }
        if (ev.result == target) {
            const auto result = accept(line, x, z, counts);
            if (result) return result;
        }
    }
    return std::nullopt;
}

void emit(const Line &line, const Counts &counts, const char *method, std::size_t index) {
    std::cout << "{\"index\":" << index << ",\"j\":" << line.j << ",\"u\":" << line.u
              << ",\"sum\":" << line.sum << ",\"stride\":" << line.stride
              << ",\"x_low\":" << line.left << ",\"x_high\":" << line.right
              << ",\"y_low\":" << line.sum - line.right << ",\"y_high\":" << line.sum - line.left
              << ",\"point_value_low\":" << line.minimum << ",\"point_value_high\":" << line.maximum
              << ",\"rhs_cap\":" << line.clipped << ",\"raw_z\":" << line.raw
              << ",\"below_line_minimum\":" << line.below << ",\"inverse_targets\":" << counts.targets
              << ",\"line_evaluations\":" << counts.evaluated << ",\"exact_equalities\":" << counts.equal
              << ",\"zero_rejections\":" << counts.zero << ",\"imprimitive_rejections\":" << counts.nonprimitive
              << ",\"method\":\"" << method << "\"}";
}

void controls() {
    const mpz_class height = word_power(6, 5);
    Evaluator odd{5, 5, {}, {}, {}}, even{4, 5, {}, {}, {}}, square{8, 5, {}, {}, {}};
    Word n = 0;
    const Signed edge = root_bound(height, 5), smaller = root_bound(height-1, 5);
    const mpz_class signed_target = height - 1;
    require(binary_inverse(odd, signed_target, 5-edge, 2, n) == -1, "signed boundary hit missed");
    require(!binary_inverse(odd, signed_target, 5-smaller, 2, n), "hit outside a term-height bound");
    require(!binary_inverse(odd, height-2, -1, 2, n), "adjacent nontarget accepted");
    require(binary_inverse(even, 3124, -1, 2, n) == -1, "even-sum signed hit missed");
    require(binary_inverse(odd, 1025, -1, 2, n) == 1, "both-positive hit missed");
    require(binary_inverse(square, 2048, 4, 4, n) == 4, "diagonal nonprimitive hit missed");
    Counts counters;
    const Line nonprimitive{0, 0, 1, 8, 4, 4, 2048, 2048, 2048, 1, 0};
    const Line zero{0, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0};
    require(!accept(nonprimitive, 4, 2, counters) && counters.nonprimitive == 1, "gcd gate missed");
    require(!accept(zero, 0, 1, counters) && counters.zero == 1, "zero-base gate missed");
    require(6 * 6 * 6 * 6 * 6 - 1 == 5 * (5 * 311), "ramified quotient control missed");
    std::cout << "{\"signed_hits_q1\":3,\"excluded_height_and_nontarget\":2,"
                 "\"gcd_and_zero_rejections\":2,\"ramified_quotient\":1555}\n";
}

int main(int argc, char **argv) {
    if (argc == 2 && std::string(argv[1]) == "controls") {
        controls();
        return 0;
    }
    require(argc == 6, "usage: invert BITS R Q LINE_BEGIN LINE_END");
    const Scope scope(std::stoul(argv[1]), std::stoul(argv[2]), std::stoul(argv[3]));
    const auto bank = lines(scope);
    const std::size_t begin = std::stoull(argv[4]), end = std::stoull(argv[5]);
    require(begin < end && end <= bank.size(), "invalid factor-line interval");
    std::cout << "{\"bits\":" << scope.bits << ",\"r\":" << scope.r << ",\"q\":" << scope.q
              << ",\"edge\":" << scope.edge << ",\"line_count\":" << bank.size()
              << ",\"begin\":" << begin << ",\"end\":" << end << ",\"gmp\":\"" << gmp_version
              << "\",\"lines\":[";
    std::optional<Hit> primitive;
    for (std::size_t i = begin; i < end; ++i) {
        const Line &line = bank[i];
        const Word count = line.raw - line.below, width = line.right - line.left + 1;
        const bool merge = count && count * std::bit_width(width) > width + count;
        Counts counts;
        if (count) primitive = merge ? scan_merge(line, scope, counts) : scan_binary(line, scope, counts);
        if (i != begin) std::cout << ',';
        emit(line, counts, count == 0 ? "none" : merge ? "merge" : "binary", i);
        if (primitive) break;
        require(counts.targets == count, "incomplete inverse range");
    }
    std::cout << "],\"complete\":" << (primitive ? "false" : "true") << ",\"hits\":[";
    if (primitive) std::cout << '[' << (*primitive)[0] << ',' << (*primitive)[1] << ',' << (*primitive)[2] << ']';
    std::cout << "]}\n";
}
