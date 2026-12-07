// Independent root counts for the least-prime and fourth-power searches.
#include <algorithm>
#include <array>
#include <bit>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>
#include <string_view>
#include <utility>
#include <vector>

using Wide = unsigned __int128;
using Word = std::uint64_t;
using Triple = std::array<Wide, 3>;
using Counts = std::array<Word, 3>;

unsigned argument(std::string_view text) {
    unsigned value;
    const auto parsed = std::from_chars(text.data(), text.data() + text.size(), value);
    if (parsed.ec != std::errc{} || parsed.ptr != text.data() + text.size())
        throw std::invalid_argument("expected an unsigned integer");
    return value;
}

bool prime(unsigned n) {
    for (unsigned d = 2; d * d <= n; ++d)
        if (n % d == 0) return false;
    return n >= 2;
}

Wide power(unsigned base, unsigned exponent, Wide cutoff) {
    if (base == 0) return 0;
    const Wide step = cutoff / base;
    Wide x = 1;
    for (unsigned i = 0; i < exponent; ++i) {
        if (x > step) return cutoff + 1;
        x *= base;
    }
    return x;
}

unsigned root(Wide value, unsigned exponent) {
    unsigned lo = 0, hi = 1U << 31;
    while (lo + 1 < hi) {
        const unsigned mid = lo + (hi - lo) / 2;
        if (power(mid, exponent, value) <= value) lo = mid;
        else hi = mid;
    }
    return lo;
}

unsigned power_mod(unsigned x, unsigned exponent, unsigned m) {
    unsigned result = 1;
    for (unsigned i = 0; i < exponent; ++i) result = (result * x) % m;
    return result;
}

unsigned inverse(unsigned a, unsigned m) {
    for (unsigned i = 1; i < m; ++i)
        if (a * i % m == 1) return i;
    throw std::runtime_error("moduli must be relatively prime");
}

std::vector<unsigned> moduli(unsigned h, unsigned mark, unsigned p, unsigned last) {
    const Wide cap = Wide(1) << h;
    Word pivots = 0;
    for (unsigned q = p + 1; q <= h; ++q)
        if (prime(q)) pivots += root(cap, q) - 1;
    const Word raw = (last - 1) * pivots;
    if (mark == 4) {
        std::vector<unsigned> result{41, 53, 61, 73, 89, 97};
        for (const auto& [bound, m] : std::array<std::pair<Word, unsigned>, 6>{{
                 {4096, 16}, {4096, 5}, {100000, 13}, {1000000, 17},
                 {100000000, 29}, {50000000000ULL, 37}}})
            if (raw >= bound) result.push_back(m);
        std::sort(result.begin(), result.end());
        return result;
    }
    if (raw < 4096) return {};
    std::vector<unsigned> result;
    for (unsigned k = 1; result.size() < 6; ++k)
        if (prime(1 + k * mark)) result.push_back(1 + k * mark);
    const unsigned want = last - 1 >= 1000000 ? 3 : last - 1 >= 4096 ? 2 : 1;
    unsigned count = 0;
    Word product = 1;
    while (count < want && product * result[count] <= (1U << 24)) product *= result[count++];
    result.resize(count + 3);
    return result;
}

struct Local {
    unsigned m;
    std::vector<unsigned> left, right;
    std::vector<bool> image;

    Local(unsigned modulus, unsigned p, unsigned q, unsigned mark)
        : m(modulus), left(m), right(m), image(m) {
        for (unsigned a = 0; a < m; ++a) {
            left[a] = power_mod(a, p, m);
            right[a] = power_mod(a, q, m);
            image[power_mod(a, mark, m)] = true;
        }
    }

    bool accepts(unsigned a, unsigned y, unsigned sign) const {
        const unsigned x = left[a];
        return image[(sign == 0 ? x + y : sign == 1 ? x + m - y : y + m - x) % m];
    }
};

struct Lift {
    Local local;
    unsigned period, unit;

    Lift(Local test, unsigned period)
        : local(std::move(test)), period(period), unit(inverse(period % local.m, local.m)) {}

    std::vector<unsigned> apply(const std::vector<unsigned>& classes, unsigned b, unsigned sign) const {
        const unsigned m = local.m, y = local.right[b % m];
        std::vector<unsigned> allowed;
        for (unsigned a = 0; a < m; ++a)
            if (local.accepts(a, y, sign)) allowed.push_back(a);
        std::vector<unsigned> next;
        next.reserve(classes.size() * allowed.size());
        for (unsigned alpha : classes) {
            const unsigned reverse = m - alpha % m;
            for (unsigned a : allowed)
                next.push_back(alpha + period * (((a + reverse) * unit) % m));
        }
        return next;
    }
};

struct Mask {
    Local local;
    unsigned unit;
    std::array<std::vector<Word>, 3> words;

    Mask(Local test, unsigned period) : local(std::move(test)), unit(inverse(period % local.m, local.m)) {
        const unsigned m = local.m;
        for (unsigned sign = 0; sign < words.size(); ++sign) {
            words[sign].resize(2 * m * m);
            for (unsigned y = 0; y < m; ++y) {
                const auto bit = [&](unsigned k) { return Word(local.accepts(k * (period % m) % m, y, sign)); };
                Word row = 0;
                for (unsigned i = 0; i < 64; ++i) row |= bit(i) << i;
                for (unsigned k = 0; k < m; ++k) {
                    words[sign][2 * m * y + k] = words[sign][2 * m * y + k + m] = row;
                    row = (row >> 1) | (bit(k + 64) << 63);
                }
            }
        }
    }

    const Word* at(unsigned alpha, unsigned b, unsigned sign) const {
        const unsigned m = local.m;
        return words[sign].data() + 2 * m * local.right[b % m] + (alpha % m) * unit % m;
    }
};

// Test the normalized dyadic condition directly on exact terms. Multiplication
// by 2^(v mod 4) retains the fourth-power class after removing a fourth power.
bool dyadic(Wide x, Wide y, Wide target) {
    Wide shared = x | y;
    unsigned v = 0;
    while ((shared & 1) == 0) {
        shared >>= 1;
        ++v;
    }
    const unsigned residue = static_cast<unsigned>((target >> v) & 255) << (v % 4);
    const unsigned bits = 8 + v % 4;
    if (residue == 0) return true;
    const unsigned w = std::countr_zero(residue);
    return w % 4 == 0 && ((residue >> w) - 1) % (1U << std::min(4U, bits - w)) == 0;
}

struct Search {
    const Wide cap;
    const unsigned mark, p, q, last;
    unsigned period = 1;
    std::vector<Lift> lifts;
    std::vector<Mask> masks;
    std::vector<std::vector<unsigned>> offsets;
    Counts counts{};
    std::set<Triple> hits;

    Search(unsigned h, unsigned mark, unsigned p, unsigned q)
        : cap(Wide(1) << h), mark(mark), p(p), q(q), last(root(cap, p)) {
        const auto all = moduli(h, mark, p, last);
        const unsigned limit = std::max(64U, last / 64);
        std::size_t factor = 0;
        while (factor < all.size() && period * all[factor] <= limit) {
            lifts.emplace_back(Local(all[factor], p, q, mark), period);
            period *= all[factor++];
        }
        for (; factor < all.size(); ++factor)
            masks.emplace_back(Local(all[factor], p, q, mark), period);
        offsets.resize(last / period / 64 + 1, std::vector<unsigned>(masks.size()));
        for (unsigned block = 0; block < offsets.size(); ++block)
            for (unsigned i = 0; i < masks.size(); ++i)
                offsets[block][i] = block * 64 % masks[i].local.m;
    }

    void test(unsigned a, Wide y, unsigned sign) {
        const Wide x = power(a, p, cap);
        if ((sign == 1 && x <= y) || (sign == 2 && y <= x)) return;
        const Wide target = sign == 0 ? x + y : sign == 1 ? x - y : y - x;
        if (target > cap || (mark != 4 && target == 1) || (mark == 4 && !dyadic(x, y, target))) return;
        ++counts[sign];
        if (power(root(target, mark), mark, target) == target) {
            Triple terms{x, y, target};
            std::sort(terms.begin(), terms.end());
            hits.insert(terms);
        }
    }

    void sweep(unsigned begin, unsigned end) {
        for (unsigned b = begin; b < end; ++b) {
            const Wide y = power(b, q, cap);
            for (unsigned sign = 0; sign < counts.size(); ++sign) {
                std::vector<unsigned> classes{0};
                for (const auto& lift : lifts) classes = lift.apply(classes, b, sign);
                for (unsigned alpha : classes) {
                    if (alpha > last) continue;
                    const unsigned first = (period + 1 - alpha) / period, past = (last - alpha) / period;
                    if (first > past) continue;
                    std::array<const Word*, 12> masks_at{};
                    for (unsigned i = 0; i < masks.size(); ++i) masks_at[i] = masks[i].at(alpha, b, sign);
                    for (unsigned block = first / 64; block <= past / 64; ++block) {
                        Word bits = ~Word(0);
                        if (block == first / 64) bits <<= first % 64;
                        if (block == past / 64) bits &= ~Word(0) >> (63 - past % 64);
                        for (unsigned i = 0; bits && i < masks.size(); ++i)
                            bits &= masks_at[i][offsets[block][i]];
                        while (bits) {
                            test(alpha + period * (64 * block + std::countr_zero(bits)), y, sign);
                            bits &= bits - 1;
                        }
                    }
                }
            }
        }
    }
};

std::string decimal(Wide n) {
    std::string result;
    do {
        result.push_back('0' + n % 10);
        n /= 10;
    } while (n);
    std::reverse(result.begin(), result.end());
    return result;
}

int main(int argc, char** argv) try {
    if (argc != 7) throw std::invalid_argument("usage: low-reference H MARK P Q BEGIN END");
    const unsigned h = argument(argv[1]), mark = argument(argv[2]), p = argument(argv[3]), q = argument(argv[4]);
    const unsigned begin = argument(argv[5]), end = argument(argv[6]);
    if ((h != 20 && h != 120) || (mark != 4 && (mark < 5 || !prime(mark))) ||
        mark >= p || p >= q || q > h || !prime(p) || !prime(q) || begin < 2 || begin >= end ||
        end > root(Wide(1) << h, q) + 1)
        throw std::invalid_argument("unsupported low reference scope");
    Search search(h, mark, p, q);
    search.sweep(begin, end);
    const auto [sum, left, right] = search.counts;
    std::cout << "[[" << sum << ',' << left << ',' << right << "],[";
    bool first = true;
    for (const auto& [a, b, c] : search.hits) {
        if (!first) std::cout << ',';
        first = false;
        std::cout << '[' << decimal(a) << ',' << decimal(b) << ',' << decimal(c) << ']';
    }
    std::cout << "]]\n";
    return 0;
} catch (const std::exception& error) {
    std::cerr << error.what() << '\n';
    return 1;
}
