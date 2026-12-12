#include <gmpxx.h>

#include <algorithm>
#include <array>
#include <bit>
#include <charconv>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <string_view>
#include <vector>

using Word = std::uint64_t;
using Base = std::uint64_t;
using Counts = std::array<Word, 3>;
constexpr unsigned width = 64;
constexpr unsigned max_tail = 11;
constexpr unsigned max_height_bits = 184;
constexpr unsigned high_mark = 5;
static_assert(std::numeric_limits<unsigned long>::digits >= std::numeric_limits<Base>::digits);

void require(bool property, const char *description) {
    if (!property) throw std::runtime_error(description);
}

bool prime(unsigned n) {
    if (n < 2) return false;
    for (unsigned d = 2; d <= n/d; ++d)
        if (n % d == 0) return false;
    return true;
}

unsigned power_mod(unsigned x, unsigned e, unsigned m) {
    Word value = 1 % m, base = x % m;
    for (; e; e >>= 1) {
        if (e & 1) value = value*base % m;
        base = base*base % m;
    }
    return static_cast<unsigned>(value);
}

std::vector<unsigned char> power_image(unsigned s, unsigned m) {
    std::vector<unsigned char> image(m);
    for (unsigned a = 0; a < m; ++a) image[power_mod(a, s, m)] = 1;
    return image;
}

Base root_floor(const mpz_class &cap, unsigned exponent) {
    mpz_class root;
    require(cap >= 0, "negative base cutoff");
    mpz_root(root.get_mpz_t(), cap.get_mpz_t(), exponent);
    require(root.fits_ulong_p() && root.get_ui() < std::numeric_limits<Base>::max(),
            "base cutoff leaves no unsigned exclusive endpoint");
    return static_cast<Base>(root.get_ui());
}

struct Profile {
    std::vector<unsigned> head, tail;
};

Profile make_profile(unsigned s, unsigned high_bits) {
    if (high_bits <= 37) {
        if (s == 3) return {{2}, {7, 9, 13, 19}};
        return {{2}, {5, 13, 17, 29}};
    }
    if (s == 3) return {{9, 7, 13, 19, 61}, {43, 139, 67, 73, 79, 97, 103, 109, 127, 64}};
    return {{16, 5, 13, 17, 29}, {37, 41, 61, 73, 89, 97, 101, 109, 113, 137, 149}};
}

struct Interval {
    Base first = 2, last = 1;

    bool empty() const { return first > last; }
    Word count() const { return empty() ? 0 : Word(last)-first+1; }
};

struct QuotientMask {
    unsigned min_residue, max_residue;
    bool clip_low, clip_high;
    Word lower, upper;

    QuotientMask(Interval interval, unsigned modulus, Base start)
        : min_residue(static_cast<unsigned>(interval.first % modulus)),
          max_residue(static_cast<unsigned>(interval.last % modulus)),
          clip_low(interval.first/modulus >= start), clip_high(interval.last/modulus < start+width),
          lower(clip_low ? ~Word(0) << (interval.first/modulus-start) : ~Word(0)),
          upper(clip_high ? ~Word(0) >> (width-1-(interval.last/modulus-start)) : ~Word(0)) {}

    Word allowed(unsigned residue) const {
        return (lower << (clip_low && residue < min_residue)) & (upper >> (clip_high && residue > max_residue));
    }
};

Base reconstruct_base(unsigned alpha, Base k, unsigned period, Base last) {
    require(alpha < period && k <= last/period, "reconstructed base exceeds its quotient bank");
    const Base value = k*period+alpha;
    require(value <= last, "reconstructed base exceeds its bank");
    return value;
}

struct Entry {
    unsigned alpha;
    std::array<std::uint8_t, max_tail> residue;
};

struct Bank {
    unsigned period = 1;
    Base last;
    std::vector<unsigned> targets, offsets;
    std::vector<Entry> entries;

    Bank(unsigned s, Base last_, const Profile &shape) : last(last_) {
        require(shape.tail.size() <= max_tail &&
                std::all_of(shape.tail.begin(), shape.tail.end(), [](unsigned m) { return m <= 255; }),
                "tail residues do not fit their fields");
        std::vector<std::vector<unsigned char>> images;
        for (unsigned factor : shape.head) {
            require(std::gcd(period, factor) == 1, "CRT head factors must be coprime");
            period *= factor;
            images.push_back(power_image(s, factor));
        }
        for (unsigned t = 0; t < period; ++t) {
            bool acceptable = true;
            for (unsigned i = 0; i < shape.head.size(); ++i) {
                if (!images[i][t % shape.head[i]]) {
                    acceptable = false;
                    break;
                }
            }
            if (acceptable) targets.push_back(t);
        }
        const unsigned length = static_cast<unsigned>(std::min(Base(period), last+1));
        offsets.resize(std::size_t(period)+1);
        entries.resize(length);
        std::vector<unsigned> keys(length);
        for (unsigned a = 0; a < length; ++a) {
            keys[a] = power_mod(a, high_mark, period);
            ++offsets[keys[a]+1];
        }
        std::partial_sum(offsets.begin(), offsets.end(), offsets.begin());
        std::vector<unsigned> cursor(offsets.begin(), offsets.end()-1);
        for (unsigned a = 0; a < length; ++a) {
            Entry entry{a, {}};
            for (unsigned i = 0; i < shape.tail.size(); ++i) entry.residue[i] = a % shape.tail[i];
            entries[cursor[keys[a]]++] = entry;
        }
    }
};

struct MaskTable {
    unsigned modulus, step;
    std::vector<Word> sums, reverse;

    MaskTable(unsigned s, unsigned m, unsigned period)
        : modulus(m), step(period % m), sums(2*m*m), reverse(2*m*m) {
        const auto image = power_image(s, m);
        std::vector<unsigned> powers(m);
        for (unsigned a = 0; a < m; ++a) powers[a] = power_mod(a, high_mark, m);
        for (unsigned y = 0; y < m; ++y) {
            for (unsigned a = 0; a < m; ++a) {
                Word sum_bits = 0, reverse_bits = 0;
                unsigned base = a;
                for (unsigned j = 0; j < width; ++j) {
                    unsigned sum = powers[base]+y, diff = y+m-powers[base];
                    if (sum >= m) sum -= m;
                    if (diff >= m) diff -= m;
                    if (image[sum]) sum_bits |= Word(1) << j;
                    if (image[diff]) reverse_bits |= Word(1) << j;
                    base += step;
                    if (base >= m) base -= m;
                }
                // Duplicate each row so adding a segment shift needs no per-entry remainder.
                const unsigned offset = 2*y*m+a;
                sums[offset] = sums[offset+m] = sum_bits;
                reverse[offset] = reverse[offset+m] = reverse_bits;
            }
        }
    }

    const Word *row(unsigned y, unsigned sign) const {
        if (sign == 2) return &reverse[2*y*modulus];
        const unsigned shifted_y = sign == 1 && y ? modulus-y : y;
        return &sums[2*shifted_y*modulus];
    }

    unsigned segment_shift(Base start) const {
        return static_cast<unsigned>(start*step % modulus);
    }
};

struct Scope {
    unsigned s, q, low_bits, high_bits;
    Base begin, end;
    bool primitive_only, upper_minus_one;
};

mpz_class closed_cap(const Scope &scope) {
    return (mpz_class(1) << scope.high_bits) - static_cast<unsigned>(scope.upper_minus_one);
}

bool checked_target_root(const mpz_class &target, unsigned s, mpz_class &root,
                         mpz_class &root_power, mpz_class &next_root, mpz_class &next_power) {
    mpz_root(root.get_mpz_t(), target.get_mpz_t(), s);
    mpz_pow_ui(root_power.get_mpz_t(), root.get_mpz_t(), s);
    mpz_add_ui(next_root.get_mpz_t(), root.get_mpz_t(), 1);
    mpz_pow_ui(next_power.get_mpz_t(), next_root.get_mpz_t(), s);
    require(root_power <= target && target < next_power, "invalid exact root bracket");
    return root_power == target;
}

struct Witness {
    Base a, b;
    mpz_class c;
    unsigned sign;
};

struct Segment {
    Base quotient_begin, begin, end;
    Counts signed_counts{}, head{}, tail{}, roots{}, root_brackets{}, root_equalities{};
};

struct Pivot {
    Base b;
    std::array<Interval, 3> intervals;
    bool source_allowed;
    unsigned chart_mask;
};

bool source_pivot(unsigned s, Base b) {
    return s == 3 ? std::gcd(b, Base(30)) == 1 : !std::has_single_bit(b);
}

unsigned signed_chart_mask(unsigned s, const mpz_class &y) {
    if (s == 3) {
        const unsigned r = mpz_fdiv_ui(y.get_mpz_t(), 31);
        return (r == 12 || r == 19) ? 0u : 7u;
    }
    const unsigned r41 = mpz_fdiv_ui(y.get_mpz_t(), 41);
    if (r41 == 6 || r41 == 12 || r41 == 29 || r41 == 35) return 0;
    const unsigned r11 = mpz_fdiv_ui(y.get_mpz_t(), 11);
    return r11 == 7 ? 2u : r11 == 4 ? 5u : 7u;
}

template <typename Range>
void emit_numbers(const Range &values) {
    std::cout << '[';
    bool first = true;
    for (const auto &value : values) {
        if (!first) std::cout << ',';
        first = false;
        std::cout << value;
    }
    std::cout << ']';
}

struct Search {
    Scope scope;
    mpz_class low, cap;
    Profile shape;
    Bank bank;
    std::vector<MaskTable> tables;
    std::vector<Entry> matched;
    std::vector<Segment> segments;
    std::vector<Pivot> pivots;
    std::vector<Witness> witnesses;
    mpz_class x, y, target, root, root_power, next_root, next_power;
    Counts geometry{}, head{}, tail{}, roots{}, root_brackets{}, root_equalities{};
    std::ofstream *trace = nullptr;
    bool primitive = false;

    explicit Search(Scope scope_)
        : scope(scope_), low(mpz_class(1) << scope.low_bits), cap(closed_cap(scope)),
          shape(make_profile(scope.s, scope.high_bits)), bank(scope.s, root_floor(cap, high_mark), shape) {
        matched.reserve(bank.targets.size());
        for (unsigned m : shape.tail) tables.emplace_back(scope.s, m, bank.period);
        for (Base start = 0; start <= bank.last/bank.period; start += width) {
            const Base begin = reconstruct_base(0, start, bank.period, bank.last);
            const Base end = std::min((start+width)*bank.period, bank.last+1);
            segments.push_back({start, begin, end});
        }
    }

    void record_bracket(Base a, Base b, unsigned sign) {
        if (!trace) return;
        require(root.fits_ulong_p(), "certificate root exceeds 64-bit trace field");
        const std::array<Word, 3> values{a, b, static_cast<Word>(root.get_ui())};
        std::array<std::uint8_t, 25> bytes{};
        for (unsigned field = 0; field < values.size(); ++field)
            for (unsigned byte = 0; byte < 8; ++byte)
                bytes[8*field+byte] = static_cast<std::uint8_t>(values[field] >> (8*byte));
        bytes.back() = static_cast<std::uint8_t>(sign);
        trace->write(reinterpret_cast<const char *>(bytes.data()), bytes.size());
        require(trace->good(), "cannot write bracket trace");
    }

    void exact(Base a, Base b, unsigned sign, Segment &segment) {
        mpz_ui_pow_ui(x.get_mpz_t(), static_cast<unsigned long>(a), high_mark);
        if (sign == 0) target = x+y;
        else if (sign == 1) target = x-y;
        else target = y-x;
        const mpz_class &height = sign == 0 ? target : sign == 1 ? x : y;
        require(target > 0 && low < height && height <= cap, "unexpected signed height or positivity");
        ++segment.roots[sign];
        ++roots[sign];
        const bool equality = checked_target_root(target, scope.s, root, root_power, next_root, next_power);
        ++segment.root_brackets[sign];
        ++root_brackets[sign];
        record_bracket(a, b, sign);
        if (!equality) return;
        ++segment.root_equalities[sign];
        ++root_equalities[sign];
        witnesses.push_back({a, b, root, sign});
        primitive = std::gcd(a, b) == 1;
    }

    void match_head(unsigned sign, unsigned y_mod) {
        const unsigned period = bank.period;
        const unsigned shared = scope.primitive_only ? std::gcd(y_mod, period) : 1;
        matched.clear();
        for (unsigned t : bank.targets) {
            unsigned bucket = sign == 0 ? t+period-y_mod : sign == 1 ? t+y_mod : y_mod+period-t;
            if (bucket >= period) bucket -= period;
            // A prime of the CRT period dividing both powered terms also divides both bases.
            if (shared != 1 && std::gcd(bucket, shared) != 1) continue;
            matched.insert(matched.end(), bank.entries.begin()+bank.offsets[bucket],
                           bank.entries.begin()+bank.offsets[bucket+1]);
        }
    }

    void visit(Base b, unsigned sign, Interval interval, bool allowed) {
        if (interval.empty()) return;
        const unsigned period = bank.period, y_mod = mpz_fdiv_ui(y.get_mpz_t(), period);
        const Base first_segment = (interval.first/period)/width, last_segment = (interval.last/period)/width;
        std::array<const Word *, max_tail> pivot_rows{};
        if (allowed) {
            match_head(sign, y_mod);
            for (unsigned i = 0; i < tables.size(); ++i)
                pivot_rows[i] = tables[i].row(mpz_fdiv_ui(y.get_mpz_t(), tables[i].modulus), sign);
        }
        for (Base block = first_segment; block <= last_segment; ++block) {
            auto &segment = segments[block];
            const Interval subrange{std::max(interval.first, segment.begin), std::min(interval.last, segment.end-1)};
            segment.signed_counts[sign] += subrange.count();
            if (!allowed) continue;
            const Base start = segment.quotient_begin;
            const QuotientMask mask(interval, period, start);
            std::array<const Word *, max_tail> filters{};
            for (unsigned i = 0; i < tables.size(); ++i) filters[i] = pivot_rows[i] + tables[i].segment_shift(start);
            for (const Entry &entry : matched) {
                Word bits = mask.allowed(entry.alpha);
                segment.head[sign] += std::popcount(bits);
                for (unsigned j = 0; bits && j < tables.size(); ++j) bits &= filters[j][entry.residue[j]];
                segment.tail[sign] += std::popcount(bits);
                while (bits) {
                    const Base k = start + std::countr_zero(bits);
                    bits &= bits-1;
                    const Base a = reconstruct_base(entry.alpha, k, period, bank.last);
                    if (scope.primitive_only && (std::gcd(a, b) != 1 || (scope.s == 4 && std::has_single_bit(a)))) continue;
                    exact(a, b, sign, segment);
                    if (primitive) return;
                }
            }
        }
    }

    std::array<Interval, 3> signed_intervals() const {
        const Base sum_first = y > low ? 2 : std::max(Base(2), root_floor(low-y, high_mark)+1);
        const Base diff_first = std::max(Base(2), root_floor(std::max(low, y), high_mark)+1);
        return {{
            {sum_first, root_floor(cap-y, high_mark)},
            {diff_first, bank.last},
            {2, y > low ? root_floor(y-1, high_mark) : 1}
        }};
    }

    void pivot(Base b) {
        mpz_ui_pow_ui(y.get_mpz_t(), static_cast<unsigned long>(b), scope.q);
        const auto ranges = signed_intervals();
        const bool source = !scope.primitive_only || source_pivot(scope.s, b);
        const unsigned chart_mask = !scope.primitive_only ? 7u : source ? signed_chart_mask(scope.s, y) : 0u;
        for (unsigned sign = 0; sign < ranges.size(); ++sign) {
            geometry[sign] += ranges[sign].count();
            visit(b, sign, ranges[sign], chart_mask & (1u << sign));
            if (primitive) return;
        }
        pivots.push_back({b, ranges, source, chart_mask});
    }

    void emit() {
        for (const auto &segment : segments)
            for (unsigned sign = 0; sign < 3; ++sign) {
                head[sign] += segment.head[sign];
                tail[sign] += segment.tail[sign];
            }
        std::cout << "{\"s\":" << scope.s << ",\"q\":" << scope.q << ",\"low_bits\":" << scope.low_bits
                  << ",\"high_bits\":" << scope.high_bits << ",\"begin\":" << scope.begin << ",\"end\":" << scope.end
                  << ",\"primitive_only\":" << (scope.primitive_only ? "true" : "false")
                  << ",\"upper_minus_one\":" << (scope.upper_minus_one ? "true" : "false")
                  << ",\"last_a\":" << bank.last << ",\"raw\":" << Word(bank.last-1)*pivots.size()
                  << ",\"period\":" << bank.period << ",\"base_residues\":" << bank.entries.size()
                  << ",\"head_image\":" << bank.targets.size() << ",\"head_moduli\":";
        emit_numbers(shape.head);
        std::cout << ",\"tail_moduli\":";
        emit_numbers(shape.tail);
        std::cout << ",\"gmp\":\"" << gmp_version << "\",\"complete\":" << (primitive ? "false" : "true")
                  << ",\"signed_counts\":";
        emit_numbers(geometry);
        std::cout << ",\"head\":";
        emit_numbers(head);
        std::cout << ",\"tail\":";
        emit_numbers(tail);
        std::cout << ",\"roots\":";
        emit_numbers(roots);
        std::cout << ",\"root_brackets\":";
        emit_numbers(root_brackets);
        std::cout << ",\"root_equalities\":";
        emit_numbers(root_equalities);
        std::cout << ",\"pivots\":[";
        bool first = true;
        for (const auto &p : pivots) {
            if (!first) std::cout << ',';
            first = false;
            std::cout << "{\"b\":" << p.b << ",\"intervals\":[";
            for (unsigned sign = 0; sign < 3; ++sign) {
                if (sign) std::cout << ',';
                const auto &r = p.intervals[sign];
                std::cout << '[' << r.first << ',' << r.last << ']';
            }
            std::cout << "],\"source_allowed\":" << (p.source_allowed ? "true" : "false")
                      << ",\"chart_mask\":" << p.chart_mask << '}';
        }
        std::cout << "],\"segments\":[";
        first = true;
        for (const auto &seg : segments) {
            if (!first) std::cout << ',';
            first = false;
            std::cout << "{\"quotient_begin\":" << seg.quotient_begin << ",\"begin\":" << seg.begin
                      << ",\"end\":" << seg.end << ",\"signed_counts\":";
            emit_numbers(seg.signed_counts);
            std::cout << ",\"head\":";
            emit_numbers(seg.head);
            std::cout << ",\"tail\":";
            emit_numbers(seg.tail);
            std::cout << ",\"roots\":";
            emit_numbers(seg.roots);
            std::cout << ",\"root_brackets\":";
            emit_numbers(seg.root_brackets);
            std::cout << ",\"root_equalities\":";
            emit_numbers(seg.root_equalities);
            std::cout << '}';
        }
        std::cout << "],\"witnesses\":[";
        first = true;
        for (const auto &w : witnesses) {
            if (!first) std::cout << ',';
            first = false;
            std::cout << '[' << w.a << ',' << w.b << ',' << w.c << ',' << w.sign << ']';
        }
        std::cout << "]}\n";
    }
};

Base argument(const char *text) {
    Base value = 0;
    const std::string_view input(text);
    const auto parsed = std::from_chars(input.begin(), input.end(), value);
    require(parsed.ec == std::errc{} && parsed.ptr == input.end(), "invalid unsigned argument");
    return value;
}

void selftest() {
    const Bank bank(3, 6000, {{31}, {41}});
    unsigned maximum_bucket = 0;
    for (unsigned target = 0; target < bank.period; ++target) {
        std::vector<unsigned> actual;
        for (unsigned i = bank.offsets[target]; i < bank.offsets[target+1]; ++i)
            actual.push_back(bank.entries[i].alpha);
        std::vector<unsigned> literal;
        for (unsigned a = 0; a < bank.period; ++a)
            if (power_mod(a, high_mark, bank.period) == target) literal.push_back(a);
        require(actual == literal, "noninvertible fifth map lost a preimage");
        maximum_bucket = std::max(maximum_bucket, static_cast<unsigned>(actual.size()));
    }
    require(maximum_bucket == 5, "noninvertible bucket control did not exercise a collision");
    unsigned checked = 0;
    for (unsigned edge : {width*bank.period, 2*width*bank.period}) {
        for (unsigned begin = edge-6; begin <= edge+6; ++begin) {
            for (unsigned end = begin; end <= edge+6; ++end) {
                std::vector<Base> points;
                for (unsigned block = (begin/bank.period)/width; block <= (end/bank.period)/width; ++block) {
                    const unsigned start = block*width;
                    const QuotientMask mask({begin, end}, bank.period, start);
                    for (const auto &entry : bank.entries) {
                        Word bits = mask.allowed(entry.alpha);
                        while (bits) {
                            points.push_back(reconstruct_base(entry.alpha, start+std::countr_zero(bits),
                                                              bank.period, bank.last));
                            bits &= bits-1;
                        }
                    }
                }
                std::sort(points.begin(), points.end());
                std::vector<Base> expected(end-begin+1);
                std::iota(expected.begin(), expected.end(), begin);
                require(points == expected, "segmented mask lost or repeated a boundary point");
                ++checked;
            }
        }
    }
    std::cout << "{\"noninjective_period\":31,\"maximum_bucket\":" << maximum_bucket
              << ",\"checked_boundary_intervals\":" << checked << "}\n";
}

void root_test() {
    mpz_class root, lower, next, upper;
    std::cout << "{\"rows\":[";
    bool first = true;
    for (unsigned s : {3, 4}) {
        const unsigned power = 1u << s;
        for (unsigned value : {1u, power-1, power, power+1}) {
            const bool exact = checked_target_root(mpz_class(value), s, root, lower, next, upper);
            if (!first) std::cout << ',';
            first = false;
            std::cout << '[' << s << ',' << value << ',' << root << ',' << (exact ? 1 : 0) << ']';
        }
    }
    std::cout << "]}\n";
}

void width_test() {
    const Base last = root_floor(mpz_class(1) << max_height_bits, high_mark);
    std::cout << "{\"last_a\":" << last << ",\"rows\":[";
    bool first = true;
    for (unsigned s : {3, 4}) {
        const auto shape = make_profile(s, max_height_bits);
        const unsigned period = std::accumulate(shape.head.begin(), shape.head.end(), 1u,
                                                [](unsigned x, unsigned m) { return x*m; });
        const Base span = period*width;
        for (Base anchor : {Base(1) << 32, Base(1) << 36, last}) {
            const Base begin = anchor/span*span;
            for (Base center : {anchor, begin}) {
                const Interval window{center-6, std::min(last, center+6)};
                for (Base a = window.first; a <= window.last; ++a) {
                    const Base quotient = a/period, start = quotient/width*width;
                    const unsigned alpha = a % period;
                    const QuotientMask mask(window, period, start);
                    require(reconstruct_base(alpha, quotient, period, last) == a,
                            "wide quotient reconstruction differs");
                    for (unsigned bit = 0; bit < width; ++bit) {
                        const Base actual = (start+bit)*period+alpha;
                        require(bool(mask.allowed(alpha) & (Word(1) << bit)) ==
                                (actual >= window.first && actual <= window.last), "wide quotient mask differs");
                    }
                    if (!first) std::cout << ',';
                    first = false;
                    std::cout << '[' << s << ',' << period << ',' << a << ',' << quotient << ',' << alpha << ']';
                }
            }
        }
    }
    std::cout << "]}\n";
}

int main(int argc, char **argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "selftest") {
            selftest();
            return 0;
        }
        if (argc == 2 && std::string_view(argv[1]) == "root-test") {
            root_test();
            return 0;
        }
        if (argc == 2 && std::string_view(argv[1]) == "width-test") {
            width_test();
            return 0;
        }
        require(argc == 8 || argc == 9, "usage: segmented S Q L K BEGIN END primitive|all-gcd [--one-below|BRACKET_TRACE]");
        const Base s = argument(argv[1]), q = argument(argv[2]), low = argument(argv[3]), high = argument(argv[4]);
        require((s == 3 || s == 4) && q >= 7 && q <= high && low < high && high <= max_height_bits,
                "invalid target or cap");
        const std::string_view mode = argv[7];
        require(mode == "primitive" || mode == "all-gcd", "invalid source or gcd mode");
        require(mode == "all-gcd" || q >= 11, "primitive mode requires the residual prime roster");
        const bool trim = argc == 9 && std::string_view(argv[8]) == "--one-below";
        const Scope scope{static_cast<unsigned>(s), static_cast<unsigned>(q), static_cast<unsigned>(low),
                          static_cast<unsigned>(high), argument(argv[5]), argument(argv[6]), mode == "primitive", trim};
        require(prime(scope.q), "pivot mark is composite");
        const mpz_class cap = closed_cap(scope);
        require(2 <= scope.begin && scope.begin < scope.end && scope.end <= root_floor(cap, scope.q)+1,
                "invalid pivot interval");
        Search search(scope);
        std::ofstream trace;
        if (argc == 9 && !trim) {
            trace.open(argv[8], std::ios::binary);
            require(trace.good(), "cannot open bracket trace");
            search.trace = &trace;
        }
        for (Base b = scope.begin; b < scope.end; ++b) {
            search.pivot(b);
            if (search.primitive) break;
        }
        if (search.trace) {
            trace.close();
            require(!trace.fail(), "cannot close bracket trace");
        }
        search.emit();
        return 0;
    } catch (const std::exception &error) {
        std::cerr << error.what() << '\n';
        return 2;
    }
}
