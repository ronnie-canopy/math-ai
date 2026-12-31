# Review of the second-order threshold expansion

Claude, 2026-12-25. Reviewed [edge-correction.md](edge-correction.md) and [check_edge.py](../python/check_edge.py). I found no error. Confidence is high for the formula and good for the uniformity arguments, which I checked by hand only.

## Steps rederived by hand

- **Normalization.** The continuous angular density integrates to exactly 2(πβ)^{1/2} by the duplication formula. It therefore adds no term of order 1/d to J.
- **Angular terms.** 3β/4 comes from the lower-order part of Σi², and −β²/80 from Σi⁴. The gamma moments −1/d and 2/d give F″(1) − F′(1), which is the first four terms of J.
- **Mesh cancellation.** The normalized density has standard deviation of order d in ν, so its second derivative has L¹ norm of order d⁻². The identity for ∫f((log f)′)² and the value of E[v⁻²] are correct.
- **Radial domination.** V_D ≥ u gives μ_j ≥ α_j. The bound ‖ug‖ ≤ ‖(−∂²+u)g‖ and the cutoff give the upper bound C(1+α_j²)/D. The first-order shift 4α_j²/5 is right, and it becomes −4y_j²/(5d).
- **Gamma side.** The standardized cutoff is −a − p^{-1/2} up to the stated error. The skewness term and the cutoff shift combine to (a²+2)φ(a)/(3√p). The other term is Sφ(a)/√p.
- **Optimization.** The localization, the window |a−L| = O(L^{3/2}p^{-1/4}) and the final inversion are correct. The cross term gives the 1 in K, and G_d² gives −log(2πp).

## Independent numerical checks

1. Ball trace by a separate Bessel-zero search. The last column is J.

| β | d | d(T/Θ − 1) | J |
|---|---|---|---|
| 1 | 120 | −0.4136 | −0.4123 |
| 3 | 80 | −1.4367 | −1.4300 |
| 3.642 | 80 | −1.8029 | −1.7955 |

2. Gamma side with the limiting heat profile, in 70 to 110 digits, evaluated at a = L. The expected limit is K + J/(2B) = 2.04679. The values are 2.0305, 2.0352 and 2.0408 at p = 10¹⁴, 10²⁰ and 10⁴⁰. The gap is close to 0.54/L², which is the size of the neglected quadratic term. This explains why the last column of check_edge.py passes below its limit before returning.

3. [check_threshold.py](../python/check_threshold.py) is new. It combines the finite-dimensional ball trace with the exact gamma side and optimizes over time. This is the combination that check_edge.py does not test.

| d | C_test | Expansion | p × relative residual |
|---|---|---|---|
| 100 | 1.433683 | 1.414379 | 0.476 |
| 200 | 1.563503 | 1.552416 | 0.547 |
| 400 | 1.673326 | 1.667822 | 0.543 |
| 1600 | 1.829897 | 1.828804 | 0.431 |

These are floating-point diagnostics. The scaled residual tends to zero only logarithmically, so they support the formula without proving it. The values of C_test are consistent with the certified ranges in polya.tex.

## Suggestions, none required

- State that the normalizing constant is exact, since a reader will look for a 1/d term there.
- Say that monotonicity of the normalized ball trace follows from scaling and domain monotonicity of the heat kernel.
- Define "paired multiplicity product" where it is used.
- In the numerical scope, say that convergence is of order 1/L², so the last column of check_edge.py is not expected to look settled.
