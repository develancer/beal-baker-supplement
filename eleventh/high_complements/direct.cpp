#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main recorded_repeated_main
#include "../legacy/artifacts/m2/t1106-repeated-base-primes/independent/check.cpp"
#undef main
#pragma GCC diagnostic pop

namespace {

std::pair<Factors, Factors> partial_products(const Factors& weights, unsigned parity,
                                             unsigned cap) {
    Factors coprime{1}, divisible;
    for (size_t i = parity; i < weights.size(); i += 2) {
        const unsigned atom = weights[i];
        const unsigned limit = cap / atom;
        const size_t count = divisible.size();
        for (size_t j = 0; j < count; ++j)
            if (divisible[j] <= limit)
                divisible.push_back(divisible[j] * atom);
        const size_t coprime_count = coprime.size();
        auto& next = std::gcd(atom, 30u) > 1 ? divisible : coprime;
        for (size_t j = 0; j < coprime_count; ++j)
            if (coprime[j] <= limit)
                next.push_back(coprime[j] * atom);
    }
    std::sort(coprime.begin(), coprime.end());
    std::sort(divisible.begin(), divisible.end());
    return {coprime, divisible};
}

void examine(Search& search, const Factors& left, const Factors& right) {
    for (unsigned x : left) {
        const unsigned limit = search.cap / x;
        for (unsigned y : right) {
            if (y > limit)
                break;
            search.examine(x * y);
        }
    }
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 9)
            throw std::runtime_error("D k b-cap all|nonunit prime-upper a-exp b-exp c-exp");
        const unsigned loss = std::stoul(argv[1]), k = std::stoul(argv[2]);
        const unsigned cap = std::stoul(argv[3]), prime_upper = std::stoul(argv[5]);
        const std::string selection(argv[4]);
        const Exponents e{unsigned(std::stoul(argv[6])), unsigned(std::stoul(argv[7])),
                          unsigned(std::stoul(argv[8]))};
        if (loss < 1 || loss > 3 || k < 1 || k > 33 || cap == 0 ||
            cap >= (1u << 27) || (selection != "all" && selection != "nonunit") ||
            prime_upper > 1028 || !e.p || !e.q || !e.r)
            throw std::runtime_error("unsupported parameters");
        std::vector<Residues> tables;
        for (unsigned l = 2; l <= prime_upper; ++l)
            if (prime(l))
                tables.emplace_back(l, e);

        for (std::string line; std::getline(std::cin, line);) {
            std::istringstream input(line);
            mpz_class declared, radical = 1;
            if (!(input >> declared))
                throw std::runtime_error("missing radical");
            Factors factors;
            for (unsigned p; input >> p;) {
                if (p > 1100 || !prime(p) || (!factors.empty() && factors.back() >= p))
                    throw std::runtime_error("invalid prime order");
                factors.push_back(p);
                radical *= p;
            }
            if (!input.eof() || factors.size() != k || radical != declared)
                throw std::runtime_error("invalid radical factorization");
            Factors weights = factors;
            if (loss != 1) {
                auto atom = std::find(weights.begin(), weights.end(), loss);
                if (atom == weights.end())
                    throw std::runtime_error("repeated prime absent");
                *atom *= loss;
            }
            const mpz_class product = loss * radical;
            Search search(product, e, cap, tables);
            const auto [even_good, even_bad] = partial_products(weights, 0, cap);
            const auto [odd_good, odd_bad] = partial_products(weights, 1, cap);
            if (selection == "all")
                examine(search, even_good, odd_good);
            examine(search, even_bad, odd_good);
            examine(search, even_good, odd_bad);
            examine(search, even_bad, odd_bad);

            std::cout << radical << '\t' << search.divisors;
            for (const auto& [pivot, mask] : search.local_survivors)
                std::cout << "\tS," << pivot << ',' << mask;
            for (const auto& witness : search.witnesses)
                std::cout << "\tH," << witness;
            std::cout << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
