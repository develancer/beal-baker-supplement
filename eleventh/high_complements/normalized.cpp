#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main recorded_normalized_main
#include "../legacy/artifacts/m2/t1104-mixed-radicals/thirtytwo/forward/forward.cpp"
#undef main
#pragma GCC diagnostic pop

#include <gmpxx.h>

namespace {

void extend(std::vector<unsigned>& products, unsigned atom, unsigned cap) {
    const size_t size = products.size();
    for (size_t i = 0; i < size; ++i)
        if (products[i] <= cap / atom)
            products.push_back(products[i] * atom);
}

class PrefixProducts {
    std::vector<unsigned> previous;
    std::vector<unsigned> products;

public:
    const std::vector<unsigned>& get(const std::vector<unsigned>& factors,
                                     size_t split, unsigned cap) {
        const std::vector<unsigned> prefix(factors.begin(), factors.begin() + split);
        if (prefix != previous) {
            previous = prefix;
            products = {1};
            for (unsigned p : prefix)
                if (p > 5)
                    extend(products, p, cap);
            std::sort(products.begin(), products.end());
        }
        return products;
    }
};

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string(argv[1]) == "controls") {
            controls(make_moduli());
            return 0;
        }
        require(argc == 7, "D k b-cap all|nonunit first-prime prime-count");
        const unsigned loss = std::stoul(argv[1]), k = std::stoul(argv[2]);
        const unsigned cap = std::stoul(argv[3]), first_prime = std::stoul(argv[5]);
        const unsigned prime_count = std::stoul(argv[6]);
        const std::string selection(argv[4]);
        require(1 <= loss && loss <= 3 && 1 <= k && k <= 33 && cap > 0 &&
                cap < (1u << 27) && (selection == "all" || selection == "nonunit") &&
                first_prime >= 7 && (prime_count == 0 || prime_count == 80),
                "unsupported parameters");

        std::vector<Modulus> moduli;
        for (unsigned p = first_prime; moduli.size() < prime_count; ++p)
            if (prime(p))
                moduli.emplace_back(p);
        PrefixProducts prefix;
        for (std::string line; std::getline(std::cin, line);) {
            std::istringstream input(line);
            mpz_class declared, radical = 1;
            unsigned p, previous = 1;
            std::vector<unsigned> factors;
            require(bool(input >> declared), "missing radical");
            while (input >> p) {
                require(previous < p && p <= 1100 && prime(p), "invalid prime order");
                previous = p;
                factors.push_back(p);
                radical *= p;
            }
            require(input.eof() && factors.size() == k && radical == declared &&
                    (loss == 1 || std::binary_search(factors.begin(), factors.end(), loss)),
                    "invalid radical factorization");
            const mpz_class product = loss * radical;
            const auto moduli_for_product = select(moduli, product.get_str());
            const size_t split = std::min(size_t(24), factors.size());
            const auto& left = prefix.get(factors, split, cap);
            std::vector<unsigned> small{1}, right{1};
            for (size_t i = 0; i < factors.size(); ++i) {
                p = factors[i];
                if (p <= 5)
                    extend(small, p == loss ? p * p : p, cap);
                else if (i >= split)
                    extend(right, p, cap);
            }
            uint64_t count = 0;
            std::ostringstream survivors;
            for (unsigned small_part : small) {
                if (selection == "nonunit" && small_part == 1)
                    continue;
                for (unsigned right_part : right) {
                    if (right_part > cap / small_part)
                        continue;
                    const unsigned multiplier = small_part * right_part;
                    const auto end = std::upper_bound(left.begin(), left.end(), cap / multiplier);
                    count += end - left.begin();
                    for (auto it = left.begin(); it != end; ++it) {
                        const unsigned b = multiplier * *it;
                        if (const unsigned signs = sieve(moduli_for_product, b); signs)
                            survivors << "\tS," << b << ',' << signs;
                    }
                }
            }
            std::cout << radical << '\t' << count << survivors.str() << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
