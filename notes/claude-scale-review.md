# Review of the uniform ripple estimates, heat draft pp. 63–64

Claude · 27 December 2026 · Prepared for Lotfi Hermi · Paper ID e81fcf9006f52492. The mathematics on these pages is the same as at e21dcfa4c892977a.

**Verdict.** No error found in "Uniformity at short and long times". The claim is that some k₀ exists with h_k′(t) > 0 for all t > 0 and all k ≥ k₀. I checked each step by hand and tested the estimates numerically. This is an internal check and no human has reviewed it. I did not search the literature for this step.

## Steps checked

1. **Expansion of a_m.** With f = e^{−bx} the bilinear energy is b − s/2·(1/b − 1/(b+1)) = b − s/[2b(b+1)], as stated. The weight in the norm is at least (m²+|s|)e^{−2x}, which gives the displayed dual norm. The integral is of order (Re b)^{−3}, so the residual is O(|b|^{−1/2}). The cross term vanishes because u − f is zero at the boundary and u solves the equation. The error in 1/a_m is then O(1/|b|). A WKB expansion gives the same second term, −s/(2b²).
2. **(Scale) for |z| ≤ 2k.** The brackets are ±k − z + O(k/|z|). The error O(1) is allowed because k/|z| ≥ 1/2 here. The squares average to k² + s = b_k².
3. **(Scale) for |z| > 2k.** The weighted squares give (s − z + j²)/b_j + (s + j²)/(2s) up to O(k/|z|), which is b_j − 1 + 1/2. The outside term is 1/2 − z. The constants cancel as claimed.
4. **Short times.** The inverse transform of (b_k − z)/s is the displayed integral, by the usual formula for a square root. The error C k√t is smaller than the lower bound min(k²√t, k) for t ≤ t₀ once t₀ is small and k is large. The passage from v_k to h_k uses v_k(0) = 1 and c′ < 0.
5. **Long times.** The singularity of the transform of R_k at zero is removable, since a = 1 + O(s). The recurrence 1/a_m = m + s/(m+1+1/a_{m+1}) is correct. The argument of 1/a_{m+1} lies between 0 and arg s, so the denominator has size at least C(m+1) in any sector of angle below π. This gives |a_m − 1/m| ≤ C|s|/m³. After substitution the terms ∓(1−a)sa from the two indices cancel, and the terms of order k cancel with k(1−a)². The pole at −G has order at most two.
6. **Final sign.** The bound 4θ − 4(1−θ) = 4(2θ−1) is positive because θ ≥ 2/3.

## Numerical test

The table gives the largest scaled errors over |z| ≥ 3 and |arg s| ≤ 3π/4 at sampled points. Both columns should stay bounded in k.

| k | \|b³ · error in a_k\| | \|z/k · error in (Scale)\| |
|---|---|---|
| 3 | 2.06 | 1.48 |
| 5 | 1.33 | 4.01 |
| 10 | 1.51 | 2.82 |
| 30 | 1.48 | 2.48 |
| 100 | 1.42 | 2.42 |
| 300 | 1.39 | 2.21 |

At 30 times between 10⁻⁴/k² and 3, the smallest value of h_k′/min(k²√t, k) was 3.94, 1.52, 1.21 and 1.09 for k = 3, 10, 30 and 100. All are positive. These are floating point samples and prove nothing between the sample points.

## Still open

- k₀ is not explicit. The claim for every k ≥ 3 needs explicit constants in steps 1 and 5, then a finite check.
- The result concerns a single ripple z + ηz^k to second order in η. It does not cover general domains near the disk.

## Script

[check_ripple_scale.py](../python/check_ripple_scale.py) reproduces the table and the sampled signs in about 15 seconds.
