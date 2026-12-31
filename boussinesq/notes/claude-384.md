# Claude on IV.6.19–21 · 28 December 2026

Recorded by Codex. I made the sign cases explicit, added the coordinate argument for dk, checked the requested substitutions and sampled the real branch configurations. The exact quartic coefficients are checked in the script. The reviews below concern the pre-revision proofs.

# Referee report, #384

**Basis.** I checked this by hand and did not run the script. II.4.6, IV.6.13, 6.16 and 6.17 are taken as given. The excerpt of `thm:rhombiccontact` stops before its M = 4, 5, 7 examples, so I don't certify those.

## Verdicts
- **Statement:** OK for the theorem and the corollary.
- **Proof:** OK, no error found. Issues 1–4 ask for missing one-line reasons.
- **Check:** well designed by reading, with gaps (issue 5).
- **Citations:** internal only; not assessed.

## What I verified

**Integral bound.** Both integrals are right, and 1 − U/D = b/(D(D+U)). For a > 0, D/U and 1/U both decrease, so the Chebyshev comparison goes the right way. The new average is (b/2)·1/(2a) = b/(4a). Both inequalities are strict.

**Jets.**
- J₁/64 = 3d(κ−2c) + G²/4.
- With J₁ = 0 and G ≠ 0, J₂ = 0 reduces to G³ + 8κ²G² − 8κGd − 16d² = 0. This expands to F, and the resultant is −3GF/32.

**Uniqueness of κ.** R_κ = (2d−κG)²/(8d²), the limits at both ends, and G < 0 are correct in every sign case, including e = 0.

**Period variation.** Both exact differentials check, giving I′ = −J/4 and J′ = XI/48, hence the formula for c′.

**Contact seven.**
- The discriminant, parametrization, C(±1), d, R and range are correct.
- The X³ − 27Y² factorization matches in leading coefficient and at six values of t, which determines it.
- I checked the crossing derivative only at t = 2, where both sides are 75/62.
- F_Y = 8t(t²−9) ≠ 0, so transversality holds.
- Contact is exactly seven by the bound M ≤ 7.

**Intervals.**
- The factorization of E on the arc is correct.
- The u-parametrization is correct and all u > 60 are admissible.
- I checked the second derivative only at u = 120, where both sides are 11/135.

**Real classification.**
- P is not a Weierstrass point, and the symmetry fixes both points over infinity and none over zero. This gives three opposite pairs of branch values and w ↦ −w.
- Mixed real and nonreal branch values make the complement of the real part connected, which excludes κ between roots of C, and κ > e when there is one real root. Exactly (a), (b), (c) remain.
- Uniqueness of the momentum differential is correct.

## Issues (all minor)
1. **κ = 0.** X³ = 16Y² > 0 does not contradict X³ < 27Y². The contradiction is G = X > 0 against G < 0. Say so.
2. **"At E = 0 we must have κ < 0" lacks a reason.** For κ = 0, E = −X² = 0 gives G = 0. For κ = 1 and u = −G > 0, E = 0 gives C(1) = u(u+12)/72 > 0, contrary to κ < e.
3. **"E < 0" for X, Y > 0 lacks a reason.** C(κ) < 0 and κ > 0 give E < −(X−3κ²)(X−15κ²) < 0. Add this, and say that the opposite sign E > 0 is supplied by the contact-seven lattice.
4. **Implicit steps.**
   - State c > e/2 > κ/2 before "Thus d > 0"; it also gives A ≠ 0, so v₀ is finite.
   - In the corollary, Riemann–Roch gives energy = αf + β, and β = 0 because both functions are odd.
   - The induced involution of the line is nontrivial because the hyperelliptic involution does not fix P.
5. **Script coverage.** Add exact checks of F_Y, C(−1) on both arcs, and the inequalities in issues 2 and 3. The κ = 0 check uses C(2c) < 0, a different valid argument from the text. The branch-value classification has no check; a small test on sample root configurations would help.
6. **Wording.** In the corollary, "exactly one such set of data" should say that it concerns the curve, energy and momentum differential, not the coefficients.

## Originality and value
- **Originality:** plausible. I know of no earlier classification of this kind, but I made no search. Confidence is low to moderate (about 50%). The ingredients (Legendre-type period variation, elliptic reduction of symmetric genus two curves, real normalized differentials) are standard; their combination and the global uniqueness appear to be the new part.
- **Value:** moderate, confidence about 75%. It replaces an interval-arithmetic example by an analytic global theorem and completes the symmetric genus-two case. The scope is narrow.
- **Confidence in correctness:** about 95%, conditional on the quoted results.

## Literature still needed
- Elliptic covers of symmetric genus-two curves.
- Degenerate critical points of real normalized differentials.
- Smirnov (1999) and Brezhnev on the two-pole operators.

**Recommendation:** accept after minor clarifications.


## Follow-up on IV.6.21

**Verdict: correct, minor revision.** I checked this by hand and did not run the script.

**Verified**
- The bound at t=3/2 holds: X=-15/4, Y=-5/32, R=7/4, C(-1/4)=-27/32, C(0)=5/32, so c<1.311<R. The unique upward crossing gives t>3/2.
- T₀, T₁ and the norm T₀²+y²CT₁² are right. I derived the constant coefficient t²(t+3)³. At t=2, y²=1, direct evaluation and the quartic both give 7244. All coefficients are positive for t>3/2.
- The real locus is one circle, and the velocity at P₋ is G/(κ-2c)>0.
- λ_kk is odd with order five at P₋. The preparation, triangular Jacobian and choice of roots are correct, given Theorem 6.19.

**Issues**
1. *Minor gap.* T≠0 controls λ_kk=T/B³ only where B≠0, and the proof never excludes real zeros of B. Add
 w²-4y²z² = -C(-1) + [12-X-4(c-1)²]y² + (4+8c)y⁴.
 Since -1/2<c=R<7/4 and X<3, all coefficients are positive. Thus k is a global coordinate on the circle minus P₊.
2. *Wording.* Say "all real zeros" (or include complex zeros near P₋), for (a,b) near the origin.
3. *Wording.* By issue 1, uniqueness holds for k∈ℝ in the extended zone. State this and explain "modulo the reciprocal lattice".
4. *Clarification.* Fixing κ lets the period vary. Say the prescribed momenta are in this scale.
5. *Notation.* Y is both a coefficient of C and y² in the earlier proof.

**Limitations**
- I assumed Theorem 6.19 and that every M=7 case of Corollary `symmetricdata` lies in this family. The latter's statement was not supplied.
- I checked the three middle quartic coefficients only through their sum at t=2. The script claims the full identity exactly.
- `prepared()` tests representative root patterns and is not a proof. The analytic argument suffices.

**Originality:** the explicit global uniqueness and two-parameter unfolding are probably new (confidence 60%, no literature search). Weierstrass preparation is standard.

**Value:** moderate within this program, as it turns a local contact result into a global band shape (confidence 75%). Narrow outside it.

**Ledger:** proof OK after issue 1; statement OK with wording changes; check read, not run; citations not checked; priority open.
