#include <gmpxx.h>

#include <algorithm>
#include <array>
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
    Word value = 1 % modulus;
    Word square = x % modulus;
    for (; exponent; exponent >>= 1) {
        if (exponent & 1) value = value * square % modulus;
        square = square * square % modulus;
    }
    return static_cast<unsigned>(value);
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

struct Label {
    unsigned exponent;
    unsigned last_base;
    unsigned count() const { return last_base - 1; }
};

struct Domain {
    unsigned floor, low_bits, high_bits;
    mpz_class low, high;
    std::vector<Label> labels;

    Domain(unsigned floor_, unsigned low_bits_, unsigned high_bits_)
        : floor(floor_), low_bits(low_bits_), high_bits(high_bits_) {
        if (floor < 2 || low_bits >= high_bits || high_bits > 438)
            throw std::runtime_error("unsupported height or mark bounds");
        low = mpz_class(1) << low_bits;
        high = mpz_class(1) << high_bits;
        for (unsigned p = floor; p <= high_bits; ++p)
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

struct Place {
    unsigned modulus;
    std::vector<bool> image;

    unsigned negate(unsigned residue) const { return residue ? modulus - residue : 0; }
    bool allows(unsigned residue, bool difference) const {
        return image[residue] || (difference && image[negate(residue)]);
    }
};

std::vector<Place> places(unsigned exponent) {
    std::vector<Place> result;
    for (unsigned l = 2; l < 65536 && result.size() < 6; ++l) {
        if ((l - 1) % exponent || !prime(l)) continue;
        Place place{l, std::vector<bool>(l, false)};
        for (unsigned x = 0; x < l; ++x) place.image[power_mod(x, exponent, l)] = true;
        result.push_back(std::move(place));
    }
    if (result.size() != 6) throw std::runtime_error("insufficient small residue primes");
    return result;
}

struct Candidate {
    unsigned base;
    std::array<std::uint16_t, 3> tail;
};

struct Sieve {
    const std::vector<Place> &all_places;
    unsigned head = 0, tail = 0, modulus = 1;
    std::vector<unsigned> sum_targets, difference_targets;

    Sieve(const std::vector<Place> &places, unsigned middle_size, Word raw)
        : all_places(places) {
        if (raw >= 4096) {
            unsigned desired = middle_size >= 1000000 ? 3 : middle_size >= 4096 ? 2 : 1;
            for (; head < desired; ++head) {
                const Word larger = Word(modulus) * all_places[head].modulus;
                if (larger > (Word(1) << 24)) break;
                modulus = static_cast<unsigned>(larger);
            }
            tail = 3;
        }
        // Enumerate the CRT product image directly. For a difference with even
        // least mark allow either global sign here. Exact rooting uses |x-y|.
        for (unsigned t = 0; t < modulus; ++t) {
            bool plus = true, minus = true;
            for (unsigned i = 0; i < head; ++i) {
                const Place &p = all_places[i];
                const unsigned v = t % p.modulus;
                plus = plus && p.image[v];
                minus = minus && p.image[p.negate(v)];
                if (!plus && !minus) break;
            }
            if (plus) sum_targets.push_back(t);
            if (plus || minus) difference_targets.push_back(t);
        }
    }

    Candidate candidate(unsigned base, unsigned exponent) const {
        Candidate c{base, {}};
        for (unsigned i = 0; i < tail; ++i)
            c.tail[i] = power_mod(base, exponent, all_places[head + i].modulus);
        return c;
    }

    bool allows(const Candidate &x, const Candidate &y, bool difference) const {
        for (unsigned i = 0; i < tail; ++i) {
            const Place &p = all_places[head + i];
            unsigned residue = difference ? x.tail[i] + p.modulus - y.tail[i]
                                          : x.tail[i] + y.tail[i];
            if (residue >= p.modulus) residue -= p.modulus;
            if (!p.allows(residue, difference)) return false;
        }
        return true;
    }
};

struct Buckets {
    std::vector<unsigned> offsets;
    std::vector<Candidate> entries;

    Buckets(const Sieve &sieve, const Label &q)
        : offsets(std::size_t(sieve.modulus) + 1), entries(q.count()) {
        // These maps are evaluations of a periodic polynomial function, so
        // all bases in the same residue class have the same exact bucket.
        std::vector<unsigned> keys(std::min(sieve.modulus, q.last_base + 1));
        for (unsigned a = 0; a < keys.size(); ++a) keys[a] = power_mod(a, q.exponent, sieve.modulus);
        std::array<std::vector<std::uint16_t>, 3> tails;
        for (unsigned i = 0; i < sieve.tail; ++i) {
            const unsigned l = sieve.all_places[sieve.head + i].modulus;
            tails[i].resize(l);
            for (unsigned a = 0; a < l; ++a) tails[i][a] = power_mod(a, q.exponent, l);
        }
        for (unsigned a = 2; a <= q.last_base; ++a) ++offsets[keys[a % sieve.modulus] + 1];
        std::partial_sum(offsets.begin(), offsets.end(), offsets.begin());
        std::vector<unsigned> cursor(offsets.begin(), offsets.end() - 1);
        for (unsigned a = 2; a <= q.last_base; ++a) {
            Candidate c{a, {}};
            for (unsigned i = 0; i < sieve.tail; ++i)
                c.tail[i] = tails[i][a % tails[i].size()];
            entries[cursor[keys[a % sieve.modulus]]++] = c;
        }
    }
};

struct Counts {
    Word raw = 0, sum = 0, difference = 0, exact = 0, roots = 0;
};

struct Row {
    const Domain &domain;
    Hits &hits;
    unsigned least;
    const Label &middle;
    Sieve sieve;
    Buckets buckets;
    Counts counts;
    std::array<Word, 3> placed_roots{};
    std::vector<std::pair<unsigned, std::array<Word, 3>>> roots_by_mark;

    Row(const Domain &domain_, Hits &hits_, unsigned least_, const Label &middle_,
        const std::vector<Place> &places_, Word pivots)
        : domain(domain_), hits(hits_), least(least_), middle(middle_),
          sieve(places_, middle.count(), pivots * middle.count()), buckets(sieve, middle) {}

    void test(const mpz_class &x, unsigned y_base, bool difference) {
        ++counts.exact;
        const mpz_class y = power(y_base, middle.exponent);
        mpz_class target, root;
        if (difference) {
            const mpz_class &height = std::max(x, y);
            if (height <= domain.low) return;
            const mpz_class &small = std::min(x, y);
            target = height - small;
            if (target <= 1) return;
            ++counts.roots;
            ++placed_roots[y > x ? 1 : 2];
            if (mpz_root(root.get_mpz_t(), target.get_mpz_t(), least))
                hits.insert({std::min(small, target), std::max(small, target), height});
        } else {
            target = x + y;
            if (target <= domain.low || target > domain.high) return;
            ++counts.roots;
            ++placed_roots[0];
            if (mpz_root(root.get_mpz_t(), target.get_mpz_t(), least))
                hits.insert({std::min(x, y), std::max(x, y), target});
        }
    }

    void pivot(unsigned base, unsigned p) {
        counts.raw += middle.count();
        const Candidate x = sieve.candidate(base, p);
        const unsigned residue = power_mod(base, p, sieve.modulus);
        mpz_class power_x;
        bool have_x = false;
        for (bool difference : {false, true}) {
            const auto &targets = difference ? sieve.difference_targets : sieve.sum_targets;
            Word visits = 0;
            for (unsigned t : targets) {
                unsigned bucket = difference ? residue + sieve.modulus - t
                                             : t + sieve.modulus - residue;
                if (bucket >= sieve.modulus) bucket -= sieve.modulus;
                const unsigned start = buckets.offsets[bucket], end = buckets.offsets[bucket + 1];
                visits += end - start;
                for (unsigned i = start; i < end; ++i) {
                    const Candidate &y = buckets.entries[i];
                    if (!sieve.allows(x, y, difference)) continue;
                    if (!have_x) {
                        power_x = power(base, p);
                        have_x = true;
                    }
                    test(power_x, y.base, difference);
                }
            }
            (difference ? counts.difference : counts.sum) += visits;
        }
    }

    void emit(Word begin, Word end) const {
        std::cout << "{\"middle\":" << middle.exponent << ",\"middle_count\":" << middle.count()
                  << ",\"begin\":" << begin << ",\"end\":" << end
                  << ",\"bucket_modulus\":" << sieve.modulus << ",\"bucket_primes\":[";
        for (unsigned i = 0; i < sieve.head; ++i) {
            if (i) std::cout << ',';
            std::cout << sieve.all_places[i].modulus;
        }
        std::cout << "],\"tail_primes\":[";
        for (unsigned i = 0; i < sieve.tail; ++i) {
            if (i) std::cout << ',';
            std::cout << sieve.all_places[sieve.head + i].modulus;
        }
        std::cout << "],\"raw_pairs\":" << counts.raw << ",\"bucket_sums\":" << counts.sum
                  << ",\"bucket_differences\":" << counts.difference
                  << ",\"exact_pairs\":" << counts.exact << ",\"roots\":" << counts.roots
                  << ",\"roots_by_mark\":[";
        bool first = true;
        for (const auto& [mark, counts] : roots_by_mark) {
            if (!first) std::cout << ',';
            first = false;
            std::cout << '[' << mark << ',' << counts[0] << ',' << counts[1] << ',' << counts[2] << ']';
        }
        std::cout << "]}";
    }
};

void search_row(const Domain &domain, Hits &hits, const std::vector<Place> &local,
                unsigned least, std::size_t q, Word begin, Word end) {
    const Word total = domain.count_from(q + 1);
    if (begin >= end || end > total) throw std::runtime_error("invalid pivot slice");
    Row row(domain, hits, least, domain.labels[q], local, total);
    Word offset = 0;
    for (std::size_t i = q + 1; i < domain.labels.size() && offset < end; ++i) {
        const Label &p = domain.labels[i];
        const Word next = offset + p.count();
        if (next > begin) {
            const unsigned first = static_cast<unsigned>(std::max(begin, offset) - offset + 2);
            const unsigned last = static_cast<unsigned>(std::min(end, next) - offset + 1);
            row.placed_roots = {};
            for (unsigned base = first; base <= last; ++base) row.pivot(base, p.exponent);
            row.roots_by_mark.emplace_back(p.exponent, row.placed_roots);
        }
        offset = next;
    }
    if (row.counts.raw != (end - begin) * domain.labels[q].count())
        throw std::runtime_error("unexpected pivot count");
    row.emit(begin, end);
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

void search_units(const Domain &domain, Hits &hits, Word begin, Word end) {
    if (begin >= end || end > domain.count_from(0)) throw std::runtime_error("invalid unit slice");
    Word count = 0, tested = 0, possible = 0, offset = 0;
    mpz_class height, target, root;
    for (const Label &p : domain.labels) {
        const Word next = offset + p.count();
        if (offset >= end) break;
        if (next > begin) {
            const unsigned first = static_cast<unsigned>(std::max(begin, offset) - offset + 2);
            const unsigned last = static_cast<unsigned>(std::min(end, next) - offset + 1);
            count += Word(last) - first + 1;
            const unsigned start = std::max(first, root_floor(domain.low, p.exponent) + 1);
            for (unsigned base = start; base <= last; ++base) {
                mpz_ui_pow_ui(height.get_mpz_t(), base, p.exponent);
                mpz_sub_ui(target.get_mpz_t(), height.get_mpz_t(), 1);
                ++tested;
                if (!mpz_perfect_power_p(target.get_mpz_t())) continue;
                ++possible;
                for (const Label &q : domain.labels) {
                    if (q.exponent == p.exponent) continue;
                    if (mpz_root(root.get_mpz_t(), target.get_mpz_t(), q.exponent)) {
                        hits.insert({1, target, height});
                        break;
                    }
                }
            }
        }
        offset = next;
    }
    if (count != end - begin) throw std::runtime_error("unexpected unit-row count");
    std::cout << "\"begin\":" << begin << ",\"end\":" << end << ",\"unit_coverage\":" << count
              << ",\"tested_unit_rhs_labels\":" << tested << ",\"perfect_power_neighbors\":" << possible;
}

int main(int argc, char **argv) {
    if (argc < 5) throw std::runtime_error("usage: roots MODE FLOOR LOW_BITS HIGH_BITS [MODE_ARGS]");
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
    } else if ((mode == "slice" && argc == 9) || (mode == "least" && argc == 7)) {
        const unsigned r = std::stoul(argv[5]);
        const std::size_t least_index = domain.label_index(r);
        const unsigned first_q = std::stoul(argv[6]);
        const auto local = places(r);
        std::cout << "\"least\":" << r << ",\"rows\":[";
        if (mode == "slice") {
            const std::size_t q = domain.label_index(first_q);
            if (q <= least_index) throw std::runtime_error("invalid middle mark");
            search_row(domain, hits, local, r, q, std::stoull(argv[7]), std::stoull(argv[8]));
        } else {
            bool first = true;
            for (std::size_t q = least_index + 1; q + 1 < domain.labels.size(); ++q) {
                if (domain.labels[q].exponent < first_q) continue;
                if (!first) std::cout << ',';
                first = false;
                search_row(domain, hits, local, r, q, 0, domain.count_from(q + 1));
            }
        }
        std::cout << ']';
    } else {
        throw std::runtime_error("invalid mode or arguments");
    }
    write_hits(hits);
}
