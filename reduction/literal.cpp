// Use the complete all-gcd signed-interval kernel for either literal exponent.
#define main archived_segmented_main
#include "segmented.cpp"
#undef main

int main(int argc, char **argv) try {
    require(argc == 5, "usage: literal Q HEIGHT_BITS BEGIN END");
    const auto q = argument(argv[1]);
    const auto h = argument(argv[2]);
    require((q == 13 || q == 14) && 14 <= h && h <= (q == 13 ? 178 : 147),
            "unsupported literal scope");
    const Scope scope{3u, static_cast<unsigned>(q), 0u, static_cast<unsigned>(h),
                      argument(argv[3]), argument(argv[4]), false, false};
    const auto cap = closed_cap(scope);
    require(2 <= scope.begin && scope.begin < scope.end && scope.end <= root_floor(cap, q)+1,
            "invalid pivot interval");
    Search search(scope);
    for (Base b = scope.begin; b < scope.end; ++b) {
        search.pivot(b);
        if (search.primitive) break;
    }
    search.emit();
    return 0;
} catch (const std::exception &error) {
    std::cerr << error.what() << '\n';
    return 2;
}
