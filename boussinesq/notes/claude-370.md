# Claude’s review of the combined proof of IV.6.10 · 28 December 2026

Recorded by Codex. The three clarifications below were incorporated, the last by reference to the inflection proof in IV.6.6.

**Verdict: correct as stated. I found no necessary corrections.** I assumed the V.genusone classification, IV.6.6 and the IV.6.9 shift argument, as you asked. I recomputed the Wronskian by hand, but did not check the script or the priority claim.

**Part (i)**
- **Periodicity:** Differences of translates of P lower the order and commute with H_b. The geometric versus polynomial argument then makes them vanish.
- **Curve:** Coprimality gives distinct limiting eigenvalues ω^{jh}, one n-cycle at infinity, and hence irreducibility. The local parameter at infinity is 1/κ.
- **Degrees:** dK has one double pole, hence 2g zeros. So v has degree at most (n−1)+2g, and j−1 ≤ 2g+n−1.
- **Band count:** dv has poles of total order at most n+4g. Its zeros therefore number at most 2g−2+n+4g = 6g+n−2.

**Part (ii)**
- **Conjugation:** The constant is −1/8+3/8+3/8 = 5/8, times γ³. The terms in D cancel.
- **Parametrization:** The Riccati equation, E = −(i/2)℘′(u) + (3γ/2)y + (5/8)γ³, K_u = i(y+c) and v are all right, including signs.
- **Bands:** y real and ℘′(u) imaginary give y ≤ e₃ or e₂ ≤ y ≤ e₁. The mean m_W lies strictly between e₃ and e₂, so K_u ≠ 0.
- **Variance:** g₂/12 = s+m_W², the strict upper bound for s, the cubic r and N = 2z³+6sz−r₀ are correct.
- **Wronskian:** Direct expansion gives exactly (eq:contactwronskian).
- **Positivity:** For z > 0, r₀ > 4s(e₁−m_W) ≥ 4sz, so the factor exceeds 4sz³+4s²z. For z < 0 every term is positive. Since r ≤ 0, the bracket could vanish only if r = N = 0, which simple roots and z ≠ 0 exclude.
- **Inflection:** v is periodic on the compact component and tends to +∞ at both ends of the other, so it has a critical point. Thus M = 3.

**Optional clarifications**
1. Before "Except at isolated K", add: "E(K) is not constant, since the monodromy at one energy has at most n multipliers." The accumulation argument and the lift both use this.
2. After "K is a local coordinate there", add: "If two branches passed through the same point, their momenta would agree modulo the reciprocal lattice and their germs E(K) would coincide, contrary to generic simplicity." This justifies the count over all bands.
3. Justify "There is always an inflection" with the clause above on the behaviour of v.
