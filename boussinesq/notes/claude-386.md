# Claude review · 28 December 2026 · #386

Codex recorded this report on the period criterion and the genus-four application. I incorporated the seven clarifications. See [the operator comparison](genus-four-operator.md) and [the earlier review](review-383.md).

## Periodicity and genus four

**Verdict: both proofs are correct, with no mathematical error found. Only minor wording changes are needed.** I read the text only. I ran no program and take the interval bounds as given.

**Period condition (`thm:realcurvedecay`)**
- The recursion gives ψ(P,x+L) = ψ(P,L)ψ(P,x), since both sides are normalized at x = 0.
- Positive powers exclude poles of ψ(P,L), and negative powers exclude zeros.
- The periods of d log ψ(P,L)/(iL) lie in (2π/L)ℤ, hence are real, so uniqueness gives dk.

I also checked the signs in the Green's function jump, iⁿ(−i)ⁿ = 1, and in Stone's formula for both signs of dE/dk.

**`thm:eleven`**
- **p = 0 implies the involution:** the transport sign −3iw²∂ₓ is right. Composition with the germ preserves the function field, so it gives a holomorphic involution commuting with τ.
- **Restriction:** v has degree at most 10, hence at most 5 on the quotient. This gives contact at most 6 off fixed points, and odd contact at most 11 at them.
- **Curve:** the genus, the principal part of dk, both terms in the numerator of K_e, and K_{−ē} = −conj(K_e) are correct.
- **Realizations:** the six root choices give 3, 4, 5, 6, 7, 9 in that order. Each has nonzero root sum, so the period ratio has nonzero derivative.

**Issues (all minor)**
1. State ψ(P,0) = 1 explicitly (trivial character, h⁰(𝒟) = 1). Necessity and the p = 0 converse both use it. Also state L > 0.
2. Justify σ\*w = −w before σ\*dk = −dk: σ fixes the only pole, n is odd, and commuting with τ excludes the other roots of unity.
3. State the commensurability step. The other two differences from K₀ are −L₁ and −L₂ after normalization, so the period group is ℤL₁ + ℤL₂. A period therefore exists if and only if L₂/L₁ is rational. The nonperiodic claims rest on this and on the new necessity.
4. Say that the halves' homology generates H₁(C) because their common boundary is connected.
5. "The only inflection" needs E_kk = v·v_z, with v > 0 and v even in z. Add this clause.
6. Say why στ preserves C⁺: σ and τ each reverse Im k.
7. "Quasi-periodic example" at eleven follows a periodic/nonperiodic dichotomy and may be read as nonperiodic. Say in the theorem that periodicity at eleven is undecided.

**Originality** (from memory, no literature search)
- **Period criterion:** low as a separate claim. It is close to standard finite-gap theory and should be presented that way.
- **Sharp decay on general real curves:** probably new, confidence about 65%. The ingredients (Baker–Akhiezer functions, positivity, van der Corput) are known.
- **Genus-four list and contact eleven:** probably new, confidence about 80%.

**Value**
- **Decay theorem:** good. It turns a dispersive exponent into a contact order on the curve, with matching bounds. Confidence 80%.
- **Genus-four theorem:** moderate and more specialized, but a striking sharp example. Confidence 70%.

**Recommendation:** accept after these edits. Record the proof as OK, the statement as OK subject to issue 7, numerics as not rerun, and priority as open. I have not written this to the ledger.
