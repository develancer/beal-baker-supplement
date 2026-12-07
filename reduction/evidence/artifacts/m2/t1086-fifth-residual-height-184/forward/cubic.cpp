#include <gmpxx.h>
#include "primitive.hpp"

#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Wide = mpz_class;
using Word = unsigned long;
static_assert(sizeof(Word) == sizeof(std::uint64_t));
constexpr unsigned base_bits = 37;
constexpr Word head_37 = 29'425'851UL * 37;
constexpr Word head_43 = head_37 * 43;

static Word checked_pairs(Word a, Word b) {
    if (b && a > std::numeric_limits<Word>::max() / b)
        throw std::invalid_argument("raw pair count exceeds machine word");
    return a * b;
}

static bool prime(unsigned n) {
    if (n < 2) return false;
    for (unsigned d = 2; d * d <= n; ++d) {
        if (n % d == 0) return false;
    }
    return true;
}

static Wide power(Word a, unsigned n) {
    Wide out;
    mpz_ui_pow_ui(out.get_mpz_t(), a, n);
    return out;
}

static Word root_bound(const Wide& n, unsigned e) {
    if (n <= 0) return 0;
    Wide root;
    mpz_root(root.get_mpz_t(), n.get_mpz_t(), e);
    if (!root.fits_ulong_p() || root.get_ui() >= (Word(1) << base_bits))
        throw std::invalid_argument("high base bound exceeds exact progression bounds");
    return root.get_ui();
}

static unsigned mod_power(unsigned a, unsigned p, unsigned m) {
    unsigned value = 1;
    for (; p; p >>= 1, a = a * a % m) {
        if (p & 1) value = value * a % m;
    }
    return value;
}

struct Moduli {
    std::vector<unsigned> head;
    std::vector<unsigned> tail;
};

static Moduli moduli(unsigned s) {
    switch (s) {
        case 3: return {{9,7,13,19,61,31}, {37,43,139,67,73,79,97,103,109,127}};
        case 5: return {{25,31,41,61,11}, {71,101,131,151,181,191,211}};
        case 7: return {{49,29,43,71,113}, {127,197,211,239,281,337}};
        case 11: return {{121,23,353,67}, {89,199,331,397,419,463}};
        case 13: return {{169,53,131,79}, {157,313,443,521,547,599}};
        default: throw std::invalid_argument("unsupported target mark");
    }
}

struct Bounds {
    Word lo, hi;
    Word size() const { return hi >= lo ? hi - lo + 1 : 0; }
};

enum Sign : unsigned { sum, first_larger, second_larger };

struct Count {
    Word ranged = 0, after_crt = 0, root_tests = 0, exact = 0;
};

struct Hit {
    Word first, pivot;
    Wide target;
    Sign sign;
};

// Store every local preimage, including nonunits at prime-square moduli.
class Stage {
    unsigned modulus;
    Word previous;
    std::vector<std::vector<unsigned>> preimages;
    std::vector<std::vector<Word>> increments;

public:
    Stage(unsigned m, Word prior, unsigned p, unsigned s)
        : modulus(m), previous(prior), preimages(m), increments(m, std::vector<Word>(m)) {
        std::vector<bool> image(m);
        std::vector<unsigned> powers(m);
        for (unsigned a = 0; a < m; ++a) {
            image[mod_power(a, s, m)] = true;
            powers[a] = mod_power(a, p, m);
        }
        unsigned inverse = 1;
        while (inverse < m && inverse * (prior % m) % m != 1) ++inverse;
        if (inverse == m) throw std::invalid_argument("noncoprime CRT moduli");
        for (unsigned y = 0; y < m; ++y) {
            for (unsigned a = 0; a < m; ++a) {
                if (image[(powers[a] + y) % m]) preimages[y].push_back(a);
                increments[y][a] = prior * (((a + m - y) * inverse) % m);
            }
        }
    }

    void lift(const std::vector<Word>& old, std::vector<Word>& next, const Wide& y, Word limit) const {
        const auto& allowed = preimages[mpz_fdiv_ui(y.get_mpz_t(), modulus)];
        next.clear();
        const Word period = product();
        for (Word a : old) {
            const auto& offset = increments[a % modulus];
            for (unsigned b : allowed) {
                const Word lift = a + offset[b];
                // The same cosets are used with their reflection for the differences.
                if (lift <= limit || period - lift <= limit) next.push_back(lift);
            }
        }
    }

    Word product() const { return previous * modulus; }
};

class Tail {
    unsigned modulus;
    std::vector<unsigned char> table;

public:
    Tail(unsigned m, unsigned p, unsigned s): modulus(m), table(m*m) {
        std::vector<bool> image(m);
        std::vector<unsigned> powers(m);
        for (unsigned a = 0; a < m; ++a) {
            image[mod_power(a, s, m)] = true;
            powers[a] = mod_power(a, p, m);
        }
        for (unsigned y = 0; y < m; ++y) {
            for (unsigned a = 0; a < m; ++a) table[y*m+a] = image[(powers[a] + y) % m];
        }
    }

    const unsigned char* row(const Wide& y, bool subtract) const {
        const Word r = mpz_fdiv_ui(y.get_mpz_t(), modulus);
        return table.data() + modulus * (subtract && r ? modulus-r : r);
    }

    bool allows(Word a, const unsigned char* row) const { return row[a % modulus]; }
};

class Sweep {
    unsigned p, s;
    unsigned extra_head;
    bool primitive_mode;
    Word last, period = 1;
    std::vector<Stage> stages;
    std::vector<unsigned> head;
    std::vector<Tail> tails;
    std::vector<Word> residues, lifted;
    std::vector<const unsigned char*> filters;
    std::array<Count, 3> counts{};
    std::vector<Hit> hits;
    primitive::Geometry geometry;

    template<unsigned... M, std::size_t... I>
    bool fixed_tails(Word a, std::index_sequence<I...>) const {
        return (... && filters[I][a % M]);
    }

    void target_test(Word a, unsigned q, Word b, const Wide& y, Sign sign, Count& row) {
        if (primitive_mode && !primitive::base_pair(s, a, b)) return;
        ++row.root_tests;
        const Wide x = power(a, p);
        Wide value;
        if (sign == sum) value = x+y;
        else if (sign == first_larger) value = x-y;
        else value = y-x;
        if (value <= 0) throw std::logic_error("nonpositive target in signed interval");
        Wide target;
        const bool exact = mpz_root(target.get_mpz_t(), value.get_mpz_t(), s);
        const Wide next = target + 1;
        Wide lower, upper;
        mpz_pow_ui(lower.get_mpz_t(), target.get_mpz_t(), s);
        mpz_pow_ui(upper.get_mpz_t(), next.get_mpz_t(), s);
        if (lower > value || value >= upper || exact != (lower == value))
            throw std::logic_error("incorrect target root bracket");
        if (exact) {
            if (primitive_mode) primitive::witness(s, q, a, b, target, sign);
            ++row.exact;
            hits.push_back({a, b, target, sign});
        }
    }

    template<Word Period = 0, unsigned... M>
    void traverse(Bounds span, unsigned q, Word b, const Wide& y, Sign sign) {
        if (span.size() == 0) return;
        auto& row = counts[sign];
        row.ranged += span.size();
        const bool difference = sign != sum;
        for (std::size_t i = 0; i < tails.size(); ++i) filters[i] = tails[i].row(y, difference);
        const Word step = Period ? Period : period;
        for (Word alpha : residues) {
            const Word r = difference && alpha != 0 ? step-alpha : alpha;
            const Word first = r >= span.lo ? r : r + (span.lo - r + step - 1)/step*step;
            if (first > span.hi) continue;
            row.after_crt += 1 + (span.hi-first)/step;
            for (Word a = first; a <= span.hi; a += step) {
                if constexpr (Period) {
                    if (!fixed_tails<M...>(a, std::make_index_sequence<sizeof...(M)>{})) continue;
                } else {
                    std::size_t i = 0;
                    for (; i < tails.size() && tails[i].allows(a, filters[i]); ++i) {}
                    if (i != tails.size()) continue;
                }
                target_test(a, q, b, y, sign, row);
            }
        }
    }

public:
    Sweep(unsigned p_mark, unsigned s_mark, Word bound, bool restricted, unsigned extra)
        : p(p_mark), s(s_mark), extra_head(extra), primitive_mode(restricted), last(bound) {
        Moduli rules = moduli(s);
        rules.head.insert(rules.head.end(), rules.tail.begin(), rules.tail.begin()+extra);
        rules.tail.erase(rules.tail.begin(), rules.tail.begin()+extra);
        for (unsigned m : rules.head) {
            if (period >= last) break;
            stages.emplace_back(m, period, p, s);
            period = stages.back().product();
            head.push_back(m);
        }
        for (unsigned m : rules.tail) tails.emplace_back(m, p, s);
        filters.resize(tails.size());
        if ((extra == 1 && period != head_37) || (extra == 2 && period != head_43))
            throw std::invalid_argument("expanded head period differs");
    }

    void reset() {
        counts = {};
        hits.clear();
        geometry = {};
    }

    void pivot(unsigned q, Word b, const Wide& y, const std::array<Bounds, 3>& spans) {
        primitive::Mask allowed{true, true, true};
        if (primitive_mode) {
            primitive::Ranges ranges{};
            for (unsigned i = 0; i < spans.size(); ++i) ranges[i] = {spans[i].lo, spans[i].hi};
            allowed = geometry.record(s, b, y, ranges);
        }
        bool any = false;
        for (unsigned i = 0; i < spans.size(); ++i) any = any || (allowed[i] && spans[i].size());
        if (!any) return;
        residues.assign(1, 0);
        for (const auto& stage : stages) {
            stage.lift(residues, lifted, y, last);
            residues.swap(lifted);
        }
        for (Sign sign : {sum, first_larger, second_larger}) {
            if (!allowed[sign]) continue;
            if (extra_head == 1) traverse<head_37,43,139,67,73,79,97,103,109,127>(spans[sign], q, b, y, sign);
            else if (extra_head == 2) traverse<head_43,139,67,73,79,97,103,109,127>(spans[sign], q, b, y, sign);
            else traverse(spans[sign], q, b, y, sign);
        }
    }

    void write() const {
        std::cout << ",\"period\":" << period << ",\"head_moduli\":[";
        for (std::size_t i = 0; i < head.size(); ++i) std::cout << (i ? "," : "") << head[i];
        std::cout << "],\"counts\":[";
        for (std::size_t i = 0; i < counts.size(); ++i) {
            const auto& c = counts[i];
            std::cout << (i ? "," : "") << '[' << c.ranged << ',' << c.after_crt << ',' << c.root_tests << ',' << c.exact << ']';
        }
        std::cout << ']';
        if (primitive_mode) geometry.write();
        std::cout << ",\"witnesses\":[";
        for (std::size_t i = 0; i < hits.size(); ++i) {
            const auto& h = hits[i];
            std::cout << (i ? "," : "") << '[' << h.first << ',' << h.pivot << ',' << h.target << ',' << h.sign << ']';
        }
        std::cout << "]}";
    }
};

struct Scope {
    unsigned low, high, target;
    Wide lower, upper;
};

static unsigned exponent(const char* arg, unsigned high) {
    const auto value = std::stoul(arg);
    if (value < 5 || value > high || !prime(static_cast<unsigned>(value))) throw std::invalid_argument("bad high mark");
    return static_cast<unsigned>(value);
}

static Word run_pair(const Scope& scope, unsigned p, unsigned q, Word begin, Word end, Word n, Sweep& sweep) {
    const Word last_q = root_bound(scope.upper, q);
    if (!(p < q && 2 <= begin && begin < end && end <= last_q+1)) throw std::invalid_argument("bad pivot slice");
    const Word raw = checked_pairs(n - 1, end - begin);
    const Word lower_p = root_bound(scope.lower, p);
    sweep.reset();
    for (Word b = begin; b < end; ++b) {
        const Wide y = power(b, q);
        const Bounds plus{
            std::max(Word(2), root_bound(scope.lower-y, p)+1), root_bound(scope.upper-y, p)};
        const Bounds left{std::max(lower_p, root_bound(y, p))+1, n};
        const Bounds right{2, y > scope.lower ? root_bound(y-1, p) : 0};
        sweep.pivot(q, b, y, {plus, left, right});
    }
    std::cout << "{\"p\":" << p << ",\"q\":" << q << ",\"first_last\":" << n << ",\"pivot_last\":" << last_q
              << ",\"begin\":" << begin << ",\"end\":" << end << ",\"raw\":" << raw;
    sweep.write();
    return last_q;
}

static void run_unit(const Scope& scope, unsigned p, Word begin, Word end, Word n, Sweep& sweep) {
    if (!(2 <= begin && begin < end && end <= n+1)) throw std::invalid_argument("bad unit slice");
    const Bounds plus{std::max(begin, root_bound(scope.lower-1, p)+1), std::min(end-1, root_bound(scope.upper-1, p))};
    const Bounds left{std::max(begin, root_bound(scope.lower, p)+1), end-1};
    sweep.pivot(0, 1, 1, {plus, left, Bounds{2, 0}});
    std::cout << "{\"p\":" << p << ",\"q\":0,\"first_last\":" << n << ",\"pivot_last\":1"
              << ",\"begin\":" << begin << ",\"end\":" << end << ",\"raw\":" << end-begin;
    sweep.write();
}

int main(int argc, char** argv) {
    try {
        if (argc > 1 && std::string(argv[1]) == "predicate") return primitive::probe(argc, argv);
        if (argc < 7) throw std::invalid_argument("expected MODE LOW HIGH TARGET P [Q] [BEGIN END]");
        const std::string mode(argv[1]);
        const auto low = std::stoul(argv[2]), high = std::stoul(argv[3]), s = std::stoul(argv[4]);
        if (low >= high || high > 438 || s > 13) throw std::invalid_argument("bad height or target scope");
        const bool below = mode == "pair-below";
        const Scope scope{static_cast<unsigned>(low), static_cast<unsigned>(high), static_cast<unsigned>(s),
                          Wide(1) << low, (Wide(1) << high) - unsigned(below)};
        const unsigned p = exponent(argv[5], scope.high);
        const Word n = root_bound(scope.upper, p);
        const unsigned extra = mode == "primitive-37" ? 1 : mode == "primitive-43" ? 2 : 0;
        const bool restricted = mode == "primitive" || extra;
        if (restricted && (p != 5 || s != 3 || high > 184 || (extra && high != 184)))
            throw std::invalid_argument("bad primitive cubic scope");
        Sweep sweep(p, scope.target, n, restricted, extra);
        std::cout << "{\"mode\":\"" << mode << "\",\"low\":" << low << ",\"high\":" << high << ",\"s\":" << s
                  << ",\"upper_decrement\":" << below << ",\"gmp\":\"" << gmp_version << "\",\"rows\":[";
        if ((mode == "pair" || below || restricted) && argc == 9) {
            run_pair(scope, p, exponent(argv[6], scope.high), std::stoul(argv[7]), std::stoul(argv[8]), n, sweep);
        } else if (mode == "row" && argc >= 7) {
            for (int i = 6; i < argc; ++i) {
                if (i != 6) std::cout << ',';
                const auto q = exponent(argv[i], scope.high);
                run_pair(scope, p, q, 2, root_bound(scope.upper, q)+1, n, sweep);
            }
        } else if (mode == "unit" && argc == 8) {
            run_unit(scope, p, std::stoul(argv[6]), std::stoul(argv[7]), n, sweep);
        } else {
            throw std::invalid_argument("bad progression arguments");
        }
        std::cout << "]}\n";
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 2;
    }
}
