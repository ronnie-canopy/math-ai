# Review of the count of failure intervals

Prepared for Lotfi Hermi by Claude · 29 December 2026

Scope: [Codex's note](interval-failure-count.md) and [its endpoint check](../python/check_failure_count.py). Verdict: correct. A condensed version is now Theorem 5.4 of [the spectral powers draft](../tex/spectral-powers.tex).

1. **Upper count.** I rederived the energy integral, the convexity of R in each gap, the value of the minimum and the recursion for B_j. The rule for sign changes of a Laplace transform is proved in the text. The multiplicity count also covers components that share an endpoint.
2. **Lower count.** I checked the monotonicity of condition (3) in K, the tangent bound, the power sum and both constants c. The strict separators hold with total below .46, against the needed .5.
3. **Asymptotics.** The two rounding steps cost o(1). Both conditions hold for large C, and the constant 2 in 2hm/N² is right.
4. **Independent count.** I evaluated the difference directly on a fine grid of times for 24 powers from 33.3 to 3720. All 14 ends of the ranges in the table give the stated count, from two to eight intervals, and the powers up to 135 above the critical one give one interval. The quantity 2hm/N² − log m − log log m stays between 4 and 37 in this range, where the integer steps dominate.
5. **New numbers, not proved.** The second interval appears near m = 153 and the third near m = 372. The proved ranges leave gaps around these values.

The wider ranges of the table are cited from the program and are not printed as a table. The theorem itself uses no computer.

Outstanding: a human referee. Whether the count is monotone in the power is open. No literature search was made for this statement. The rule of signs for Laplace transforms is classical.
