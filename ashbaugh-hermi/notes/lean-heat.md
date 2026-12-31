# Theorem 1 in Lean, and a certificate for dimensions 2 to 633

Prepared for Lotfi Hermi by Claude · 27 December 2026 · [Heat.lean](../lean/Heat.lean) · [certify_gw.py](../python/certify_gw.py)

## 1. What Lean checks

| Lean name | Statement in [heat.tex](../tex/heat-trace-bound.tex) |
|---|---|
| `volume_unit_ball` | The formula for R_D² gives a ball of Lebesgue measure one |
| `radius_limit` | R_D²/D → 1/(2πe) along even D, by Stirling |
| `oscillator`, `copies` | The oscillator trace, and Z^m as the trace for m copies |
| `slope`, `gap_pos` | The inequality behind the coefficient 1/6, for every u > 0 |
| `envelope` | Z ≤ H(s)^d, the first inequality of Theorem 1 |
| `heat_bound`, `heat_bound_volume` | The bound with πe/6, at volume one and at volume V |
| `sharp` | One constant valid for all balls of even dimension at least 4 and all times is at most πe/6 |

There is no sorry. Lean reports only the axioms propext, Classical.choice and Quot.sound.

## 2. What is assumed

These are hypotheses of the theorems. Lean does not check them, and the file does not define the Dirichlet Laplacian.

1. **Luttinger's inequality** for the m-fold product domain, stated for the eigenvalue sums.
2. **Min–max against the oscillator.** Each ball level is assigned its own oscillator level, which is at most the ball level plus ω²R_D². Some oscillator levels may be left over. Lean uses only that the assignment is injective.
3. **Min–max on the angular trial spaces** in `sharp`. It uses only the binomial part of the multiplicity, which is smaller than the true one.

The theorems also assume that the heat trace of Ω and the sums for the comparison balls converge. For finite volume this follows from Kac's bound. The assumptions are slightly stronger than needed, because the proof uses only even powers m.

A referee should compare all of these assumptions with the paper. That the eigenvalues of Ω^m are the sums of eigenvalues of Ω is built into assumption 1.

`sharp` takes a fixed boundary layer of width η, lets the dimension grow and then lets η tend to zero. The paper uses η = D^(−1/3). The conclusion about the constant is the same. The statement that Z^(1/D) converges to H(s) is not formalized as such.

## 3. The Geisinger–Weidl range, certified

On p. 19 Geisinger and Weidl compare their bound (42) with the Harrell–Hermi expression numerically and report success for d ≤ 633. The script proves this comparison with interval arithmetic for **every d from 2 to 633 and every t > 0**. It uses 42,328 intervals and takes about two seconds. At d = 634 it certifies that the comparison fails at t = 0.0924177.

With their Corollary 9 this gives the Harrell–Hermi conjecture (4.8) for 2 ≤ d ≤ 633, **independently of our proof**.

Write x = λ̃t, α = σ_d + d/2 + 1, r = (4πt)^(1/2), and Q for the regularized upper incomplete gamma function. After division by Kac's bound the claim is e^(−t) ≥ Q(α, x) − (R)₊, where R = c₁ r Q(α−½, x) − c₂ r³ Q(α−3/2, x).

- **Short times, x ≤ x₀.** Use Q ≤ 1, 1 − e^(−t) ≤ t = r²/(4π) and R ≥ r(c₁Q(α−½, x₀) − c₂r²). One check at x₀ is enough.
- **Long times, x ≥ X.** Use Q(α, x) ≤ x^(α−1)e^(−x) / (Γ(α)(1 − (α−1)/x)). The logarithm of its ratio to e^(−t) decreases once x(1 − 1/λ̃) > α − 1.
- **Between.** Q decreases in x and r increases, so endpoint values bound each subinterval.

The Bessel zero in λ̃ is enclosed by a sign change. That it is the first zero uses the lower bound of Qu and Wong, Trans. Amer. Math. Soc. 351 (1999), 2833–2859, and the spacing of consecutive zeros. Codex confirmed that bound from the authors' abstract. [check_first_zeros.py](../python/check_first_zeros.py) also confirms every zero without it.

The constants agree with mpmath to at least 24 digits in five dimensions. The certificate refuses d = 634 and 640, as it should.

## 4. Not covered

Sections 3 to 8 of the paper, Luttinger's proof, Corollary 9 of Geisinger and Weidl, and priority. Codex [reviewed the Lean statements and the certificate](codex-heat-certificate.md) and found no blocking error. No mathematician has.
