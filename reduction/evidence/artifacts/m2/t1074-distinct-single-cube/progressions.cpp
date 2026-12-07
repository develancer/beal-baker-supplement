#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

// Forward T1074 engine with a matched option for the period-bucket sieve's
// modular conditions. The matched option still uses separate CRT traversal
// and unsigned 128-bit root arithmetic.
namespace {

using Wide = unsigned __int128;
using Word = std::uint64_t;

bool prime(unsigned n) {
    if (n < 2) return false;
    for (unsigned d = 2; d * d <= n; ++d)
        if (n % d == 0) return false;
    return true;
}

unsigned bit_length(Wide n) {
    const Word high = static_cast<Word>(n >> 64);
    return high ? 64 + std::bit_width(high) : std::bit_width(static_cast<Word>(n));
}

bool power_at_most(Wide base, unsigned exponent, Wide cap) {
    if (base == 0) return true;
    Wide result = 1;
    while (exponent != 0) {
        if ((exponent & 1) != 0) {
            if (result > cap / base) return false;
            result *= base;
        }
        exponent >>= 1;
        if (exponent != 0) {
            if (base > cap / base) return false;
            base *= base;
        }
    }
    return result <= cap;
}

// Each intermediate is at most base^exponent. Call only for bounded bases.
Wide power(Wide base, unsigned exponent) {
    Wide result = 1;
    while (exponent != 0) {
        if ((exponent & 1) != 0) result *= base;
        exponent >>= 1;
        if (exponent != 0) base *= base;
    }
    return result;
}

Word root_bound(Wide n, unsigned e) {
    Word lo = 0, hi = Word{1} << ((bit_length(n) + e - 1) / e);
    while (hi - lo > 1) {
        const Word mid = lo + (hi - lo) / 2;
        if (power_at_most(mid, e, n)) lo = mid;
        else hi = mid;
    }
    return lo;
}

Word exact_cube(Wide n) {
    if (n == 0) return 0;
    Word r = Word{1} << ((bit_length(n) + 2) / 3);
    while (true) {
        const Word next = (2 * r + static_cast<Word>(n / (Wide{r} * r))) / 3;
        if (next >= r) return Wide{r} * r * r == n ? r : 0;
        r = next;
    }
}

unsigned mod_power(unsigned a, unsigned p, unsigned m) {
    unsigned value = 1;
    while (p > 0) {
        if (p & 1) value = value * a % m;
        p >>= 1;
        if (p != 0) a = a * a % m;
    }
    return value;
}

enum class Sign : unsigned { sum, difference };

struct Bounds {
    Word lo, hi;
    Word size() const { return hi >= lo ? hi - lo + 1 : 0; }
};

struct Counts {
    Word ranged = 0, in_wheel = 0, tail_pass = 0, roots = 0, exact = 0;
};

struct Hit {
    Word first, pivot, cube;
    Sign sign;
};

// Complete preimages for a local cube-image shift, and the CRT increments
// to append one of them to an already classified base residue.
class Stage {
    const unsigned modulus;
    const Word previous;
    std::vector<std::vector<unsigned>> preimages;
    std::vector<std::vector<Word>> increments;

public:
    Stage(unsigned m, Word prior, unsigned p)
        : modulus(m), previous(prior), preimages(m), increments(m, std::vector<Word>(m)) {
        std::vector<bool> cubes(m);
        std::vector<unsigned> powers(m);
        for (unsigned a = 0; a < m; ++a) {
            cubes[mod_power(a, 3, m)] = true;
            powers[a] = mod_power(a, p, m);
        }
        unsigned inverse = 1;
        while (inverse < m && inverse * (prior % m) % m != 1) ++inverse;
        if (inverse == m) throw std::invalid_argument("noncoprime wheel");
        for (unsigned s = 0; s < m; ++s) {
            for (unsigned a = 0; a < m; ++a) {
                if (cubes[(powers[a] + s) % m]) preimages[s].push_back(a);
                increments[s][a] = prior * (((a + m - s) * inverse) % m);
            }
        }
    }

    void lift(const std::vector<Word> &old, std::vector<Word> &next,
              Wide y, Sign sign, Word hi) const {
        const unsigned r = y % modulus;
        const unsigned shift = sign == Sign::difference && r ? modulus - r : r;
        const auto &allowed = preimages[shift];
        next.clear();
        for (const Word a : old) {
            const auto &offset = increments[a % modulus];
            for (unsigned b : allowed)
                if (const Word value = a + offset[b]; value <= hi) next.push_back(value);
        }
    }

    Word product() const { return previous * modulus; }
};

template<unsigned L>
class Tail {
    std::array<std::array<unsigned char, L>, L> table{};

public:
    explicit Tail(unsigned p) {
        std::array<bool, L> cubes{};
        std::array<unsigned, L> powers{};
        for (unsigned a = 0; a < L; ++a) {
            cubes[mod_power(a, 3, L)] = true;
            powers[a] = mod_power(a, p, L);
        }
        for (unsigned r = 0; r < L; ++r)
            for (unsigned a = 0; a < L; ++a)
                table[r][a] = cubes[(powers[a] + r) % L];
    }

    const unsigned char *passes(Wide y, Sign sign) const {
        const unsigned r = y % L;
        return table[sign == Sign::difference && r ? L - r : r].data();
    }
};

class Sweep {
    unsigned p;
    bool use37, use127;
    std::vector<Stage> stages;
    std::vector<unsigned> factors;
    Word period = 1;
    std::vector<Word> residues, lifted;
    Tail<37> t37;
    Tail<43> t43;
    Tail<61> t61;
    Tail<67> t67;
    Tail<73> t73;
    Tail<79> t79;
    Tail<97> t97;
    Tail<103> t103;
    Tail<109> t109;
    Tail<127> t127;
    std::array<Counts, 2> counts{};
    std::vector<Hit> hits;

public:
    explicit Sweep(unsigned e, Word last, bool matched)
        : p(e), use37(!matched), use127(matched), t37(e), t43(e), t61(e), t67(e), t73(e),
          t79(e), t97(e), t103(e), t109(e), t127(e) {
        const std::array<unsigned, 6> local{9, 7, 13, 19, 31, 37};
        auto add = [&](unsigned m) {
            stages.emplace_back(m, period, p);
            period = stages.back().product();
            factors.push_back(m);
        };
        if (matched) {
            // These are the active head factors of the period-bucket sieve.
            // Keep 37 in the forward tail and move 64 into the CRT prefix.
            const unsigned preferred = last >= 100000000 ? 6 : last >= 1000000 ? 5 :
                last >= 10000 ? 4 : last >= 128 ? 3 : last >= 16 ? 2 : 0;
            Word bucket_period = 1;
            add(64);
            for (unsigned i = 0; i < local.size() &&
                 (i < preferred || last / bucket_period >= 64); ++i) {
                bucket_period *= local[i];
                if (local[i] == 37) use37 = true;
                else add(local[i]);
            }
        } else {
            for (unsigned m : {32u, 9u, 7u, 13u, 19u, 31u}) {
                if (period >= last) break;
                add(m);
            }
        }
    }

    void traverse(Bounds a, Word b, Wide y, Sign sign) {
        if (a.size() == 0) return;
        auto &c = counts[static_cast<unsigned>(sign)];
        c.ranged += a.size();
        residues.assign(1, 0);
        for (const auto &stage : stages) {
            stage.lift(residues, lifted, y, sign, a.hi);
            residues.swap(lifted);
            if (residues.empty()) return;
        }
        const auto *r37 = t37.passes(y, sign);
        const auto *r43 = t43.passes(y, sign);
        const auto *r61 = t61.passes(y, sign);
        const auto *r67 = t67.passes(y, sign);
        const auto *r73 = t73.passes(y, sign);
        const auto *r79 = t79.passes(y, sign);
        const auto *r97 = t97.passes(y, sign);
        const auto *r103 = t103.passes(y, sign);
        const auto *r109 = t109.passes(y, sign);
        const auto *r127 = t127.passes(y, sign);
        for (Word residue : residues) {
            const Word first = residue >= a.lo
                ? residue : residue + (a.lo - residue + period - 1) / period * period;
            if (first > a.hi) continue;
            c.in_wheel += 1 + (a.hi - first) / period;
            for (Word x = first; x <= a.hi; x += period) {
                if (!((!use37 || r37[x % 37]) && r43[x % 43] && r61[x % 61] && r67[x % 67] &&
                      r73[x % 73] && r79[x % 79] && r97[x % 97] && r103[x % 103] &&
                      r109[x % 109] && (!use127 || r127[x % 127]))) continue;
                ++c.tail_pass;
                const Wide value = power(x, p);
                const Wide w = sign == Sign::sum ? value + y
                    : value >= y ? value - y : y - value;
                if (w == 0) continue;
                ++c.roots;
                if (const Word z = exact_cube(w)) {
                    ++c.exact;
                    hits.push_back({x, b, z, sign});
                }
            }
        }
    }

    void print() const {
        std::cout << ",\"factors\":[";
        for (std::size_t i = 0; i < factors.size(); ++i)
            std::cout << (i ? "," : "") << factors[i];
        std::cout << "],\"period\":" << period << ",\"counts\":[";
        for (std::size_t i = 0; i < counts.size(); ++i) {
            const Counts &row = counts[i];
            std::cout << (i ? "," : "") << '[' << row.ranged << ',' << row.in_wheel
                      << ',' << row.tail_pass << ',' << row.exact << ']';
        }
        std::cout << "],\"roots\":[" << counts[0].roots << ',' << counts[1].roots << "],\"hits\":[";
        for (std::size_t i = 0; i < hits.size(); ++i) {
            const Hit &h = hits[i];
            std::cout << (i ? "," : "") << '[' << h.first << ',' << h.pivot << ',' << h.cube
                      << ',' << (h.sign == Sign::sum ? 1 : -1) << ']';
        }
        std::cout << "]}\n";
    }
};

unsigned mark(const char *arg) {
    const auto p = std::stoul(arg);
    if (p > 120 || (p != 4 && (p < 5 || !prime(p))))
        throw std::invalid_argument("bad higher mark");
    return static_cast<unsigned>(p);
}

void controls() {
    for (Word a : {Word{1}, Word{2}, Word{37}, Word{1} << 20, Word{1} << 40}) {
        const Wide w = Wide{a} * a * a;
        if (exact_cube(w) != a || exact_cube(w + 1) != 0 || exact_cube(w - 1) != 0)
            throw std::runtime_error("exact cube boundary");
    }
    if (root_bound(Wide{1} << 120, 4) != Word{1} << 30 ||
        root_bound((Wide{1} << 120) - 1, 5) != (Word{1} << 24) - 1)
        throw std::runtime_error("bank boundary");
    std::cout << "{\"cube_controls\":15,\"bank_controls\":2}\n";
}

}  // namespace

int main(int argc, char **argv) {
    try {
        if (argc == 2 && std::string(argv[1]) == "controls") {
            controls();
            return 0;
        }
        const bool matched = argc > 1 && std::string(argv[1]) == "matched";
        if (matched) {
            ++argv;
            --argc;
        }
        if (argc < 3) throw std::invalid_argument("usage: [matched] pair|unit HEIGHT ...");
        const std::string mode(argv[1]);
        const auto bits = std::stoul(argv[2]);
        if (bits < 1 || bits > 120) throw std::invalid_argument("height outside supported range");
        const Wide height = Wide{1} << bits;
        if (mode == "pair" && argc == 7) {
            const auto p = mark(argv[3]), q = mark(argv[4]);
            const Word begin = std::stoull(argv[5]), end = std::stoull(argv[6]);
            const Word first_last = root_bound(height, p), last = root_bound(height, q);
            if (!(p < q && (p != 4 || q >= 11) && 2 <= begin && begin < end &&
                  end <= last + 1 && first_last >= 2)) throw std::invalid_argument("bad pivot slice");
            Sweep sweep(p, first_last, matched);
            for (Word b = begin; b < end; ++b) {
                const Wide y = power(b, q);
                sweep.traverse({2, root_bound(height - y, p)}, b, y, Sign::sum);
                sweep.traverse({2, first_last}, b, y, Sign::difference);
            }
            std::cout << "{\"mode\":\"pair\",\"bits\":" << bits << ",\"p\":" << p
                      << ",\"q\":" << q << ",\"first_last\":" << first_last
                      << ",\"pivot_last\":" << last << ",\"begin\":" << begin
                      << ",\"end\":" << end << ",\"raw\":" << (end - begin) * (first_last - 1);
            sweep.print();
        } else if (mode == "unit" && argc == 6) {
            const auto p = mark(argv[3]);
            const Word begin = std::stoull(argv[4]), end = std::stoull(argv[5]);
            const Word last = root_bound(height, p);
            if (!(2 <= begin && begin < end && end <= last + 1))
                throw std::invalid_argument("bad unit slice");
            Sweep sweep(p, last, matched);
            sweep.traverse({begin, std::min(end - 1, root_bound(height - 1, p))}, 1, 1, Sign::sum);
            sweep.traverse({begin, end - 1}, 1, 1, Sign::difference);
            std::cout << "{\"mode\":\"unit\",\"bits\":" << bits << ",\"p\":" << p
                      << ",\"first_last\":" << last << ",\"begin\":" << begin
                      << ",\"end\":" << end << ",\"raw\":" << end - begin;
            sweep.print();
        } else {
            throw std::invalid_argument("bad command line");
        }
    } catch (const std::exception &error) {
        std::cerr << error.what() << '\n';
        return 2;
    }
}
