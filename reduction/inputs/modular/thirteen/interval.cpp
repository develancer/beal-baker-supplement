#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

namespace {
struct Rule {
    std::uint64_t modulus;
    std::size_t count;
    std::vector<bool> allowed;
};

bool passes(std::uint64_t value, bool negative, const Rule& rule) {
    const auto residue = value % rule.modulus;
    return rule.allowed[negative && residue != 0 ? rule.modulus - residue : residue];
}

std::vector<std::int64_t> search(std::uint64_t cap, const std::vector<Rule>& rules) {
    constexpr std::uint64_t period = 72 * 5 * 7 * 11 * 13 * 17;
    std::vector<const Rule*> wheel, tail;
    for (const Rule& rule : rules) {
        if (rule.count == 0) return {};
        if (rule.count == rule.modulus) continue;
        (period % rule.modulus == 0 ? wheel : tail).push_back(&rule);
    }
    std::sort(tail.begin(), tail.end(), [](const Rule* lhs, const Rule* rhs) {
        return lhs->count * rhs->modulus < rhs->count * lhs->modulus;
    });
    std::vector<std::int64_t> accepted;
    for (bool negative : {false,true}) {
        for (std::uint64_t r = 2; r <= std::min(cap, period + 1); ++r) {
            if (!std::all_of(wheel.begin(), wheel.end(), [&](const Rule* rule) {
                    return passes(r, negative, *rule);
                })) continue;
            for (std::uint64_t value = r; value <= cap; value += period) {
                if (std::all_of(tail.begin(), tail.end(), [&](const Rule* rule) {
                        return passes(value, negative, *rule);
                    })) {
                    const auto signed_value = static_cast<std::int64_t>(value);
                    accepted.push_back(negative ? -signed_value : signed_value);
                }
            }
        }
    }
    std::sort(accepted.begin(), accepted.end());
    return accepted;
}
}

int main() {
    std::string label;
    std::uint64_t cap, lines;
    while (std::cin >> label >> cap >> lines) {
        if (cap < 2 || cap > (std::uint64_t{1} << 35) || lines < 1 || lines > 170) return 2;
        std::vector<Rule> rules;
        for (std::uint64_t row = 0; row < lines; ++row) {
            std::uint64_t modulus, count;
            if (!(std::cin >> modulus >> count) || modulus < 5 || modulus > 1009 || count > modulus) return 3;
            Rule rule{modulus, count, std::vector<bool>(modulus)};
            for (std::uint64_t i = 0; i < count; ++i) {
                std::uint64_t value;
                if (!(std::cin >> value) || value >= modulus || rule.allowed[value]) return 4;
                rule.allowed[value] = true;
            }
            rules.push_back(std::move(rule));
        }
        const auto values = search(cap, rules);
        std::cout << label << ' ' << values.size();
        for (auto value : values) std::cout << ' ' << value;
        std::cout << '\n';
    }
    return std::cin.eof() ? 0 : 5;
}
