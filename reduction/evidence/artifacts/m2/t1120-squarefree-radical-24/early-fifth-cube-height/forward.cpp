// Walk the certified signed intervals by shifted CRT progressions.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main prior_forward_main
#include "../../t1086-fifth-residual-height-184/forward/cubic.cpp"
#undef main
#pragma GCC diagnostic pop
#include "literal_scope.hpp"

int main(int argc, char** argv) try {
    const auto literal = parse_scope(argc, argv);
    const Wide low = Wide(1) << literal.lower;
    const Wide high = Wide(1) << literal.upper;
    const Word last = root_bound(high, 5);
    Sweep scan(5, 3, last, false, literal.mark == 13 ? 2 : 1);
    for (const Word b : literal.pivots) {
        const Wide powered = power(b, literal.mark);
        if (powered > high) throw std::invalid_argument("powered pivot exceeds the inclusive cap");
        const Bounds sum{std::max(Word(2), root_bound(low - powered, 5) + 1), root_bound(high - powered, 5)};
        const Bounds fifth_total{std::max(root_bound(low, 5), root_bound(powered, 5)) + 1, last};
        const Bounds pivot_total{2, powered > low ? root_bound(powered - 1, 5) : 0};
        scan.reset();
        scan.pivot(literal.mark, b, powered, {sum, fifth_total, pivot_total});
        std::cout << "{\"q\":" << literal.mark << ",\"b\":" << b;
        scan.write();
        std::cout << '\n';
    }
    return 0;
} catch (const std::exception& error) {
    std::cerr << error.what() << '\n';
    return 2;
}
