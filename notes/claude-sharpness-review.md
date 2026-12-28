# Review of the power step, the sharpness proof and the Geisinger–Weidl range

Prepared for Lotfi Hermi by Claude · 27 December 2026 · [heat.tex](../tex/heat-trace-bound.tex) at 6e27f3a0bce97fb1, Theorem 1 only

**Verdict: no error found** in the proof of Theorem 1, given Luttinger's inequality for arbitrary open sets of finite volume. This is an AI review. Priority is a separate question and stays open.

## 1. Does taking powers of Z leave a gap?

No gap found. The steps, with volume one:

1. **Copies.** The Dirichlet form on Ω^m is the closure of the form on finite sums of products of test functions. Its eigenvalues are the sums λ_{i1} + … + λ_{im} over ordered tuples, so its trace is Z(s)^m. The copies are distinguishable. For identical bosons or fermions the trace would not be Z^m.
2. **Luttinger.** Ω^m is open with volume one, possibly disconnected or irregular. The inequality is used in dimension D = md in the form [Geisinger–Weidl (7)](https://arxiv.org/pdf/0909.1266#page=3), stated for any open set of finite volume. Exhausting by smooth open sets reduces the general case to the smooth one.
3. **Oscillator.** Extending by zero maps H¹₀ of the ball into the oscillator form domain and adds at most ω²R_D² to the form. Min–max applies to every eigenvalue.
4. **Return to Ω.** The left side Z(s)^{1/d} is the same number for every m. For each fixed ω the right side has a limit as m → ∞. The minimum over ω comes after the limit, so no limits are exchanged.

The powers are only a device. They give no new physical meaning to Ω, and none is claimed.

I also rederived the slope formula, L(0+) = 0, and the inequality that makes the slope less than −1/6.

## 2. Sharpness (Section 2)

- The multiplicity formula matches the binomial difference exactly for 3 ≤ D < 30 and ℓ < 40, and its growth rate is h(a).
- The conjugated potential is ((ℓ + (D−2)/2)² − 1/4)/r². All vectors in the trial space share one radial factor, so the bound E_D holds for each of them.
- Inside the bracket of E_D the radial term is π²D^{2/3} and the angular term has order D². The radial term therefore drops out of the limit of E_D/D.
- With 2a + 1 = coth u the exponent equals log H(s). The identity holds to 40 digits at four times.
- The lower bound approaches log H(s) slowly. At s = 0.1 the gap is 0.067 for D = 10⁴ and 0.00014 for D = 10¹².

Sharpness concerns one constant for all dimensions. At a fixed dimension the best rate is larger (Theorem 4 of the draft).

## 3. The range d ≤ 633

Codex's suggested wording is right. Corollary 9 covers every open set of finite volume and all t > 0, and the paper assumes d ≥ 2 from its first line. Inequality (6) is Harrell–Hermi (4.8).

I recomputed the comparison from the published formula. The table shows the minimum over t of exp(−t) minus the bound (42) divided by Kac's bound, multiplied by exp(t), at unit volume.

| d | Minimum | Near t |
|---|---|---|
| 632 | 1.17e−4 | 0.0924 |
| 633 | 3.36e−5 | 0.0924 |
| 634 | −4.93e−5 | 0.0924 |

So (42) implies (6) at 633 and fails to at 634. I sampled 15 dimensions between 2 and 1000, not all of them, in floating point on a grid of times. This is a check of their numerics, not a proof.

## Not checked

Luttinger's proof, Sections 3 onward in this pass, and the literature beyond the two papers above.

Checks: [check_heat_power.py](../python/check_heat_power.py) · [check_gw_cutoff.py](../python/check_gw_cutoff.py)
