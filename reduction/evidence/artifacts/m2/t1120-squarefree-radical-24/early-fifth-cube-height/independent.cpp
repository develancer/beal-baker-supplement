// Walk the same literal pivots using the independent quotient-mask search.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main prior_independent_main
#include "../../t1086-fifth-residual-height-184/independent/segmented.cpp"
#undef main
#pragma GCC diagnostic pop
#include "literal_scope.hpp"

int main(int argc, char** argv) try {
    const auto literal = parse_scope(argc, argv);
    const Scope scope{3, literal.mark, literal.lower, literal.upper,
                      literal.pivots.front(), literal.pivots.back() + 1, false, false};
    const mpz_class cap = closed_cap(scope);
    mpz_class powered;
    mpz_ui_pow_ui(powered.get_mpz_t(), literal.pivots.back(), literal.mark);
    require(powered <= cap, "powered pivot exceeds the inclusive cap");
    Search scan(scope);
    for (const Base b : literal.pivots) {
        scan.pivot(b);
        if (scan.primitive) break;
    }
    scan.emit();
    return 0;
} catch (const std::exception& error) {
    std::cerr << error.what() << '\n';
    return 2;
}
