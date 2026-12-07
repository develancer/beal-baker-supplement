#include <algorithm>
#include <iostream>
#include <numeric>
#include <string>
#include <utility>
#include <vector>

namespace {
int modulo(int value, int modulus) {
    const int residue = value % modulus;
    return residue < 0 ? residue + modulus : residue;
}

int power(int value, int exponent, int modulus) {
    int result = 1;
    value = modulo(value, modulus);
    for (; exponent != 0; exponent /= 2, value = value * value % modulus) {
        if (exponent % 2 != 0) result = result * value % modulus;
    }
    return result;
}

struct Rule {
    int modulus;
    int count;
    std::vector<bool> allowed;
};

std::vector<int> accepted(int bound, const std::vector<Rule>& rules) {
    const int period = 72 * 5 * 7 * 11 * 13;
    std::vector<const Rule*> wheel, tail;
    for (const Rule& rule : rules) {
        if (rule.count == 0) return {};
        if (period % rule.modulus == 0) wheel.push_back(&rule);
        else if (rule.count < rule.modulus) tail.push_back(&rule);
    }
    std::sort(tail.begin(), tail.end(), [](const Rule* lhs, const Rule* rhs) {
        return lhs->count * rhs->modulus < rhs->count * lhs->modulus;
    });
    std::vector<int> found;
    for (int sign : {-1, 1}) {
        for (int r = 2; r <= std::min(bound, period + 1); ++r) {
            if (!std::all_of(wheel.begin(), wheel.end(), [&](const Rule* rule) {
                    return rule->allowed[modulo(sign * r, rule->modulus)];
                })) continue;
            for (int value = r; value <= bound; value += period) {
                if (std::all_of(tail.begin(), tail.end(), [&](const Rule* rule) {
                        return rule->allowed[modulo(sign * value, rule->modulus)];
                    })) found.push_back(sign * value);
            }
        }
    }
    std::sort(found.begin(), found.end());
    return found;
}
}

int main() {
    std::string label;
    int p, bound, fields;
    while (std::cin >> label >> p >> bound >> fields) {
        if (p < 19 || p > 151 || bound < 1 || bound > (1 << 29) || fields < 1) return 2;
        std::vector<Rule> rules;
        for (int index = 0; index < fields; ++index) {
            int modulus, n;
            if (!(std::cin >> modulus >> n) || modulus < 5 || modulus > 1009 || n < 0 || n > modulus)
                return 3;
            std::vector<bool> classes(modulus);
            for (int i = 0; i < n; ++i) {
                int residue;
                if (!(std::cin >> residue) || residue < 0 || residue >= modulus || classes[residue])
                    return 4;
                classes[residue] = true;
            }
            const int degree = modulus == 72 ? 1 : (modulus - 1) / std::gcd(12, modulus - 1);
            Rule rule{modulus, 0, std::vector<bool>(modulus)};
            for (int c = 0; c < modulus; ++c) {
                if (classes[power(c, p * degree, modulus)]) {
                    rule.allowed[c] = true;
                    ++rule.count;
                }
            }
            rules.push_back(std::move(rule));
        }
        auto found = accepted(bound, rules);
        std::cout << label << ' ' << found.size();
        for (int c : found) std::cout << ' ' << c;
        std::cout << '\n';
    }
    return std::cin.eof() ? 0 : 5;
}
