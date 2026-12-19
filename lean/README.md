# Lean formalizations

A Lean 4 project with Mathlib, set up on 2026-12-18. Lean v4.33.0 and Mathlib tag `v4.33.0` are the versions of
savarin/lean-spectral-theory (Palomar registry entry PALOMAR-2026-09-01-000004, Ezzeri Esa: the spectral theorem for
unbounded self-adjoint operators and Stone's theorem), so that library can be added as a dependency later.

## Build

Install elan (`brew install elan-init`), then from this folder:

```sh
lake exe cache get   # Mathlib's compiled files, about 7.5 GB in .lake/ (git-ignored)
lake build
```

To list the axioms a theorem uses, put `#print axioms Boussinesq.sharp2` (or `Boussinesq.sharp`) in a file that imports `Boussinesq` and run
`lake env lean <file>`. Every theorem below uses only `propext`, `Classical.choice` and `Quot.sound`, with no `sorry`.

## What is proved (`Boussinesq/Basic.lean`)

| Lean name | Statement in the papers |
|---|---|
| `sharp2_algebra`, `sharp2` | Part V, proof of Theorem 3.1, (eq:sharp2), first identity: with tau' = -abs(f)^2, X' = -conj(f) u, Y' = -conj(f) v, the derivative of X conj(Y)/tau is u# conj(v#) - u conj(v). It gives the unitarity of U (Theorem 3.1(i), Proposition 3.2) and is used in Theorem 3.7. Proved for arbitrary differentiable functions. |
| `left_factor` | The factor (r_j - r_i)/(r_j + conj r_i) of the left asymptotics after one insertion (direction 2 notes, check_hidden_many.py). |
| `null_jet` | A null vector of B_0 with first entry 0 has second entry 0 (Theorems V.3.6 and V.3.7: zeros of decaying solutions at real energy are double). |

## `Boussinesq/Sharp.lean` (2026-12-18)

| Lean name | Statement in the papers |
|---|---|
| `Lop`, `Bform`, `sharp` | Part V, proof of Theorem 3.1, (eq:sharp): H#(g - fY/tau) = Hg - (f/tau)(conj(lambda_0) Y - i B(g, f)), with q_1# = q_1 + 3(log tau)'' and p# = p - 3(Im(f' conj f)/tau)'. Stated divided by i, for L_3 with q_0 = ip, z_0 = -i lambda_0, so that i does not appear. Proved in any differential field of characteristic zero (Mathlib's `Derivation`), with conj f an independent element. Hypotheses: L_3 f = z_0 f, tau' = -f conj(f), Y' = -conj(f) g, B(f, conj f) = -(z_0 + conj z_0) tau. The conjugate equation for conj f is not needed. The proof expands every derivative by the Leibniz rule and uses the normalization of tau once, with multiplier -fY/tau^2 (found with sympy, scratch script). This is the identity that transforms solutions of H into solutions of H#, used in Theorem 3.1, Proposition 3.2 and the soliton constructions. |

## What is out of reach for now

The analytic statements (self-adjointness of H, Weyl solutions, Green's functions, spectral measures, Kotani theory,
controllability of transfer matrices) need a library of ordinary differential operators that does not exist in Mathlib.
The spectral theorem for unbounded self-adjoint operators exists in lean-spectral-theory (above), not in Mathlib.

**Scope of the formal check.** Smooth functions can have zero divisors. To apply the differential field theorem, take formal Taylor series at each observation point in the Laurent series field over the complex numbers. The Taylor map commutes with differentiation and products by the Leibniz rule. The constant term of the series of tau is positive, so division by tau stays within power series. Taking constant terms proves the identity at that point. This needs neither convergence of the Taylor series nor injectivity of the Taylor map. The passage to smooth functions and the operator domain arguments remain outside the formalization.
