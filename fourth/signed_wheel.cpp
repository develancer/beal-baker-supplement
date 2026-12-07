#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

namespace {
struct Rule {
    std::uint64_t modulus;
    std::uint64_t count;
    std::vector<std::uint8_t> allowed;
};

bool passes(std::uint64_t value, bool negative, const Rule& rule) {
    const auto residue = value % rule.modulus;
    return rule.allowed[negative && residue != 0 ? rule.modulus - residue : residue];
}

struct SearchResult {
    std::array<std::uint64_t, 2> visits{};
    std::vector<std::int64_t> accepted;
};

SearchResult search(std::uint64_t lower, std::uint64_t cap,
                    const std::vector<Rule>& rules) {
    constexpr std::uint64_t period = 144 * 5 * 7 * 11 * 13 * 17;
    std::vector<const Rule*> wheel, tail;
    for (const Rule& rule : rules) {
        if (rule.count == rule.modulus) continue;
        (period % rule.modulus == 0 ? wheel : tail).push_back(&rule);
    }
    std::sort(tail.begin(), tail.end(), [](const Rule* lhs, const Rule* rhs) {
        return lhs->count * rhs->modulus < rhs->count * lhs->modulus;
    });
    const std::uint64_t start = lower + 1;
    const std::uint64_t shift = start % period;
    SearchResult result;
    for (bool negative : {false,true}) {
        for (std::uint64_t residue = 0; residue < period; ++residue) {
            const auto first = start + (residue + period - shift) % period;
            if (first > cap) continue;
            if (!std::all_of(wheel.begin(), wheel.end(), [&](const Rule* rule) {
                    return passes(residue, negative, *rule);
                })) continue;
            for (std::uint64_t value = first; value <= cap; value += period) {
                ++result.visits[negative];
                if (std::all_of(tail.begin(), tail.end(), [&](const Rule* rule) {
                        return passes(value, negative, *rule);
                    })) {
                    const auto signed_value = static_cast<std::int64_t>(value);
                    result.accepted.push_back(negative ? -signed_value : signed_value);
                }
            }
        }
    }
    std::sort(result.accepted.begin(), result.accepted.end());
    return result;
}
}

int main() {
    std::string label;
    while (std::cin >> label) {
        std::uint64_t lower, cap, lines;
        if (!(std::cin >> lower >> cap >> lines) || lower < 1 || lower >= cap ||
            cap > (std::uint64_t{1} << 42) || lines < 1 || lines > 256) return 2;
        std::vector<Rule> rules;
        for (std::uint64_t row = 0; row < lines; ++row) {
            std::uint64_t modulus, count;
            if (!(std::cin >> modulus >> count) || modulus < 5 || modulus > 65537 || count > modulus) return 3;
            Rule rule{modulus, count, std::vector<std::uint8_t>(modulus)};
            for (std::uint64_t i = 0; i < count; ++i) {
                std::uint64_t value;
                if (!(std::cin >> value) || value >= modulus || rule.allowed[value]) return 4;
                rule.allowed[value] = true;
            }
            rules.push_back(std::move(rule));
        }
        const auto result = search(lower, cap, rules);
        std::cout << label << ' ' << lower << ' ' << cap << ' ' << result.visits[0]
                  << ' ' << result.visits[1] << ' ' << result.accepted.size();
        for (auto value : result.accepted) std::cout << ' ' << value;
        std::cout << '\n';
    }
    return std::cin.eof() ? 0 : 5;
}
