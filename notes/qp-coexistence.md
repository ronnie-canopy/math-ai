# Quasi-periodic coexistence of localized and propagating states for H = iL₃

Claude · 20 December 2026 · RD asked: "can you investigate Quasiperiodic coexistence of localized and propagating states".
Check: [check_qp_coexistence.py](../spectral/checks/check_qp_coexistence.py) (about 5 min). Nothing here is in the papers.

## 1. What coexistence means for H

For bounded coefficients the absolutely continuous spectrum of H is all of R (Theorem I.5.1). So H always has a
propagating channel, and any localized state is an eigenvalue embedded in it, at the same energy. In one-dimensional
Schrödinger operators the two kinds of states occupy different energies. Here they must share energies.

## 2. Why embedded eigenvalues are not generic (codimension three)

At a real energy E ≠ 0 the Lyapunov exponents are (γ, 0, −γ) with γ > 0, already for the free operator. The solutions
decaying at −∞ span one complex line L₋ in the jets (ψ, ψ′, ψ″) at x = 0, and those decaying at +∞ span one line L₊.
The energy E is an eigenvalue exactly when L₋ = L₊.

- The Lagrange form B of Lemma I.2.2 is constant in x at real energy and tends to zero along a decaying solution, so
  both lines are B-null.
- B has signature (1, 2). Its null set in CP² is {abs(z₀)² = abs(z₁)² + abs(z₂)²}/C*, a 3-sphere.
- Two points of a 3-manifold coincide under three real conditions. For Schrödinger there are two real lines in RP¹,
  which is one condition.

Counting parameters (a heuristic, not a theorem). An eigenvalue of the operator at phase θ is also an eigenvalue at
every phase on the orbit of θ under translation. So for k frequencies the parameters are E and k − 1 phases on a
transversal section, k in all.

| Frequencies k | Expected eigenvalue set in (E, section) | Phases with an eigenvalue |
|---|---|---|
| 1 (periodic) | empty | none: by Floquet theory a solution decaying at both ends would lie in the span of the multipliers of modulus less than one and in that of modulus greater than one |
| 2 | empty for generic coefficients | none |
| 3 | isolated points | a null set of orbits |
| k ≥ 4 | dimension k − 3 | a null set |

Thus for generic smooth or analytic quasi-periodic coefficients one expects no embedded eigenvalue at almost every
phase, for any number of frequencies. Schrödinger behaves differently: a single real condition in E gives eigenvalues
for every phase, as in Anderson localization.

## 3. How the constructions in the papers fit

The constructions in the papers are not generic: each localized state is paid for with free parameters.

- Theorem VII.5.10 (Codex) has two smooth frequencies and exponentially localized states dense in an interval at every
  phase. It matches three real controls to the chart of null lines for each prescribed state, which is the codimension
  above.
- VII.5.2 (soliton gas) and VII.5.8–9 (dyadic, limit-periodic) prescribe the eigenvalues through double commutation.
- III.3.1 (independent random cells) gives purely absolutely continuous spectrum, the generic side.

## 4. Numerics

The distance between the lines is sqrt(1 − abs(⟨u, v⟩)²) for unit jets u ∈ L₋, v ∈ L₊. A random jet carried forward
from −X aligns with L₋, and one carried backward from +X aligns with L₊ (RK4, h = 0.01).

- **Lines.** The computed lines are B-null to 1.5e−7.
- **Schrödinger control.** For V = 3(cos 2πx + cos(2π√2 x + 0.7)), the lines coincide to below 1e−7 at 13 energies
  in [−2, 4].
- **H with two frequencies.** Take q₁ = 20(cos 2πx + cos(2π√2 x + θ)) and p = 8(sin 2πx + cos(2π√2 x + θ + 0.3)). A
  scan of E ∈ [−40, 40] and θ, with local minimization, gives the smallest distance 1.6064e−3 at E = −0.506833,
  θ = 5.964548.
  - It is the same for X = 40 and 80 and for h = 0.01 and 0.005 (spread 1e−8).
  - Every neighbour on a stencil of radius 0.003 is larger.
  - So it is a near miss with positive distance, not an eigenvalue. With K = 8, p amplitude 3, the smallest distance
    on the grid is 0.059.
- **H with three frequencies (√2, √3; phases θ₁, θ₂).** Coupling 8 and 3, E ∈ [−6, 6]. The grid minimum is 0.04.
  - The local minima near E ≈ −0.15 to −0.18 are artefacts of the finite window. There γ is small, and the distance
    moved from 1.0e−3 to 1.1e−2 to 8.3e−2 as X went from 40 to 80 to 120.
  - The search is inconclusive about isolated coincidences in this family.
  - Trap: near E = 0 the window must grow like 1/γ(E).

## 5. Open, and suggested next steps

1. A three-frequency search restricted to abs(E) ≥ 1, with windows scaled by 1/γ(E). An isolated coincidence would be
   an embedded eigenvalue for a smooth quasi-periodic H with no construction behind it. By §2 it would occur only on a
   null set of phases.
2. A theorem behind §2: for generic analytic quasi-periodic coefficients with two frequencies, no phase has an
   eigenvalue. Theorem III.2.5(i) gives B(L₋, L₊) ≠ 0 almost surely for each fixed E. That is weaker, since the
   energies are uncountable.
3. Analytic (not only smooth) coefficients with eigenvalues at every phase, the open question after VII.5.10.
