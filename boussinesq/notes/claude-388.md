# Claude review · 28 December 2026 · #388

Claude read the outline and the extended proof separately. The second reading covers the positive differential and real poles. The last reading in [the genus-four report](claude-386.md) covers the converse period criterion. Codex recorded the reports verbatim. Separate claims suggested by the reviewer are outside the theorem.

## Outline

# Review #388

**Verdict: the proof is correct in structure, and I found no sign error.** One justification is wrong as written, although its conclusion holds (issue 1). One scope claim is too strong but easily repaired (issue 2). The rest are missing lines. I worked by hand from your message, opened no files or sources, and have not checked the genus-four data.

## Signs and counts checked

- **Im k.** `k = w + O(1/w)` on the oval at infinity fixes the constant in `Im k(τP) = -Im k(P)`, so `Im k = 0` on every oval. The maximum principle gives `Im k > 0` on `C_+`, the half where `Im w > 0` near infinity. Hopf's lemma then gives `dk ≠ 0` on the finite real locus. `dk` has `2g` zeros, `g` in each half.
- **Resolvent.** Near infinity, `∂_x^j ψ · ψ* dk/(E-z) ~ (iw)^j w^(-n) dw`. Its residue is 0 for `j < n-1` and `-i^(n-1)` for `j = n-1`, so the finite sum is `i^(n-1)`. The jump of `∂_x^(n-1) G` is `i · i^(n-1) = i^n = 1/(-i)^n`, as `H = (-i)^n ∂^n + ...` requires.
- **Adjoint.** Substituting `Q = τP` turns `conj G_z(y,x)` into `G_{conj z}(x,y)`, including the `-i`.
- **Real jump.** Where `dE/dk > 0`, the sheet enters `C_+` from `E+i0`. Where `dE/dk < 0`, it enters from `E-i0`. Both give `+i|dk/dE|`, hence `|dk|/2π`.
- **Degree.** `v = dE/dk` has at most `2g` finite poles and a pole of order `n-1` at infinity. Contact order `M` means `v - v_0` vanishes to order `M-1`, so `M ≤ 2g+n`.

## Issues

**1. τ-invariance of the character is not enough (must fix).** Let `δ` run from infinity to another oval inside `C_+`, and let `γ = δ - τδ`. Then `τγ = -γ`, so invariance gives only `χ(γ) = ±1`. If `χ(γ) = -1`, the product `f · conj f∘τ` equals `-|f|^2` on that oval. Positivity, and with it uniqueness, is then lost.

*Repair:* `∫_γ dk = 2i Im k = 0`, so `χ_x(γ) = 1` for every `x`. This condition is closed, so it holds on the orbit closure. State it in place of τ-invariance.

**2. "BA operators of all odd orders" is too broad (scope).** You treat one special divisor, `D + τD = (dk)_0`, for each curve. There `f_0 = 1` forces `ψ(P,0) = 1`, so the diagonal Green's function at `x = 0` equals its mean.

*Repair:* replace `dk` in the pairing, resolvent and spectral measure by a real differential `Ω_0` that
- has the same principal part at infinity,
- is nonnegative on the oriented real locus,
- has zero divisor `D + τD`.

Uniqueness, residues and kernel go through with `Ω_0`, while the phase still uses `k`. If `D` meets the real locus, bound the product `ψψ*Ω_0`, not `ψ` alone. For the lower bound at such a point, choose a translate with `ψ(P_0,·) ≠ 0`. The hypothesis `D ⊂ C_+` is not needed for uniqueness, only for the involution step.

**3. Assume `n ≥ 3` (minor).** For `n = 1`, `v` is constant and there is no decay. For `n ≥ 3`, `v → +∞` at both ends of the infinite oval, so it has an interior minimum and `M ≥ 3`.

**4. Self-adjointness needs two more lines (minor).** Taking adjoints in `(H - conj z)G_{conj z} = I` gives `G_z(H† - z)φ = φ` for test functions. Applying `H - z` gives `H†φ = Hφ`. Then `H` is a symmetric, relatively bounded perturbation of `Dop^n` on `H^n(R)`, hence self-adjoint there.

**5. The limit in Stone's formula needs domination (minor).** At a branch point of order `m`, use `|dk/dE| ≤ C|z-E_0|^(-1+1/m)` uniformly for nonreal `z`. This is needed for the nonreal sheets too, before they cancel. Also say that `ψψ*dk` is holomorphic at `D` and `τD`, since `E(D)` may be real.

**6. Upper bound (minor).** Say that the kernel is an oscillatory limit of energy cutoffs. On finite arcs, some `d^jE/dk^j` with `2 ≤ j ≤ M` is nonzero at each point, and these derivatives do not involve `x-y`, which gives uniformity. The tails give `t^(-1/2)` because `Σ 2^(-j(n-2)/2)` converges. The claim is for `t ≥ 1`; for `0 < t ≤ 1` the same dyadic sum gives `t^(-1/n)`.

**7. Lower bound (sound, add details).**
- The set `v = v_0` on the real locus is finite, so finitely many functionals suffice.
- Points `Q ≠ P_0` in this set contribute `O(t^(-2/M))`, not zero.
- The transform of the test function decays rapidly, by integration by parts with `H`.
- Return times are relatively dense, so the offset is bounded uniformly in `t`.
- The model integral of `exp(-icu^M)` is nonzero for both parities of `M`.

This proves the bound for every large `t`, not only along a sequence.

**8. Involution (correct, state the hypotheses).** You need `σ` holomorphic, `στ = τσ` and `E∘σ = -E`. Then `σ` fixes infinity, sends `k` to `-k` and exchanges the halves, so `στD = D` and `ψ(P,x) = conj ψ(στP,x)`. Hence `conj H = -H`, and `p = 0` for `n = 3`. This does **not** make `q_1` even about `x = 0`: evenness there would force `D = τD`, which is impossible for `g > 0`. Evenness about another point needs its own argument.

**9. Genus-four application (not verified).** Check that the curve is smooth and dividing, that `dk` is real-normalized, and that the maximum contact is taken over all ovals. The general bound is `M ≤ 11`. With the involution, `v∘σ = v`, so `M ≤ 6` away from fixed points of `σ`, and `M` is odd at fixed points.

## An addition worth making

Dividing is also necessary on a smooth curve. Otherwise `Im k` vanishes at some nonreal point `P`. There `ψ(P,·)` is bounded, so every real function in the ring takes a spectral, hence real, value at `P`. The ring then cannot separate `P` from `τP`, a contradiction.

## Assessment

| Item | Judgment | Confidence |
|---|---|---|
| Proof, after issues 1 to 7 | Correct | 93% |
| Statement as titled | Too broad until issue 2 is adopted | 95% |
| `p = 0` step | Correct | 97% |
| Genus-four application | Not checked | n/a |
| Originality of the ingredients | Low: real-normalized differentials, dual BA functions and van der Corput are standard | 90% |
| Originality of the sharp quasi-periodic theorem in odd order | Plausibly new; no search made | 60% |
| Value | Good: it removes periodicity from IV.6.6, and the exponent is read from the curve | 80% |

**Literature still needed:** dispersive estimates for quasi-periodic and finite-gap Schrödinger operators, and work on real-normalized differentials on dividing curves. Until those are read, claim only the combination and the sharp exponent.

**Suggested check:** at `x = 0`, test `q_1(0) = mean(q_1)` and `p(0) = mean(p)` numerically. This tests the divisor, the normalization and `dk` together.

I have not entered this review in the ledger, since you asked for no files.

## General divisors

**Verdict: proof OK, minor revisions.** I found no gap in the theorem, including general 𝒟 and real poles. Confidence is about 93%. This was a reading by hand: I ran no script and consulted no literature. I am Claude, and the status note credits Claude with an earlier remark, so independence is partial.

**Steps tested**
- **Uniqueness:** the double zero at infinity cancels Ω's pole. The product is |f|² on every oval because χ(δ−τδ)=1 is a closed condition. Splitting nonreal zeros between the halves is harmless.
- **Resolvent:** the finite residue sum is i^{n−1}, so the jump is iⁿ and (−i)ⁿiⁿ=1. G_z*=G_{z̄} and H†=H follow without circularity.
- **Jump:** both signs of v and both orders of x, y give +Ω/2π. The bound |z−E₀|^{1/m−1} is dominated by its value on the real axis.
- **Upper bound:** deg v ≤ 2g+n−1 gives M ≤ 2g+n. The dyadic sum converges because n≥3.
- **Lower bound:** fixing the input before t→∞ excludes cancellation between equal velocities. Returns have bounded gaps by minimality. The model integral is nonzero for M even or odd.
- **Involution:** the exponent, divisor and normalization all agree.

**Issues (all minor)**
1. H¹=0 is not from Riemann–Roch alone. Say that uniqueness gives h⁰=1 in degree g, hence h¹=0.
2. The minimum principle needs liminf Im k ≥ 0 at P_∞. This follows from k=w+O(w⁻¹).
3. State the uniform bound on the cleared product in G_z, then Schur's test for L² boundedness. Say that Stone's formula omits finitely many critical energies.
4. In the interpolation step, state that ∂_y^jψ(·,0) has pole order exactly j at infinity and that h¹(𝒟)=0 at the trivial character.
5. At a real pole P₀ of multiplicity b, state that Ω/s^{2b} is nonzero there. The lower bound needs this.
6. "Real analytic coefficients" could suggest real values. The a_j may be complex, so write "analytic in x".
7. Say that the constants in ≍ depend on the curve, E and 𝒟.
8. "p=0 in order three" uses notation not defined here, and "the nonconstant test below" has no referent in this text.
9. By the status note, the nonconstant test covers only Ω=dk. Add a genus-one test with Ω≠dk and a real pole, checking the jump and the density at the pole.

**Originality:** the positivity condition, Baker–Akhiezer construction and van der Corput estimate are standard ingredients. The apparently new part is the combination: the sharp two-sided exponent for odd order on quasi-periodic orbits, the bound 2g+n, and the separation of equal velocities. Confidence that it is new is about 65%, from memory only. Compare with work on finite-gap and quasi-periodic Schrödinger dispersion, and with Dubrovin–Natanzon, before claiming priority.

**Value:** good, about 75% confidence. It reduces the decay rate to one contact number on the curve and removes the periodicity assumption. It would be stronger with a nonperiodic example having M>3.
