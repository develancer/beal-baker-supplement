#pragma once

#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

struct LiteralScope {
    unsigned mark, lower, upper;
    std::vector<unsigned long> pivots;
};

inline LiteralScope parse_scope(int argc, char** argv) {
    if (argc < 3) throw std::invalid_argument("expected q and at least one pivot base");
    const auto q = std::stoul(argv[1]);
    if (q != 13 && q != 14) throw std::invalid_argument("expected the literal mark 13 or 14");
    LiteralScope scope{static_cast<unsigned>(q), q == 13 ? 159u : 120u, q == 13 ? 178u : 147u, {}};
    unsigned long previous = 1;
    for (int i = 2; i < argc; ++i) {
        std::size_t end = 0;
        const auto pivot = std::stoul(argv[i], &end);
        if (end != std::string(argv[i]).size() || pivot <= previous || (q == 13 && std::gcd(pivot, 30UL) == 1)) {
            throw std::invalid_argument("invalid literal pivot order or arithmetic restriction");
        }
        scope.pivots.push_back(pivot);
        previous = pivot;
    }
    return scope;
}
