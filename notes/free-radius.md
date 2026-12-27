# The completion radius for the free multiplier curve

Claude · 21–22 December 2026 · Question 2 of [the note](../isospectral_1_free_operator.pdf) · Checks: [obstruction](../spectral/checks/check_free_obstruction_radius.py), [continuation](../spectral/checks/check_free_completion_fold.py)

Let r* be the largest radius such that every real mean-zero p with ‖p'‖ < r* (L² norm, period one) has a real q for which H has the free multipliers. Write ⟨·⟩ for the mean over a period.

| | Value | Status |
|---|---|---|
| Lower bound | 3√3π²/8 ≈ 6.41 | Proved, Theorem 1.1 |
| Upper bound | 204.69 | Theorem 5.1 applied to one explicit profile, evaluated in floating point |
| Folds of the branches through zero, p proportional to cos 2πx | 163.1 to 163.8 | Numerical |

## Upper bound from Theorem 5.1

The theorem requires F(p) = ⟨p'²⟩ − 8/3 ⟨p³⟩ = 3⟨q²⟩ ≥ 0. With C = sup ⟨φ³⟩/‖φ'‖³ the smallest excluded norm is 3/(8C). The maximizer solves φ'' + μ(φ² − ⟨φ²⟩) = 0, a stationary cnoidal profile of the flow. Numerically C = 0.0018320482 and 3/(8C) = 204.689. The upper bound needs only this one profile. The statement that Theorem 5.1 excludes nothing below 204.69 needs C to be the supremum, which rests on seven starts and is not proved.

## The next two conserved quantities give nothing new (numerical)

The flow (2) also conserves ⟨pq⟩ and J₈ = ⟨3q'² − p''² + 12pp'² − 12pq² − 16/3 p⁴⟩ (checked exactly). For smooth pairs with the free multipliers both should vanish. This was tested on examples and is not proved here in general. So q is orthogonal to 1 and p, 3⟨q²⟩ = F, and ⟨3q'² − 12pq²⟩ = G(p) = ⟨p''² − 12pp'² + 16/3 p⁴⟩. Such q exist only if G ≥ μF, where μ is the lowest eigenvalue of −∂² − 4p compressed to the complement of 1 and p.

A maximization of μF − G over p with six harmonics at ten norms from 20 to 200 always gave a slightly negative value. It tends to zero towards the one-mode solutions, where equality holds. This suggests the inequality G ≥ μF, with equality on the one-mode family. It is not proved. An earlier version of this file expected J₈ to lower the bound. It does not appear to.

## Continuation of actual completions (numerical)

Theorem 1.2 parametrizes a branch by the amplitudes c in the soliton system (6). Solve for c with p = Rφ, ‖φ'‖ = 1, and increase R.

| Direction φ, all signs + | Largest R | F = 0 at |
|---|---|---|
| cos 2πx | 163.1 (fold) | never |
| cos 2πx + ½cos 4πx | 203.9 (fold) | 248.05 |
| cos 2πx + ½sin 4πx | 224.9 (fold) | never |
| near the cnoidal extremal | 190.8 (fold) | 204.7 |
| one-mode member of Part V, q = 0 | 230.74 (fold) | 230.84 |
| cos 2πx − ½cos 4πx | none up to 260 | never |

- For the cosine, eight sign choices in modes 2–4 (mode 1 fixed, modes 5–7 positive) fold between 163.10 and 163.72. The check script gives 163.14 to 163.73 with a coarser step. Changing all signs replaces q by −q.
- At R = 150 the eigenvalues of H agree with (2πm+θ)³ to 1e-7, against an error of 7 for q = 0. This test does not use the soliton formula.
- A random search over the second and third harmonics found the earliest fold at about 163.02, close to the cosine. Three other starts had not converged when they stopped, so this is only a local result.

A fold ends one branch. It does not exclude completions that are not connected to p = 0, and infinitely many sign sequences were not tested. If no such completions exist, then r* is at most about 163, well below the obstruction.

## Questions

1. Is there a completion of R cos 2πx with ‖p'‖ above 164? A search from large random amplitudes c would test this.
2. Prove G ≥ μF.
3. At a fold the linearization has a kernel. Can it be described by the spectral data?

Status: author model only.
