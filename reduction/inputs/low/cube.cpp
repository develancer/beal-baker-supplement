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

using Word = std::uint64_t;
constexpr std::array<unsigned, 6> head_moduli{9, 7, 13, 19, 31, 37};
constexpr std::array<unsigned, 10> tail_moduli{43, 61, 67, 73, 79, 97, 103, 109, 127, 64};

void require(bool property, const char *description) {
    if (!property) throw std::runtime_error(description);
}

bool prime(unsigned n) {
    if (n < 2) return false;
    for (unsigned d = 2; d <= n / d; ++d)
        if (n % d == 0) return false;
    return true;
}

unsigned power_mod(unsigned x, unsigned exponent, unsigned modulus) {
    Word answer = 1 % modulus, square = x % modulus;
    for (; exponent; exponent >>= 1) {
        if (exponent & 1) answer = answer * square % modulus;
        square = square * square % modulus;
    }
    return static_cast<unsigned>(answer);
}

std::vector<unsigned char> cube_image(unsigned modulus) {
    std::vector<unsigned char> allowed(modulus);
    for (unsigned a = 0; a < modulus; ++a) allowed[power_mod(a, 3, modulus)] = 1;
    return allowed;
}

unsigned root_floor(const mpz_class &cap, unsigned exponent) {
    mpz_class root;
    mpz_root(root.get_mpz_t(), cap.get_mpz_t(), exponent);
    require(root.fits_uint_p(), "base bound outside unsigned range");
    return static_cast<unsigned>(root.get_ui());
}

unsigned depth_for(unsigned last) {
    if (last >= 100000000) return 6;
    if (last >= 1000000) return 5;
    if (last >= 10000) return 4;
    if (last >= 128) return 3;
    if (last >= 16) return 2;
    return 0;
}

struct Entry {
    unsigned residue;
    std::array<std::uint8_t, tail_moduli.size()> tail;
};

struct Bank {
    unsigned p, depth, modulus = 1, last, last_index, remainder;
    Word all_indices;
    std::vector<unsigned> targets, offsets;
    std::vector<Entry> entries;

    Bank(unsigned p_, unsigned last_) : p(p_), depth(0), last(last_) {
        std::array<std::vector<unsigned char>, head_moduli.size()> images;
        const unsigned preferred = depth_for(last);
        while (depth < preferred || last/modulus >= 64) {
            require(depth < head_moduli.size(), "no available period for this bound");
            modulus *= head_moduli[depth];
            images[depth] = cube_image(head_moduli[depth]);
            ++depth;
        }
        // The entire CRT cube image is computed by direct residue powering.
        // This bank does not invert the higher power map.
        for (unsigned t = 0; t < modulus; ++t) {
            bool good = true;
            for (unsigned i = 0; i < depth; ++i)
                if (!images[i][t % head_moduli[i]]) {
                    good = false;
                    break;
                }
            if (good) targets.push_back(t);
        }
        last_index = last / modulus;
        remainder = last % modulus;
        require(last_index < 64, "period index does not fit its mask");
        all_indices = ~Word(0) >> (63-last_index);
        const unsigned length = std::min(modulus, last+1);
        offsets.resize(std::size_t(modulus)+1);
        entries.resize(length);
        std::vector<unsigned> keys(length);
        for (unsigned a = 0; a < length; ++a) {
            keys[a] = power_mod(a, p, modulus);
            ++offsets[keys[a]+1];
        }
        std::partial_sum(offsets.begin(), offsets.end(), offsets.begin());
        std::vector<unsigned> cursor(offsets.begin(), offsets.end()-1);
        for (unsigned a = 0; a < length; ++a) {
            Entry rec{a, {}};
            for (unsigned i = 0; i < tail_moduli.size(); ++i) rec.tail[i] = a % tail_moduli[i];
            entries[cursor[keys[a]]++] = rec;
        }
    }

    Word indices(unsigned a) const {
        Word within = all_indices >> (a > remainder);
        if (a < 2) {
            const unsigned start = (2-a+modulus-1)/modulus;
            within &= ~((Word(1) << start)-1);
        }
        return within;
    }
};

struct TailMasks {
    std::array<std::vector<Word>, tail_moduli.size()> filters;
    TailMasks(unsigned p, unsigned stride, unsigned max_k) {
        for (unsigned i = 0; i < tail_moduli.size(); ++i) {
            const unsigned m = tail_moduli[i], step = stride % m;
            const auto image = cube_image(m);
            std::vector<unsigned> powers(m);
            for (unsigned a = 0; a < m; ++a) powers[a] = power_mod(a, p, m);
            auto &table = filters[i];
            table.resize(m*m);
            for (unsigned y = 0; y < m; ++y) {
                for (unsigned a = 0; a < m; ++a) {
                    Word bits = 0;
                    unsigned base = a;
                    for (unsigned k = 0; k <= max_k; ++k) {
                        unsigned value = powers[base] + y;
                        if (value >= m) value -= m;
                        if (image[value]) bits |= Word(1) << k;
                        base += step;
                        if (base >= m) base -= m;
                    }
                    table[y*m+a] = bits;
                }
            }
        }
    }

    auto shift(const mpz_class &pivot, bool difference) const {
        std::array<const Word *, tail_moduli.size()> result{};
        for (unsigned i = 0; i < tail_moduli.size(); ++i) {
            const unsigned m = tail_moduli[i];
            unsigned y = mpz_fdiv_ui(pivot.get_mpz_t(), m);
            if (difference && y) y = m-y;
            result[i] = &filters[i][y*m];
        }
        return result;
    }
};

struct Witness {
    unsigned a, b, sign;
    Word cube_base;
    std::array<mpz_class, 3> terms;
};

struct Search {
    const mpz_class &cap;
    Bank bank;
    TailMasks tails;
    std::vector<Witness> witnesses;
    mpz_class x, y, target, root;
    Word seeds[2]{}, head[2]{}, tail[2]{}, roots[2]{}, pivots = 0;
    bool primitive = false;

    Search(const mpz_class &cap_, unsigned p) : cap(cap_), bank(p, root_floor(cap_, p)),
           tails(p, bank.modulus, bank.last_index) {}

    void exact(unsigned a, unsigned b, bool difference) {
        mpz_ui_pow_ui(x.get_mpz_t(), a, bank.p);
        unsigned kind = 0;
        if (!difference) target = x+y;
        else if (x >= y) {
            kind = 1;
            target = x-y;
        } else {
            kind = 2;
            target = y-x;
        }
        const mpz_class &height = !difference ? target : std::max(x, y);
        if (target <= 0 || height > cap) return;
        ++roots[difference];
        if (!mpz_root(root.get_mpz_t(), target.get_mpz_t(), 3)) return;
        require(root.fits_ulong_p(), "cube root outside witness type");
        const mpz_class &left = !difference ? x : std::min(x, y);
        const mpz_class &right = !difference ? y : target;
        witnesses.push_back({a, b, kind, root.get_ui(), {std::min(left, right), std::max(left, right), height}});
        primitive = std::gcd(a, b) == 1;
    }

    void pivot(unsigned b, unsigned q) {
        mpz_ui_pow_ui(y.get_mpz_t(), b, q);
        const unsigned m = bank.modulus, residue = mpz_fdiv_ui(y.get_mpz_t(), m);
        for (bool difference : {false, true}) {
            const auto filter = tails.shift(y, difference);
            for (unsigned t : bank.targets) {
                unsigned bucket = difference ? t+residue : t+m-residue;
                if (bucket >= m) bucket -= m;
                const unsigned begin = bank.offsets[bucket], end = bank.offsets[bucket+1];
                seeds[difference] += end-begin;
                for (unsigned i = begin; i < end; ++i) {
                    const Entry &entry = bank.entries[i];
                    Word indices = bank.indices(entry.residue);
                    head[difference] += std::popcount(indices);
                    for (unsigned s = 0; indices && s < tail_moduli.size(); ++s)
                        indices &= filter[s][entry.tail[s]];
                    tail[difference] += std::popcount(indices);
                    while (indices) {
                        const unsigned k = std::countr_zero(indices);
                        indices &= indices-1;
                        exact(entry.residue+k*m, b, difference);
                        if (primitive) return;
                    }
                }
            }
        }
        ++pivots;
    }

    void emit(unsigned bits, unsigned p, unsigned q, unsigned begin, unsigned end) const {
        std::cout << "{\"bits\":" << bits << ",\"p\":" << p << ",\"q\":" << q << ",\"begin\":" << begin
                  << ",\"end\":" << end << ",\"last_base\":" << bank.last << ",\"pivots\":" << pivots
                  << ",\"raw_pairs\":" << Word(bank.last-1)*pivots << ",\"head_modulus\":" << bank.modulus
                  << ",\"head_moduli\":[";
        for (unsigned i = 0; i < bank.depth; ++i) {
            if (i) std::cout << ',';
            std::cout << head_moduli[i];
        }
        std::cout << "],\"head_image\":" << bank.targets.size() << ",\"base_residues\":" << bank.entries.size()
                  << ",\"max_period_index\":" << bank.last_index << ",\"gmp\":\"" << gmp_version << "\""
                  << ",\"seeds\":[" << seeds[0] << ',' << seeds[1] << ']'
                  << ",\"head\":[" << head[0] << ',' << head[1] << ']'
                  << ",\"tail\":[" << tail[0] << ',' << tail[1] << ']'
                  << ",\"roots\":[" << roots[0] << ',' << roots[1] << ']'
                  << ",\"complete\":" << (primitive ? "false" : "true") << ",\"witnesses\":[";
        bool first = true;
        for (const auto &w : witnesses) {
            if (!first) std::cout << ',';
            first = false;
            std::cout << "{\"a\":" << w.a << ",\"b\":" << w.b << ",\"sign\":" << w.sign
                      << ",\"cube_base\":" << w.cube_base << ",\"terms\":[" << w.terms[0] << ','
                      << w.terms[1] << ',' << w.terms[2] << "]}";
        }
        std::cout << "]}\n";
    }
};

int main(int argc, char **argv) {
    require(argc == 7, "usage: periodic pair|unit BITS P Q BEGIN END");
    const std::string mode(argv[1]);
    const unsigned bits = std::stoul(argv[2]), p = std::stoul(argv[3]), q = std::stoul(argv[4]);
    const unsigned begin = std::stoul(argv[5]), end = std::stoul(argv[6]);
    require(1 <= bits && bits <= 120 && (p == 4 || (p >= 5 && p <= 113 && prime(p))), "invalid scope");
    const mpz_class cap = mpz_class(1) << bits;
    if (mode == "pair") {
        require(p < q && q <= 113 && prime(q) && (p != 4 || q >= 11), "invalid higher labels");
        require(2 <= begin && begin <= end && end <= root_floor(cap, q)+1, "invalid pivot bounds");
    } else {
        require(mode == "unit" && q == 0 && begin == 1 && end == 2, "invalid unit scope");
    }
    Search search(cap, p);
    for (unsigned b = begin; b < end; ++b) {
        search.pivot(b, mode == "pair" ? q : 1);
        if (search.primitive) break;
    }
    search.emit(bits, p, q, begin, end);
}
