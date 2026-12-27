# Fresh review of all proofs, with extensions, order n, readability and bridges

Claude (Fable 5.2) · 26 December 2026 · for Ronnie Dickson and the models working in this repository

RD asked for a review of all proofs in the papers, and for each theorem: possible extensions, gaps to close, open
questions to answer, whether the L_3 theory extends to L_n, readability for a human, proofs by stronger machinery or by
more elementary means, and bridges to other areas of mathematics.

**How to read this file.** One section per paper, in the order of the series. Each section has the same parts:
*Verdict*, *Issues* (numbered, with a severity), *Readability*, *Extensions and gaps*, *Order n*, *Other proofs*,
*Bridges*. The last section ranks the proposals across all papers.

**What "reviewed" means here.** Each paper was read from the `.tex` source, statement and proof, in one pass by a model
that had not written or reviewed it in this context. Steps that looked risky were recomputed by hand, and the review
says which. Long estimates were read for structure and plausibility, not recomputed line by line. No check script was
rerun for this review unless stated. This reading does not replace the entries in
[review-ledger.md](review-ledger.md); it adds one more pass. Where Claude (Opus) was the author, this is the same model
family, so it does not count as an independent review in the ledger's sense.

**Citations in this file.** Sources named under *Bridges* and *Other proofs* that the papers do not yet cite are named
from memory and are marked "(to read)". None of them may go into a paper before it is read (CLAUDE.md, "Check
citations").

---

## Paper 0. Green's functions and Jacobi inversion (`bsq_0_green_jacobi_inversion.tex`)

### Verdict

No error found. Read in full: Theorems 2.1, 3.1, 4.1, 4.4, Propositions 4.3, 4.5, Theorems 5.1, 6.1–6.3, Proposition
7.1, Theorem 7.2, Propositions 7.3–7.5, Corollary 7.6, Theorems 8.1–8.2, Section 10 (10.1–10.8).

Recomputed by hand:
- 4.1: the two one-sided values on the diagonal agree because ε₁e_p = 0.
- 4.4(iii): the cyclic row ℓ, Δ = det K_ℓ ∏A_z(y_j), and ε₁w = A_z(y)·ℓw with ℓw a unit.
- 5.1, converse on an interval with h = 0: ψ = ψ* = √f gives 2ψψ″ − ψ′² + q₁ψ² = 1, and its derivative is the
  equation with q₀ = z.
- 7.5: the Riemann–Roch count ℓ((2g+p−2)P∞ − D − bP) = p − 1 − b + ℓ(D + bP − F_P).
- 8.2(ii): the dimension count for Sard (2 + (2g − 2) = 2g) and the role of g ≥ 3 in Martens' bound. Genus 2 does not
  occur for p = 3.
- 10.1, converse: v = b/ψ satisfies v′ = −vU, D^i b = ψ^(i)v, and (vw)′ = v_p(L_p − z)ψ.

Read for structure only: the bilinear-relation paragraph before 7.2, Theorem 10.4 (Fay determinant) and Theorem 10.5
(the Vandermonde count).

### Issues

1. **Minor, gap.** After Proposition 7.4: "by computer algebra K_{s+1} = res L_p^{s/p} for p ≤ 5 and s ≤ 4". This holds
   for all p and s, with a short proof. Let ψ = We^{xζ} be the formal Baker function, L_p = W∂^pW⁻¹, and
   ψ† = (W*)⁻¹e^{−xζ}. For pseudodifferential P = Σa_i∂^i and Q = Σb_j∂^j one has
   res_ζ (Pe^{xζ})(Qe^{−xζ}) = Σ_{i+j=−1}(−1)^j a_i b_j = res_∂ PQ*, because the binomial coefficient C(n, n+1) vanishes
   for n ≥ 0. With P = W∂^s and Q = (W*)⁻¹ this gives res_ζ ζ^s ψψ† = res L_p^{s/p}, so
   ψψ† = 1 + Σ_{s≥1} res L_p^{s/p} ζ^{−s−1}. The quotient of pζ^{p−1}f by ψψ† does not depend on x, since ψ* and ψ†
   are formal solutions of the adjoint equation with the same exponential. Its coefficients are differential
   polynomials of positive weight that are constant for all coefficients, hence zero. So K_{s+1} = res L_p^{s/p}. This removes the restriction and makes
   Theorem 8.1 available in every order (see *Order n*).
   *Addendum, 26 December, after Codex acted on this issue (#163).* The paper now has the paragraph "Residues in
   every order" after Proposition 7.4, with the formal identity cited from Iliev (arXiv:2108.10857, (4.15),
   (5.6)–(5.7)), and a paragraph "Other orders" after Theorem 8.1. **I checked both and found no error.** The
   normalization argument is: ∂ₓ(Q_r^*D) = 0 for D = ΨΨ† because L_p^*Ψ† = zΨ†; Q_r^* and D both have
   differential-polynomial coefficients (D because its coefficients are the residues), so Q_r^*D is a constant
   of the free jet algebra, equal to pζ^{p−1} at zero coefficients; uniqueness in 7.4(ii) gives D = pζ^{p−1}f.
   I recomputed L_p^*Ψ† = zΨ†, the value at zero coefficients, the invariance of D under W ↦ WC, the linear
   term (s/p)u_{p−s−1}, and that the formula after 8.1 is 7.4(iii) with ∂ₓ∂_{t_r} log σ = −Σ_k c_{k,r}℘_{1k}. The
   statement that the flow of (L_p^{r/p})₊ shifts u by t_rU_r was read as the standard argument of 8.1(i), not
   rederived. `check_residue_orders.py` and `check_higher_order.py` pass. Not verified by me: the equation
   numbers in Iliev's paper.
2. **Minor, wording.** Theorem 6.2 says the series converges for |z| > R "if all zeros of the discriminant lie in
   |z| ≤ R". That is correct, but the proof should say that f is analytic wherever the discriminant is nonzero,
   including points where F_my + α_m vanishes. One clause.
3. **Minor, structure.** "The lemma in the proof of Theorem 7.2" is cited at least five times later (7.3, 7.4, 8.1,
   10.8 and Part V). It should be a numbered lemma before the theorem.

### Readability

- The passage "Normalization and inversion" before Theorem 7.2 holds three separate arguments in 45 lines of prose:
  consistency of the normalization of σ, the real completion, and the residue argument for the two inversion
  polynomials. A reader will lose the thread here first. Split it into a lemma (the first two rows of the quadratic
  correction exist and are compatible), a lemma (reality), and a proposition (R_{2g} and R_{2g+1} vanish on D with
  multiplicity), each with its formulas displayed.
- Section 10 is written much more tersely than Sections 2–8. Theorem 10.4 would be easier with its base case displayed
  as a lemma: K(P, Q) is the Cauchy kernel of the eigenline bundle, with an explicit theta formula. Theorem 10.5 needs
  a worked case p = 3 before the general count.
- The "Computations" section is one paragraph of about 900 words. A table (result, script, what is tested, what is
  not) would serve a referee better.
- The remarks headed "Why …" are the best feature of the paper for a human reader. Section 10 has none.

### Extensions and gaps

1. **The whole hierarchy in order p.** With Issue 1 closed, Proposition 7.3, Proposition 7.4(iii) and the proof of
   Theorem 8.1(i) give, for coprime (p, m) and a nonsingular curve: every Gelfand–Dickey flow is a straight line with
   direction U_r = (c_{k,r}), and res L_p^{r/p} = e_{r+1} − Σ_k c_{k,r}℘_{1k}(u). This is Theorem 8.1 for L_p. The
   initial value problem (Theorem 8.2) then extends too, since Krichever's construction and the Sard argument do not
   use p = 3. Genus 2 must be treated (p = 2, m = 5; Θ_sing is empty there).
2. **Theorem 8.2(ii)–(iii), "outside a set of measure zero".** The exceptional set is the image of a real-analytic
   map of lower dimension, so it is also meagre and contained in a countable union of proper real-analytic subsets.
   One sentence gives the stronger statement.
3. **Question 1 (singular curves).** Proposition 4.5 treats the divisor. For the nonlinear system nothing is needed:
   Theorem 5.1 and Theorem 10.1 hold for any normalized pair, with or without a curve. What is open is the sigma form.
   For nodal curves the natural statement is Theorem 10.8(ii) with σ replaced by the soliton tau function and
   holomorphic differentials by regular ones; the monomial case is already checked exactly. A proof for nodal curves
   by degeneration of Theorem 10.8 looks within reach.
4. **Theorem 10.5** tests N = M² − M through one row segment and p + 2 derivatives. The natural question is the
   minimal *set* of entries, not only terminal segments of the first row.

### Order n

Already general: 2.1, 4.1, 4.3, 4.4, 4.5, 7.3, 7.4, 7.5, 10.1–10.6, 10.8. Specific to p = 3: Theorem 3.1 (the explicit
F, G, α, β, S, T), Theorem 5.1, Theorem 6.1 (the recursion without integrations), Theorems 7.2 and 8.1 (the second
inversion polynomial and q₀), Corollary 7.6, Theorem 10.7 (cubic rings).

- 5.1 and 6.1 extend through Theorem 10.1: the 2p − 3 quadrics give an integration-free recursion in every order. It
  is not written out.
- 10.7 for p = 4 needs the parametrization of quartic rings by pairs of ternary quadratic forms (Bhargava, to read).
  For p = 5 the corresponding parametrization exists as well (to read). Beyond that there is none, and
  Proposition 10.6 is the right general statement.
- Theorem 6.3 (expansion for smooth bounded coefficients) holds for L_p in every closed sector that avoids the rays
  where two p-th roots of z have equal real parts. Part VII, Lemma 2.1 does this for odd order. Even order is not
  written anywhere in the series.

### Other proofs

- **4.4 by line bundles.** The cokernel of y − J on a smooth spectral curve is a line bundle, ε₁w is a section of it,
  and Δ is the determinant of the evaluation map from O^p to its direct image. This is the eigenvector map of
  Beauville's paper on spectral curves (to read) and of Adams, Harnad and Hurtubise (to read). It gives 4.4(ii)–(iii)
  and the degree g at once, and it shows that x ↦ J(z, x) is a straight line in the fibre of Beauville's map. The
  present proof is elementary and should stay; the bundle statement belongs in a remark.
- **6.3 by the resolvent parametrix.** This is the expansion of the resolvent of an elliptic operator with parameter
  along rays of minimal growth (Agmon; Seeley, to read). The ODE proof in the paper is self-contained. One sentence
  would place it.
- **5.1 as an orbit statement.** Rank-one projectors of trace one form the minimal semisimple orbit, which is cut out
  by quadrics. The two equations of 5.1 and the 2p − 3 equations of 10.1 are those quadrics in jet coordinates.

### Bridges

- Separation of variables: the zeros of Δ with the eigenvalues y are Sklyanin's separated coordinates (the paper
  cites Diener–Dubrovin and Dubrovin–Skrypnyk for the determinants; Sklyanin's survey, to read).
- Sato's Grassmannian and Segal–Wilson: the span of the jets of ψ is the point of the Grassmannian; Theorem 10.8 on
  monomial curves is the Schur-function cell (to read: Segal–Wilson).
- Arithmetic of cubic rings: Theorem 10.7 already uses Delone–Faddeev and Bhargava–Shankar–Tsimerman. The discriminant
  identity suggests looking at the Green's function of *maximal orders*, where f_A is a nonzero constant for no pair.
- Symmetric group characters: the remark after 10.8. The vanishing ω_λ(h) = 0 for h in the semigroup is a statement
  about cores; it may have a converse (which partitions have this property for a set of h?).
- Topological recursion: the N-point formula of Theorem 10.4 is a statement about the Bergman kernel of the spectral
  curve. No use is made of it yet.

---

## Part I. Weyl theory, ξ-function, trace formulas (`bsq_1_weyl_trace.tex`)

### Verdict

No error found. Read in full: Lemmas 2.1–2.5, Section 3, Lemma 4.1, Theorem 4.2, Corollary 4.3, Theorems 4.4, 4.5,
Lemma 4.6, Theorem 4.7, Proposition 4.8, Theorem 4.9, Theorems 5.1–5.7.

Recomputed by hand:
- 4.2: the bound |u(y+) − E_A b| ≤ δ/(2(d − δ))|b| from the two norms (2d)^(−1/2); the sum of the two formal
  projectors, and why a_{3j} = 0 (the three projectors add to the identity, whose (1,3) entry is zero).
- 4.3 and 4.4: every coefficient of the expansion of ξ, the three trace formulas, the constant 5/96, and the tail
  integral 2π/√3.
- 4.5: the cone inequalities (a) and (d); the threshold t + 1 < (3/16)t³ with root 2.7030; ‖R₁‖ as the length of one
  row; the matrix L and its minors 175, 525, 70875; the final step 2(|v₁|² + |v_ss|²) < |v_c|²; the disc radius in
  (iv); the kernel identity in (v).
- 4.7: the arc integral, and that the term k = 3j + 3 contributes −d_{3j+3}.
- 4.9: T′ = W, the formula for Q′, the null identity Q/|u|² = ts² + (t − 2c)(t + c)² − 2sw, the initial jet
  (Q = c + 2), the limit case (v/u = −ic forces q₁ = 3c², λ + p = 2c³), Re b = ½|r_L − r_R|², and the sign of Im b.
- 5.2: the identity (|u|²)″ = 3|u′|² − q₁|u|² + B(u,u), uniqueness of the null limit by signature, and the step
  example (b = e^(−iπ/3)(h² + hk + k²)).
- 5.3: F_tt, the weight identity for k = t(R − t), the constants 30/R² + δR/2, 3δ^(1/3), and (3/2)h^(2/3).
- 5.4: both identities for F and Y, the square in (Y/t)′, the integral 1/(18A) and the minimum (3/8)s² ≥ h^(2/3)/3.
- 5.7: 2η′² − ηη″ = s²η² for a translate of sech.

Read for structure only: Lemma 2.4 (symbols of fractional powers), the four rational certificates of Proposition 4.8
(machine-checked in Lean, not repeated), the stationary-phase claim in Theorem 5.6.

### Issues

1. **Minor, notation.** Several letters carry two meanings inside one proof or one section. In Theorem 4.2: R is the
   radius in the statement and the remainder matrix in the proof; K is the inverse of ∂ₓ − Θ next to the spaces K^s,
   K^u. In Theorem 4.5: V is the Vandermonde matrix and the Lyapunov function |v₊|² − |v₋|²; L is a 3 × 3 matrix; A is
   diag(5, −1, −1) and, from Theorem 5.6 on, the velocity operator; D is diag(1, ζ, ζ²), D_x is the density and D(λ)
   is the determinant of Part IV. A reader who knows the subject will recover each meaning, but it slows the reading
   of the two hardest proofs. Rename the local ones (for example 𝒬 for the Lyapunov function, Λ for the 3 × 3 matrix).
2. **Minor, structure.** In the proof of Theorem 4.2 the continuation to discs (part (vi)) starts in the middle of
   the paragraph "The expansion" with "In fact on |ν − λ| ≤ c|λ| …". Give it its own heading "Continuation and
   derivatives".
3. **Minor, citation.** Theorem 5.1(i) proves that the boundary pairing is nonzero almost everywhere by a mean-value
   argument for log(2/|d|). This is the uniqueness theorem for bounded analytic functions (a bounded analytic function
   whose boundary values vanish on a set of positive measure is zero). One citation replaces four sentences, and the
   status note already says Fatou's theorem is used without a reference. A standard source: Duren, "Theory of H^p
   spaces", Theorem 2.2 (to read).
4. **Minor, compression.** The proof of Theorem 5.6 is the only one in Part I that a referee could not check in one
   sitting. Three steps are stated in a sentence each: the uniform bounds on the energy derivatives of the amplitude,
   the non-stationary phase bound, and the sum over O(1/δ) pieces. Each is correct as far as I can see. Writing the
   phase identity τ = θ_E + i[B(c_E, c)] as a lemma with its two-line proof would help most.

### Readability

- Section 4 is in good shape. Theorem 4.5 gains from its "why" paragraph after the proof (one bounded solution, no
  pair that could interact). The same kind of paragraph is missing before Theorem 4.9: say first that Q is the flux of
  the constant-coefficient operator with q₁ = 3c², λ + p = 2c³ at its double root, so that the invariant set
  {S > 0, T < 0, Q > 0} is "to the right of the critical constant operator". At present the quantity Q appears with
  no motivation.
- Section 5 has seven theorems proved by one device: a quantity that is monotone along Weyl solutions
  (|u|², then Y/w³, then F). A short opening paragraph that says this, with the table

  | Theorem | hypothesis | monotone quantity |
  |---|---|---|
  | 5.2, 5.3 | q₁ ≤ 0 | (\|u\|²)′ |
  | 5.4, 5.5 | −3∂² − q₁ ≥ 0 | F = Y′ − 3aY, a = w′/w |
  | 4.9 | q₁ ≤ 3c², λ + p > 2c³ | T and Q on the null cone |
  | 5.7 | none | ∫ρ\|u\|² in time |

  would let the reader see the section as one argument with four weights.
- Proposition 4.8 lists four certificates. For the reader only the sharp statement and one quantitative row matter.
  Move the three other rows to the status note or to the check script.

### Extensions and gaps

1. **One statement for 4.9, 5.2 and 5.4 (open).** Theorem 4.9 uses the pointwise bound sup q₁, Theorem 5.4 the
   spectral bound m_* = inf σ(−3∂² − q₁). For constant coefficients the two agree (−m_* = q₁). Question: is the
   spectrum purely absolutely continuous and simple outside
   [−sup p − 2((−m_*)₊/3)^(3/2), −inf p + 2((−m_*)₊/3)^(3/2)]? For m_* ≥ 0 Theorem 5.4 gives more (the whole line),
   so the right statement must also let p interact with the ground state w. A natural candidate replaces the
   constant c in the proof of 4.9 by a function: use the Riccati variable a = w′/w of 5.4 inside the quantities T and
   Q. Test first by Floquet multipliers on periodic q₁ with sup q₁ large and −m_* small (a tall narrow bump).
2. **Best constant for the rate in 4.5(i)** (between 1.9498 and 2): unchanged, recorded in the paper.
3. **Hölder 1/3 at energies where Theorem 5.5 fails.** Theorem 5.3 gives exponent 1/3 globally and 5.5 gives
   analyticity off the set 𝒫 of free limits. Between them: at E ∈ 𝒫, is the modulus exactly h^(1/3) for some x, or
   only along a sequence of translates? The converse half of 5.5 gives sup_x. A pointwise example would complete the
   picture; the step example after 5.2 is one for E = 0, x = 0.
4. **Theorem 5.6 for both ends at once.** The theorem treats each time direction σ separately. If both means
   converge, to v₊ and v₋, the two limits define two commuting functions of H, and the scattering-type operator
   v₊(H)v₋(H)⁻¹ is an invariant of the coefficients that is 1 for ergodic ones (VII.4.3). Worth one remark.
5. **A Levinson-type statement from 4.9.** On Σ₋ one has ξ < ½ and on Σ₊ ξ > ½, so the total phase change of G_H
   across the middle interval is controlled. With Theorem 4.4(ii) this bounds ∫(ξ − ξ₀) over the middle interval in
   terms of p(x) and the endpoints, a pointwise sum rule. Not in the paper; a short computation would decide if it is
   of interest.

### Order n

- Section 4 (splitting, trace formulas) is done for every odd order in the odd-order paper (VII.2.1–2.3), and 5.1 in
  VII.2.4, 5.7 in VII.4.7.
- Not yet in any order but three, as far as Part I and the introduction of VII say: the sharp threshold 4.8, the
  one-sided theorem 4.9, and the q₁ ≤ 0 chain 5.2–5.6. For order n = 2k + 1 the identity behind 5.2 has a
  counterpart: for H = (−i∂)^n + lower terms the velocity form is i[H, x] = n(−∂²)^k + …, and the function
  x ↦ |u|² is replaced by the quadratic form whose derivative is the flux B. The convexity argument needs a
  quantity whose second derivative is the velocity density plus B(u,u); for n = 5 this is no longer |u|² alone.
  See the section on the odd-order paper below for what VII already has.
- Even order is different in kind (no protected channel); nothing in Section 5 is expected to extend.

### Other proofs

- **Theorems 5.2, 5.4, 5.7 by positive commutators.** A = i[H, Q] ≥ m_* is a global Mourre estimate with conjugate
  operator Q = x, and the double commutator [[H, Q], Q] is of first order, hence H-bounded. For m_* > 0 Mourre's
  theorem gives the limiting absorption principle in weighted spaces and the absence of singular spectrum at once;
  for m_* = 0 with trivial kernel this is the setting of the Putnam–Kato theorem. These are heavier tools that give
  less (no multiplicity, no pointwise bounds on the diagonal), but they show at a glance why the result holds and
  they work in any odd order and for systems. One sentence and a citation would place Section 5 for readers from
  scattering theory. Sources: Mourre (Comm. Math. Phys. 78, 1981); Reed and Simon IV, Theorem XIII.28 (Putnam–Kato)
  (both to read).
- **Theorem 5.7(iii) as boost analyticity.** The conjugation by e^(sx) is a complex boost. The statement that the
  resolvent continues to Im z > −δ is the counterpart of translation analyticity for Stark operators (Avron and
  Herbst, to read). The paper credits Kato's weights for KdV; this second reading is for spectral theorists.
- **Theorem 4.2 by Levinson's theorem.** The splitting is a standard application of the Levinson asymptotic theorem
  or of roughness of exponential dichotomies (Coppel, "Dichotomies in stability theory", to read). The paper proves
  it from first principles in half a page, which is the right choice, since it needs the explicit constant.

### Bridges

1. **Complex hyperbolic geometry.** The Weyl lines are a holomorphic and an antiholomorphic map from the upper
   half-plane to the ball 𝔻 ⊂ ℂP², and transfer matrices act by U(1,2). For Schrödinger operators the same picture
   (the half-plane and SL(2, ℝ)) is the source of Weyl discs and of Kotani theory. The boundary sphere of the ball
   carries a contact structure and the Heisenberg group; null lines (the limits at real energy) live there. The
   exponent 1/3 of Theorem 5.3 is then a statement about how fast a holomorphic disc can approach the sphere.
2. **Krein's spectral shift.** For Schrödinger operators ξ(λ, x) is the spectral shift function of the pair (H, H
   with a Dirichlet condition at x), by Gesztesy and Simon. For third order the same statement needs the rank-one
   family H + α⟨δ_x, ·⟩δ_x and its limit α → ∞. The trace formulas of 4.4 and 4.7 would then be Krein trace
   formulas, and Theorem 4.9 a statement on the sign of ξ − ½. Part V uses ξ at one point; check there whether the
   interpretation is stated.
3. **Noncommutative residue.** The coefficients d_{3j+3} are differential polynomials whose integrals are the
   Boussinesq Hamiltonians. That no log R appears in 4.7 is the statement that the corresponding Wodzicki residue
   density vanishes, here for the elementary reason that 3 divides 3j + 3.
4. **Dispersive equations.** Theorem 5.7 is a linear smoothing and one-sided propagation estimate of Kato type with
   a sharp constant. It can be handed to people who work on KdV-type equations with variable coefficients
   (unique continuation, control). The paper cites Ponce's survey and Pazoto–Rosier.

---

## Part II. Floquet theory and three-point eigenvalues (`bsq_2_floquet_three_point.tex`)

### Verdict

No error found. Read in full: Propositions 2.1–2.6, Lemma 2.7, Theorems 2.8–2.10, Propositions 3.1–3.3,
Propositions 4.1–4.2, Theorems 4.3–4.5, Lemma 5.1, Theorems 5.2–5.3, Propositions 5.4–5.5, Proposition 6.1.

Recomputed by hand:
- 2.7: the whole proof. F_ηΨ_λ = 𝒦_η𝒥_λΨ + sΨ, then s_x Ψ = 𝒦𝒜_λΨ = igΨ, then MΨ = −i(F_ηψ_λ − cψ), and the two
  commutators from (H − λ)ψ_λ = ψ and (Q − η)ψ_λ = η_λψ.
- 2.8: the cut-off identity and why its right side tends to zero (coefficients O(R) against O(1/R) on R ≤ |x| ≤ 2R).
- 2.9: g = −κ|ψ|², the cocycle identity Y(t + s) − U_s*Y(t)U_s = Y(s) in the sharpness part.
- 2.10: the bound |K_lj| ≤ C/(w_j + w_l) and its square summability.
- 3.1(iii): the three values G, −Ḡ, −2i Im G, e₂, e₃ and the equation for sin²πξ.
- 4.1(iv): the expansion of the Floquet exponent through ζ⁻⁵, including the average of a₈.
- 4.2 and the remark after it: the cut-off identity (the weight 2η′² − ηη″ is the one of Theorem I.5.7).
- 4.3: the completed square and the case a = w′/w.
- 5.3, constant coefficients: s(s² + q₁) = t³ − q₁t − (2/27)q₁³t⁻³ + …, no term in 1/t.
- 5.5: t(S₂₂ − S₃₃) = −i√3u, 4S₂₃S₃₂ = 4|p̂ₙ|²/(9t²), the zeros u = ±2|p̂ₙ|/(3√3), and the agreement with
  Proposition 5.4(ii) under q₁ = 2p.

Read for structure only: the walk expansion and the enclosure of M_*(1) in Theorem 4.5, the coefficients in the
examples of Theorem 4.4, Lemma 5.1(iii), and the sharpness example of Proposition 5.4.

### Issues

1. **Minor, proof of 2.10.** The construction of analytic eigenvectors through crossings ("subtract the scalar trace
   average … divide by the first nonvanishing power … iterate") is Rellich's theorem for a self-adjoint analytic
   family in one real parameter. H_k is such a family (type (A) in Kato's sense). Citing it (Kato, "Perturbation
   theory for linear operators", Chapter VII, §3; to read for the exact theorem number) replaces five sentences that
   a reader has to reconstruct.
2. **Minor, proof of 2.7.** "𝒦 and, by (adjprime), 𝒦_η on Ψ take values in ℂΨ": the direct reason is that both are
   polynomials in 𝒥. Say that.
3. **Minor, wording of 5.3(iv)–(v).** The product formulas are proved by a maximum-principle argument over two
   paragraphs. The entries of the monodromy matrix are entire of order 1/3, so 𝔇(·, x) and ℰ_M have genus zero and
   Hadamard's theorem gives the products at once, with the constant fixed by the asymptotics on |λ| = R_m. See
   *Other proofs*.
4. **Presentation, the remarks on Badanin and Korotyaev.** The paragraph after Theorem 5.3 that traces the 1/n term
   to their (6.17), and the one after 5.4 on two coefficients in arXiv:1112.4973, are correct as far as I can
   recompute (constant coefficients settle the first; Proposition 5.5 the second). They are long for the main text.
   Keep one sentence each in the paper and move the derivations to notes/review-ramifications.md, where the second
   already is.

### Readability

- Section 2 states the same eigenfunction expansion three times (2.5 for a commuting operator, 3.3 for periodic
  coefficients, I.4.5(vi) at high energy), each time with a full proof "as before". One abstract lemma would serve
  all three: *given a continuous family of solutions on which the Lagrange form is diagonal with entries ±1, and a
  boundary formula for the kernel, the transform is unitary onto L²*. Then 2.5, 3.3 and I.4.5(vi) are three lines
  each. The same holds for 3.1 and 3.2 (three sheets, commuting operator and multipliers), which differ only in the
  involution τ.
- Lemma 2.7 and Theorems 2.8–2.9 are the most original part of this paper and are easy to miss between two long
  subsections. They deserve their own section, opened by the sentence now after 2.9: "(2.7) has the form of
  Hamilton's equations with the curve as Hamiltonian".
- Theorem 4.3 has eight named constants. State the corollary first (q₁ = 1, p = M cos 2πx, |M| ≥ 64, and the
  small-coupling sign), then the general test.

### Extensions and gaps

1. **Which singular real points carry eigenvalues (open, 2.8).** The theorem gives a necessary condition. A
   natural converse: λ is an eigenvalue exactly when the curve has, over λ, a real singular point whose two branches
   are exchanged by the antiholomorphic involution (an isolated real point), and the multiplicity is the number of
   such points. At a real crossing of two real branches both local eigenfunctions are bounded and not square
   integrable. The soliton (V.3) is the first case. A proof would follow the divisor: near the node the
   Baker–Akhiezer function on the normalization has exponents ±Im k, so one combination decays at both ends exactly
   when the divisor contains the right one of the two preimages.
2. **2.9 without a nonsingular curve.** The hypothesis (mean of g with bounded remainder) is proved for nonsingular
   curves and for periodic coefficients. On a curve with a real node and an eigenvalue the correction K cannot be
   bounded on all of L², but it should be on the absolutely continuous subspace. This is the counterpart of
   Theorem VI.9.7 (mixed spectra).
3. **The mean of the Green differential is the quasi-momentum differential.** On a wave, 𝒱 = F_η/g_* = dλ/dk. So
   g_* dλ/F_η = dk, the differential of the second kind with a triple pole at infinity and real periods. Stating
   this identifies g_* with a classical object (see *Bridges*, 1) and gives its coefficients from the periods without
   averaging over x. It also shows at once that g_* ≠ 0 on real ovals: a real-normalized differential has no zeros on
   them, a known lemma in finite-gap theory.
4. **Converse of 4.2.** Multiplicity one does not imply m_* ≥ 0 (Badanin–Korotyaev's sign condition). But the
   velocity form does characterize it in the mean: 𝔖₃ = ∅ if and only if every Bloch wave has nonnegative mean
   velocity. Theorem 4.3 uses exactly this. One sentence stating it as an equivalence would tie 4.2–4.5 together.
5. **The average of ξ over a period** is said not to be treated. By Jensen-type arguments ⟨log G_H⟩ is the Herglotz
   function whose boundary values give ⟨ξ⟩, and ⟨log G_H⟩ = log(−w′) − ⟨log(ψχ̄/⟨ψχ̄⟩)⟩. Whether ⟨ξ⟩ is a spectral
   invariant (constant on isospectral sets) is a concrete question that the three-sheet picture can answer.

### Order n

- Lemma 2.7 and Theorem 2.8 do not use the order: 𝒜_λ = −iE_{n1} for H = i^n L_n, and the proof is word for word
  the same. So *for a commuting pair of any order, eigenvalues lie only over singular real points of the curve.*
  The odd-order paper has the regular-arc densities (VII.2.6) and the note on transport has the Schrödinger case
  (VI.9.9). The statement on eigenvalues in general order should be said once, in VII.
- Proposition 4.2 in every odd order (new, short). For H of order n = 2k + 1 with symbol kⁿ + …, the flux formula
  B(ψ, ψ) = −⟨ψ, Aψ⟩ per period holds for every Bloch wave, A = i[H, x]. The Lagrange form has signature (k, k + 1).
  The Floquet solutions with |ρ| ≠ 1 pair off into hyperbolic planes (ρ with 1/ρ̄), r of them, and the m unimodular
  ones are orthogonal to these. If A ≥ 0 the form is ≤ 0 on the unimodular ones, so (r, r + m) = (k, k + 1): m = 1.
  *Nonnegative velocity gives one channel in every odd order.* Check in VII whether this is stated; if not it is a
  half-page addition with a check on a fifth-order example.
- Section 5 in order n (medium). The n-point problem u(x) = u(x + 1) = … = u(x + n − 1) = 0 has the determinant
  𝔇 = det(e₁ᵀMʲ), 0 ≤ j < n, and Lemma 5.1(ii) becomes 𝔇·𝒲 = Vandermonde(ρ)·∏ψ_k(x) by the same two lines. The
  product of the (1, n) entries of adj(ρ_k − M) over the sheets is then 𝔇 times the determinant of the adjoint
  problem, and the trace formulas of Theorem 5.2 follow with R_m replaced by the radii between the collisions of
  e^{ω^jζ}. For even n this would give the multi-point analogue for the operators of Badanin and Korotyaev of order
  four. Not attempted here.
- Section 3 (the sheets): 3.1(i)–(ii) hold in any order with Σ𝒢(P_k) = 0 and e_n = ∏𝒢(P_k) rational. The formula
  for ξ in terms of e₂, e₃ is special to three sheets.

### Other proofs

- **5.3(iv)–(v) by Hadamard.** Each solution of Hu = λu is entire in λ of order 1/3 (growth exp(c|λ|^{1/3})). So
  𝔇(·, x), ℰ_M and 𝒩(·, x) are entire of order at most 1/3 and equal constants times their canonical products of
  genus zero, which converge absolutely since Σ|μ_n|⁻¹ ≍ Σn⁻³. The constant is fixed by Theorem 5.2(i).
- **2.9 from Paper 0.** For Q = iᵐP_m the mean of g can be read from Theorem 7.2 of Paper 0 (Green differential
  = dΩ₁ + Σ℘₁ₖduₖ): the mean replaces ℘₁ₖ by its mean over the torus, a constant. The paper does this in four
  lines; the Bridges item below names the result.
- **4.2(ii) by Kreĭn's theory of strong stability.** The multipliers on the unit circle have Kreĭn signatures (the
  sign of B). Three unimodular multipliers need signatures (+, −, −); nonnegative velocity forces all to be −. This
  is the language in which Hamiltonian-systems readers would state the proposition (Yakubovich and Starzhinskii,
  "Linear differential equations with periodic coefficients", to read).

### Bridges

1. **Whitham theory and real-normalized differentials.** The identity g_* dλ/F_η = dk puts Theorem 2.9 into the
   language of Krichever's averaging: dk and the corresponding differential dω for the flow of Q are the
   real-normalized differentials, and 𝒱 = dλ/dk restricted to the real ovals. The second velocity
   −F_λ g_*⁻¹ is dη/dk. The pair (X + K, flows of H and Q) is then the quantum counterpart of action–angle
   variables. Sources: Krichever, "The averaging method for two-dimensional integrable equations" (1988);
   Grushevsky and Krichever on real-normalized differentials (to read).
2. **Bispectrality and the Orlov–Schulman operator.** Lemma 2.7 says that F_η(λ, η)∂_λ acts on the joint
   eigenfunction as a differential operator in x, up to the primitive of g. On rational singular curves that
   primitive is a rational function of x, and M is a genuine bispectral partner in the sense of Duistermaat and
   Grünbaum and of Wilson. In Sato theory, M is the Orlov–Schulman operator multiplied by F_η, and (2.7) is the
   string-type relation [H, M] = −iF_η. This connects 2.7 to additional symmetries and Virasoro constraints.
3. **Berry connection.** In Theorem 2.10, K_lj = −i⟨u_l, ∂_k u_j⟩ is the interband Berry connection, and the
   statement is Blount's decomposition of the position operator, X = i∂_k + (intraband phase) + K. The theorem says
   that for third-order operators the interband part is a bounded operator, and Theorems VI.9.9–10 say that for
   Schrödinger operators this holds exactly for finitely many gaps. Solid-state readers know this object well.
4. **Entire functions of order 1/3 and infinite-genus curves.** The multiplier curve of a periodic H is a
   three-sheeted surface of infinite genus with branch points μ_n ± O(n⁻ᴷ). McKean's paper treats it for the good
   Boussinesq equation; the general framework is Feldman, Knörrer and Trubowitz, "Riemann surfaces of infinite
   genus" (to read). Theorem 5.3 supplies the asymptotic input that framework needs.
5. **Non-self-adjoint Hill theory.** For Section 6 (real q₀) the natural question is whether H is a spectral
   operator of scalar type. For Hill operators Gesztesy and Tkachenko gave a criterion in terms of the same data
   (multiplier discriminant and Dirichlet-type eigenvalues). Theorems 5.2–5.3 hold for complex coefficients, so the
   third-order criterion is within reach.

---

## Part III. Ergodic coefficients and the density of states (`bsq_3_ergodic_density_of_states.tex`)

### Verdict

No error found. Read in full: Propositions 2.1–2.3, Theorems 2.4–2.5, Corollary 2.6, Theorems 3.1–3.3, Remark 3.4,
Theorems 4.1–4.5, Corollary 4.6, Theorems 4.7–4.10.

Recomputed by hand:
- 2.4: the reverse Cauchy–Schwarz inequality |B(v,u)|² ≥ B(v,v)B(u,u) in signature (1,2), and the deficit
  d(ε) = γ/ε − ∂_εγ = −ε∂_ε(γ/ε).
- 2.5(ii): with v = rb + sc + td, B(v,v) = 2Re(r s̄) − |t|² and s = B(v,b), hence s = O(δ), t = O(√δ); and the identity
  from the (1,1) entry of 𝐁⁻¹ being zero.
- 3.1: the count N ≤ 1 + 2 + … + 8 = 36.
- 3.3: the limit 1/(2Δ′²t² + N) and the integral ∫₀^∞ 2dx/(1 + x⁴) = π/√2.
- 4.1: the constant 3 log 2/(π(1 + 3(1 − log 2))).
- 4.4: |Z′|² ≤ |r_L − r_R|²|Z|² = 2 Re Z.
- 4.9(i): both algebraic identities ((X/2 − Y)² + 3Y² = (X − 5Y)²/7 + 3(X + 2Y)²/28 and q_{1,x} = −3(X + 2Y)) and
  the resulting bound J ≥ 3m_* Var q₁ + (9/28)𝔼q²_{1,x}.

Read for structure only: the measurability paragraphs before 2.2, the chart argument in 3.1 (σ-measure of the
sublevel set), "Separation when (E) fails" and "Half-line norms" in 3.2, the uniform bounds in 3.3, the constructions
in 4.3, 4.5, 4.8, and Theorem 4.10.

### Issues

1. **Minor, redundancy.** Theorem 2.5(iii) proves that the absolutely continuous spectrum is ℝ by the Kotani
   argument. Theorem I.5.1(iii) already gives this for all bounded coefficients, with no ergodicity. The paper should
   say so in the statement ("by Theorem I.5.1 the absolutely continuous spectrum is ℝ; here we identify the lines and
   the multiplicity") so that the reader does not take the ergodic argument to be needed for that part.
2. **Minor, structure of Section 4.** General bounds (first half of 4.1, 4.2, 4.4, 4.6, 4.7, first half of 4.8) and
   constructions (second half of 4.1, 4.3, 4.5, second half of 4.8) alternate, and the constructions refer back to
   block estimates inside earlier proofs ("the short-block bound", "the pair of deterministic estimates in the proof
   of Theorem 4.3"). Collect the block estimates in one lemma (D_x ≤ C min(L², k⁻²) on a block, ≥ c min(L², k⁻²) on
   the middle half), stated once, then give the general bounds, then the constructions.
3. **Minor, 2.2 preamble.** The two pages on discrete time, measurability and the comparison of rates with singular
   values are needed, but they stand between the statement of the question and Proposition 2.2. Move them to an
   appendix "Ergodic theorems used" and refer to it; the odd-order paper uses the same text.

### Readability

- Section 2 reads well for someone who knows Kotani theory: each proof says which step of Simon's or Craig and
  Simon's argument it follows and what changes (lines in the ball instead of Weyl functions). Keep that.
- Theorem 3.2 has a seven-part proof. Give a five-line outline first: (1) zero energy is the symmetric square of a
  second-order equation; (2) the Green function is i/(2(m₋ − m₊)²); (3) the tail constant is the overlap of two
  stationary densities; (4) the overlap is positive exactly when some product is elliptic; (5) otherwise the two
  supports are separated with all moments.
- The abstract and the introduction of this paper list twelve results on the density of states. For a reader the
  message is three sentences: the density is in weak L^{3/2} and no better; its infinities are exactly the polar G_δ
  sets for the kernel |x − y|^{−2/3}; it is an A₁ weight. Lead with those.

### Extensions and gaps

1. **Point spectrum for independent cells with a discrete law (open, stated in the paper).** Theorem 3.1 needs a law
   with Hölder exponent above ½. An eigenvalue needs L₋(E) = L₊(E), three real conditions on the null sphere
   against one real parameter E, so none is expected for any nondegenerate law. The companion VIII has a correlated
   family with eigenvalues, which shows that independence must be used.
2. **Remling-type theorem on the set of multiplicity three (open, listed in CLAUDE.md).** Kotani's theorem 2.4(i)
   says that ergodic operators are reflectionless on {γ = 0}. The deterministic counterpart would be: every right
   limit of a bounded pair is reflectionless (the two limit lines in the ball coincide) almost everywhere on the
   set where the absolutely continuous spectrum has multiplicity three. The tool is value distribution for
   holomorphic maps to the ball under the action of U(1,2) (Breimesser and Pearson for the half-plane). On the set
   of multiplicity one nothing is expected: Theorem I.5.1 shows that this part of the spectrum is there for all
   coefficients.
3. **Density of states in order n.** The bound ν(I_h) ≤ Ch^{1/3} is the free scaling. For odd order n and
   nonnegative velocity form the conjecture is ν(I_h) ≤ C_n h^{1/n}, weak L^{n/(n−1)}, and polar sets for the
   kernel |x − y|^{−(n−1)/n}. The proofs here use the convexity identity for |u|², which is special to n = 3; see
   the section on the odd-order paper.
4. **Pointwise asymptotics at zero energy (open, stated in Remark 3.4).** Theorem 3.3 gives the vague limit of the
   rescaled measures. A pointwise statement needs regularity of ν near 0, which Theorem 3.1 gives only in L^l.
5. **4.9(i) as a statement about the Schrödinger operator S = −3∂² − q₁.** J is a multiple of the third KdV
   invariant of S minus its value for the constant potential with the same mean, and the inequality bounds it below
   by the spectral gap times the variance. The proof passes through the Riccati variable a = ψ′/ψ, which is the Miura
   transformation, and the two squares are modified-KdV densities. Two consequences worth checking: (a) the same
   method should give a lower bound for each higher KdV invariant in terms of m_*; (b) for periodic q₁ the inequality
   is one between gap lengths and the lowest periodic eigenvalue, and may be known in that form (trace formulas of
   Hill's equation). A literature check before any claim: McKean and van Moerbeke; Korotyaev's estimates for
   periodic potentials in terms of gap lengths (to read).

### Order n

- Section 2: done in the odd-order paper (VII.3.1–3.9), except determinism (2.4(iii)), which needs a local
  Borg–Marchenko theorem of order n.
- Section 3: the zero-energy reduction to the symmetric square is special to order three with p = 0 (for order
  n = 2k + 1 with only the leading "KdV-type" coefficient one gets the 2k-th symmetric power, and the same method
  would apply). Theorem 3.1 (Lie algebra generated by cell transfers is all of su(1,2)) should hold for su(k, k+1)
  with a longer block; the proof structure (interpolation in the conjugation map, brackets of a cycle) carries over.
- Section 4: see Extensions 3.

### Other proofs

- **2.5(ii) by a general fact.** At an energy with γ > 0 the two Weyl lines converge to the stable and unstable
  lines. This is the statement that a dichotomy with a centre direction is robust under the small non-self-adjoint
  perturbation iδ; the paper's proof by the mixed Lagrange identity is shorter and gives the rate √δ, so nothing to
  change.
- **4.2 (weak L^{3/2}) by 4.4 (A₁).** An A₁ weight satisfies a reverse Hölder inequality, and the second inequality
  of (4.4) is exactly the statement that ν(U)/ν(I) ≤ C(|U|/|I|)^{1/3}. So Theorem 4.2's measure bound follows from
  4.4 once one has a single interval normalization (the uniform cube-root bound of 4.1). The dimension statement
  still needs the envelope (4.2). Presenting 4.4 first would shorten the section.

### Bridges

1. **Virasoro and W₃.** For p = 0 the operator L₃ = ∂³ + q₁∂ + ½q₁,ₓ is the second Hamiltonian operator of KdV, and
   L₃u = 0 is the equation of the stabilizer of q₁ in the coadjoint representation of the Virasoro algebra; its
   solutions are the products of two solutions of Hill's equation, the fact used at the start of Theorem 3.2. The
   classification of coadjoint orbits by the conjugacy class of the monodromy (elliptic, parabolic, hyperbolic;
   Lazutkin and Pankratova, Kirillov, Segal, Witten) is the classification behind condition (E). With q₀ ≠ 0, L₃ is
   the Lax operator whose second Gelfand–Dickey structure is the W₃ algebra. None of the papers says this; one
   remark in Part III and one in Part I would connect the series to a large literature. Sources to read before
   citing: Kirillov, "Infinite-dimensional Lie groups: their orbits, invariants and representations"; Witten,
   "Coadjoint orbits of the Virasoro group"; Ovsienko and Khesin on the Gelfand–Dickey bracket.
2. **Chiral anomaly and index.** The forced zero exponent comes from the signature (1,2): the net number of
   right-movers is 2 − 1 = 1. In the physics of edge states this is the statement that a chiral channel cannot be
   localized, and the invariant is an index (spectral flow). Ludwig, Schulz-Baldes and Stolz are cited; the general
   framework is that of Schulz-Baldes and coauthors on Lyapunov spectra in pseudo-unitary groups.
3. **Potential theory.** Theorems 4.2–4.5 are statements about Riesz potentials of order 1/3 on the line (Frostman
   measures, capacity, polar sets). The same vocabulary describes sets of infinite density of states for random
   Schrödinger operators with logarithmic kernels (Craig and Simon). Here the kernel is a power because the free
   density is |E|^{−2/3}.
4. **Muckenhoupt weights.** Theorem 4.4 says the density of states is an A₁ weight with absolute constant. This
   gives for free: the Hilbert transform of ν (the real part of the averaged Green function, that is −w′) is in weak
   L^{3/2} too, and the maximal function of d is comparable to d.
5. **Bäcklund transformations at complex parameters.** Theorems 4.9(iv) and 4.10 produce nonconstant pairs with the
   density of states of a constant pair by double commutation at non-real energies. For KdV the corresponding
   transformations add solitons and change the spectrum. Here they are isospectral in the strong sense. The orbit of
   the constant pair under these transformations is an infinite-dimensional family that plays the part of the
   isospectral torus; its closure and its relation to the finite-gap pairs with the same multiplier curve are open.

---

## Part IV. Scattering and embedded eigenvalues (`bsq_4_scattering_embedded.tex`)

### Verdict

No error found. Read in full: Propositions 2.1–2.3, Theorem 2.4, Proposition 2.5, Theorem 2.6, Propositions 3.1–3.3,
4.1(i), 4.2, Theorem 5.1 (simplicity and necessity), Theorems 5.2 and 5.3 (lower bounds).

Recomputed by hand:
- 2.2(v): the jump (2 − m)/3 of ξ_K at zero and the count 2π((2 − m)/3 − N).
- 2.3: both formulas for q₁ and p from σ = s + it, and that they vanish outside [−a, a].
- 2.4: the adjoint formulas (Ad(e^{sX})E = E − sH − ½s²X), the eigenvalues 0, ±i√2 of E − X, det R = 1, and the
  cancellation δ·Ad(e^{−(c/δ)X})A + (c²/2δ)X = δA + cH.
- 2.5: the count dim V = 6N + 2 + g.
- 2.6(iv): the triangular form of the transfer at zero and the bound |c + c̄/c + 1/c̄| ≥ 1.
- 3.3: the system in τ = log|x|, and the Euler example (s(s − 1)(s − 2) = −10i has the root −1 − i).
- 4.1(i): each step of the Jensen argument (growth 2a·m(θ) + aδ, lower bound 3K²e^{−2aν}).
- 5.1, necessity: the flux identity 3τ = ρ″ + q₁ρ, the covering bound ∫l⁻² ≤ 8∫W, the constants 81/4, 9/28,
  A ≤ 13B, B ≤ 126∫W, the oscillation estimate (the contradiction needs |E|h² < 64; the terms give < 22), and
  72B + 37A ≤ 69678∫W.
- 5.2: 4f″ = (3θ′² − V)f for U = f²e^{iθ}; the length bound 4/m₋ + 4/m₊; V = B(1 − B)(L − R)² − 2B′(L − R) and its
  mass 4(1/a + 1/c); the minimum 8√(αβ).
- 5.3: Lν(I) ≥ 16 from the Dirichlet Green function, and the quantile argument.

Read for structure only: the tree construction of 4.1(ii) (induction estimates, Rouché, shrinking discs), and the
sufficiency half of 5.1 (anchor, joining a block, matching at zero, protecting the complement).

### Issues

1. **Minor, statement can be sharpened.** In Proposition 2.2(v) and 3.2(iv), m is "the order of the zero of n at
   ζ = 0", with m ≥ 0. The proof of Theorem 2.6(iv) shows more: if n(0) = 0 then the transfer at zero is upper
   triangular and n(ζ) = ζ²(c + c̄/c + 1/c̄) + O(ζ³) with a coefficient of modulus at least 1. So m is 0 or 2, never 1
   and never more than 2, and the jump of ξ_K at zero is 2/3 or 0. Proposition 3.3(iii) says this; 2.2(v) and
   3.2(iv) should too, with a forward reference.
2. **Minor, rule of the project.** Two sentences of the main text say what was not looked up or studied: "We have
   not looked up for which class of functions f the general theory then gives the trace formula" (after 2.2), and
   "they were not studied" (resonances, after 3.1). The first belongs in `notes/unread-sources.md`. The second is a
   fair statement of an open question and can stay, reworded ("we do not study them").
3. **Minor, letters with several meanings.** B is the Lagrange form, a numerical constant (4.1), the integral ∫ρ/l
   (5.1), a cut-off (5.2) and a block B_n; A is a transfer matrix, the constants of motion A_k, ∫lτ, and a tail
   coefficient; W is |q₁| + |p|, the normalized transfer A/A₁₁, and −p/E; T is the transmission factor, the
   transfer (2.6(iv)) and Σ√|λ_j|; M is the size of the coefficients, ‖u‖_{2,J} and ‖U′‖_∞. The text flags two of
   these. Section 5 is the hardest part of the paper to read for this reason.
4. **Minor, length.** The paragraph on Korotyaev's statement after Proposition 2.3 is some thirty lines of
   who-said-what. Three sentences in the paper (the statement, the counterexample, that Deift, Tomei and Trubowitz
   already note it) and the rest in a note.

### Readability

- Section 2 is the clearest part: each statement is followed by what it means for scattering.
- **One joining lemma.** Blocks are glued at large distance three times: 4.1(ii), 5.1 (sufficiency), 5.3
  (construction). Each proof re-derives that the gap matrix divided by e^{ζL} tends to diag(1,0,0), that lines
  converge, and that D_joined → D_old·D_block. State this once as a lemma with its C¹ form, and cite it.
- Theorem 5.1: put the two-line reason first (it is in the sentence after the statement, and it is good): an
  eigenfunction at energy E cannot be nearly constant over a length |E|^{−1/2} without help from the coefficients;
  and a plateau p = −E of that length, where the equation is u‴ = 0, costs |E|·|E|^{−1/2}.

### Extensions and gaps

1. **A homogeneous inequality of Lieb–Thirring type (open; proved on 26 December 2026 with C = 65000, IV.5.1, #181).** The bound Σ√|E_j| ≤ 70000∫(|q₁| + |p|) holds after a
   normalization (‖q₁‖_∞ ≤ 1, |E_j| ≤ 1) and is not invariant under q₁ ↦ s²q₁(s·), p ↦ s³p(s·). The invariant form
   would be
   Σ_j √|E_j| ≤ C(‖q₁‖₁^{3/2} + ‖p‖₁^{3/4}),
   with no condition on the sup norms. The normalization enters the proof only in the oscillation step (through
   ‖q₁‖_{2,J}). Theorems 5.2–5.3 give the sharp constant in the regime ‖q₁‖₁ → 0, ‖p‖₁ → ∞ with the product fixed.
   For p = 0 the regime is different (the certified example after 2.2 has p = 0), and the inequality would read
   Σ√|E_j| ≤ C‖q₁‖₁^{3/2}; a δ-function in q₁ is the natural test.
2. **Resonances.** D continues to ℂ minus the ray −i[0, ∞) for integrable coefficients (3.1(i)). Its zeros below
   the axis, and its jump across the ray, were not studied. The jump across the ray is where the "reflection"
   that is absent on the real axis must be: on the ray two exponents have equal real parts. Inverse scattering in
   the sense of Deift, Tomei and Trubowitz uses exactly these data. A statement that D on the real axis, the
   eigenvalues and norming constants, and the jump on the ray determine (q₁, p) would complete the picture; Part V,
   Theorem 5.5 shows that less does not suffice.
3. **Order n.** For odd n = 2k + 1 the same counts hold: at a real energy the solutions bounded on the left form a
   space of dimension k + 1, likewise on the right, so there is one bounded solution and no reflection; the decaying
   solutions on each side form maximal isotropic k-planes for a form of signature (k, k + 1), and two such planes
   (graphs of isometries ℂ^k → ℂ^{k+1}) meet in codimension 3 for every k. So "an eigenvalue costs two real
   conditions" in every odd order. Theorem 2.4 needs only that the principal nilpotent and the coefficient
   directions generate 𝔰𝔲(k, k + 1), and fact (2) of its proof is general. So embedded point spectrum can be
   prescribed in every odd order, and Proposition 2.5 holds with "order not divisible by n". The determinant and
   trace class statements are already in Östensson and Yafaev for every order. Worth one theorem in the odd-order
   paper.
4. **The criterion Σ√|E_j| < ∞ in order n (question).** The plateau (lowest coefficient equal to −E on a length ℓ,
   cost |E|ℓ) and the kink in the highest coefficient (cost of order 1/ℓ) balance at ℓ = |E|^{−1/2} in every order,
   since the product of the two L¹ norms has the dimension of E whatever n is. So the same criterion is expected
   whenever both coefficients are present.
5. **Even pairs.** After 2.2 an eigenvalue of an even pair is two real conditions (r = w = 0). For p = 0 and even
   q₁ the spectrum is symmetric. A one-parameter family then has eigenvalues at isolated parameters; how many, as
   the amplitude grows, is a clean question that Proposition 4.1 bounds from above (linear in a·M).

### Other proofs

1. **Wave operators by the trace class method.** By 2.1(vi) the difference of the resolvents is of trace class.
   The theorem of Birman and Kuroda then gives existence and completeness of the wave operators at once. For
   integrable coefficients the same holds: |W|^{1/2}(H₀ − z)⁻¹ and |W|^{1/2}∂(H₀ − z)⁻¹ are Hilbert–Schmidt, since
   the free kernel and its first derivative are square integrable in x − y. This replaces the compactness argument
   in the proof of 3.1(iv). What the paper's direct proof adds is the closed form of the wave operators.
2. **S = T(H₀) from multiplicity one.** The absolutely continuous spectrum has multiplicity one, so the scattering
   matrix at each energy is a number of modulus one, equal to its own determinant. The formula of Birman and Krein
   gives det S(λ) = e^{−2πiξ_K(λ)}, and ξ_K = (1/π) arg D. So T = D̄/D with no Wronskian computation. The paper
   proves the Birman–Krein formula here by hand; either order of deduction is fine, but the remark explains why
   there is nothing but a phase.
3. **Theorem 2.4 by a controllability theorem.** Step 1 is the "Lie saturate" argument of geometric control
   theory. With unbounded controls and a compact element in the algebra (E − X), the theorems of Jurdjevic and
   Sussmann (cited, not read) or Jurdjevic and Kupka give controllability of the system on Gᴺ from the bracket
   condition, which is facts (1) and (2). The elementary proof is two pages and self-contained; keep it, and say in
   one sentence that it is a special case.

### Bridges

1. **Lieb–Thirring inequalities.** For −d²/dx² + V on the line, Σ√|E_j| ≤ ½∫V₋ is the critical case, sharp for a
   δ-potential (Hundertmark, Lieb and Thomas; to read). Theorem 5.1 has the same exponent and the same norm for an
   operator of order three and for eigenvalues inside the continuous spectrum, and Theorems 5.2–5.3 are sharp
   constants with an explicit optimizer, (1 − 2|y|/P)₊². This is the comparison a reader from mathematical physics
   will make first; the paper compares only with Bargmann and Calogero.
2. **Levinson's theorem as an index theorem.** The count in 2.2(v) has the unusual threshold term (2 − m)/3 with
   m ∈ {0, 2}. Kellendonk and Richard read Levinson's theorem as the index of the wave operator, with threshold
   terms as winding numbers of an explicit symbol at zero energy (to read). The value 2/3 should come out of the
   free operator i∂³ at zero energy in that framework, where three exponents meet.
3. **Squared eigenfunctions.** Proposition 2.5 says that the products F_j, G_j at N energies are linearly
   independent unless an operator of order prime to 3 commutes with L₃. For KdV this is the independence and
   completeness of squared eigenfunctions (Kaup; Sachs; to read), and its failure for finite-gap potentials is
   Novikov's equation. The proposition is the third-order form, with the exact defect.
4. **Geometric control theory.** Theorem 2.4 treats the eigenvalue equation at N energies as one control system
   on SU(1,2)ᴺ. The same point of view applies to any Lax operator: the coefficients are the controls. For
   Schrödinger operators the group is SL(2,ℝ)ᴺ, and the statement "finitely many transfer matrices can be
   prescribed" is the starting point of rational approximation results for inverse problems.
5. **Variational problems for eigenvalues.** Theorem 5.2 is a problem of Keller type (given the size of the
   potential, how extreme can one eigenvalue be), with two coefficients and a hyperbola QP ≥ 16 of optimal pairs.

---

## Part V. Recovery and nonuniqueness (`bsq_5_recovery_nonuniqueness.tex`)

### Verdict

No error found in a proof. One sentence about second-order operators is wrong (Issue 1).

Read in full: Propositions 2.1–2.4, Theorems 3.1, 5.1–5.6, Propositions 3.2, 3.3, 5.4, Theorem 3.4, Theorems 4.1–4.3,
Remark 4.4, Proposition 4.5. Read for structure only: 2.5–2.10 (generic slopes, the real loop, Green jets, ordinary
jets, several exceptional energies), 3.5 (inserting a measure) and 5.7 (measure in the second Weyl ratio; its
inequality (**) is an interval computation that was not rerun).

Recomputed by hand:
- 2.9: the Riccati coefficients r₁ = −q/3, r₂ = q′/6 − ip/3, the recurrence v_{n+2} = −v_{n+1} − v_n/3 and
  v_{n+6} = −v_n/27.
- 3.1(iii): (log τ)″(x₀) = 0, (log τ)‴(x₀) = −4ν, so q₁,ₓ changes by −12ν.
- 5.2: d₈ for q₁ = c, p = k/c + A cos(√c x + φ) is a constant plus (4/9)cA² cos².
- 5.3: the Phragmén–Lindelöf step (order 2/3 in the half-plane, boundary growth (1 + |τ|)^{4/3}).
- 5.5: both changes of Weyl data from B(u, f)(0) = 1 and h̄ − m₁, and that m₂ − hm₁ is fixed.
- 5.6: the formula for ṁ₁ from (Au)ₓ(0) − m₁(Au)(0).

### Issues

1. **Wrong sentence about Schrödinger operators (should be fixed).** Section 3 opens: "For Sturm–Liouville
   operators and real λ₀ this is the double commutation method of Gesztesy and Teschl. There λ₀ has to be real to
   give a real potential. Here the Lagrange form B makes non-real λ₀ possible." For −d²/dx² + V the same formulas
   with non-real λ₀ work and give a real potential: τ = ∫ₓ^∞|f|² equals W(f̄, f)/(2iν), so V − 2(log τ)″ is the
   two-step Darboux (Crum) transformation at λ₀ and λ̄₀. Tested numerically for V = −2 sech²x, k = 0.7 + 0.5i (the
   potential changes by a real amount, and the transformed solutions satisfy the new equation to 10⁻³⁰; script
   `schr_complex_dc.py`, in the scratchpad, to be moved to `spectral/checks/` with the fix).
   What is different in order three is the dimension: for non-real λ₀ the space N₊(λ₀) has dimension one for a
   Schrödinger operator, and its element has no zeros, so the prescribed-zero construction of 3.1(iii) is not
   available, and the transform of the free operator is the free operator. (*Corrected.* I first wrote here
   that therefore no such transformation preserves G(x₀, x₀, ·). Codex showed in review #162 that this is false:
   a seed without zeros preserves the diagonal at x₀ whenever the new potential is the reflection of the old one
   about x₀, as for the displaced soliton at the midpoint of its two centres. See the addendum below.) For L₃, N₊(λ₀) has dimension two (Part I, after Lemma 2.3),
   so there is a seed that vanishes at x₀. Proposed wording: "For Sturm–Liouville operators the same formulas with
   non-real λ₀ are the two-step Darboux transformation at λ₀ and λ̄₀; the seed is then the Weyl solution, unique up
   to a factor and without zeros. Here the space of seeds has dimension two, and this is what gives a seed that
   vanishes at a prescribed point." The same correction applies to CLAUDE.md ("double commutation with a complex
   parameter" is listed as one of the four developments; the development is real, its description should be "with
   a two-dimensional space of seeds").
   *Addendum, 26 December, after Codex acted on this issue (#162).* The opening of Section 3 now says that a
   conjugate pair of non-real parameters gives a real Schrödinger potential (Fernández, Muñoz and Ramos) and
   that the difference in order three is the two-dimensional space of seeds. Codex also added Proposition V.3.6:
   for the conjugate-pair transform of −d²/dx² + V, with a = −(log τ)′, the diagonal Green's functions at 0
   agree to order e^{−2L Im √z} along arg z = 3π/4 if and only if V♯(x) = V(−x) on [−L, L], if and only if a is
   even there. **I checked this proof and found no error.** Recomputed by hand: Im(f̄f′) = ντ; Re m = (a′/a − a)/2
   and Im m = ν/a; the formula for V from the Riccati equation, and its imaginary part as an identity in a;
   det T = (z − μ)² + ν²; the identity m₊♯ + m₋ − a′/a = ((A + am₋)/a)(1 − G/G♯), which reduces to the
   determinant formula; the sizes |A + am₋| ≍ |z| and |G♯| ≍ |z|^{−1/2} that give the prefactor |z|^{−3/2}; that
   −m₋ is the right Weyl function of V(−x); the initial value argument (a(x) and a(−x) solve the same second-order
   equation with the same data once a′(0) = 0); the example (any even positive a). The converse direction with
   the exact rate needs only the constancy of the Wronskian on [0, L]. `check_schr_reflection.py` passes. Not
   verified by me: the theorem numbers cited from Gesztesy and Simon (2000) and the equation numbers cited from
   Fernández, Muñoz and Ramos.
2. **Minor, redundancy.** The proof of 3.1(iii) proves dim N₊(λ₀) = 2. Part I states it after Lemma 2.3. Cite it.
   (Done by Codex on 26 December, #162.)
3. **Minor, letters with several meanings.** τ is the antiholomorphic involution of the curve, the function
   ∫|f|², a time, and −ik (5.7). D is a divisor, the set of sites (4.2–4.3), a formal operator (end of Section 3)
   and a matrix. K is the curve, a field, diag(1, −1, 1), T⁻¹ and a compact set. h is the vector of eigenfunctions,
   N(r − r^τ)/2, a Gaussian sum and a complex parameter.
4. **Minor, length and focus.** Section 2 has ten results; 2.5–2.10 refine one question (which extra data at x₀
   remove the 2^g choices inside a finite-gap class) to a fine point (largest odd integer at most g; ⌈k/2⌉ samples).
   They are 700 lines of dense proof, and the companion notes `recovery_1` and `recovery_2` exist for this topic.
   Part V would be stronger with 2.1–2.4 and a statement of 2.5 and 2.9, and the rest in the companion.

### Readability

- Sections 3 and 4 are the best-written part of the series: each construction is followed by "why this works".
- The proof of 5.7 is the hardest in the series to follow: a rational approximation with Blaschke products, a
  condition (**) on a logarithmic potential with a density given by three decimal numbers, and the bandwidth
  (23/17)³. A reader cannot tell what is essential. Say first that (**) asks for a measure ν on the set K of
  exponents whose potential, in the external field Re z, is negative on K and beats the competing exponents on a
  contour around K, and that any such ν proves the theorem for that band.
- 2.3: the three paragraphs comparing with Dubrovin and Natanzon belong in a remark of five lines.

### Extensions and gaps

1. **Complex double commutation in every odd order.** The identities behind 3.1 (|Ug|² = |g|² + (|φ|²/τ)′ and
   τ = −B(f, f)/(2ν)) use only the Lagrange identity. For order n = 2k + 1 the seeds form a space of dimension
   k + 1 on which B is negative, so a seed can be made to vanish at k prescribed points, or to order k at one point,
   at every non-real λ₀. Then Theorem 4.1(ii) (two observation points, which for n = 3 needs the asymptotic
   construction of special λ₀) becomes: the Green matrix on k points is preserved, for every λ₀. One theorem for
   the odd-order paper.
   *Corrected and carried out by Codex, 26 December (#164–166).* The seed space of dimension k + 1 is at the
   right end only when (−1)^k Im λ₀ < 0, and at the left end otherwise (for n = 5 and Im λ₀ > 0 the right space
   has dimension two); I had not said which end. With the end chosen by this rule the proposal is Theorem
   VII.2.7. Theorems VII.2.8 and 2.9 go further: k + 1 distinct points by a choice of energy, and a count of
   the admissible energies for repeated points. I read the three proofs and found no error; see the addendum
   at the end of the section on Part VII.
2. **An A-function.** Proposition 5.4(i) writes the first variations of m₁, m₂ at zero coefficients as Laplace
   transforms in the two variables s₁ = (1 − ω)ζ and s₂ = (1 − ω²)ζ. The nonlinear statement to aim at is the
   third-order form of Simon's representation: m_j(λ) − m_j⁰(λ) = ∫₀^∞ (A_j(α)e^{−s₁α} + Ã_j(α)e^{−s₂α}) dα, with
   amplitudes on [0, a] determined by the coefficients on [−a, 0]. It would give the local theorem on every ray
   on which Re s₁ ≠ Re s₂ decides which term is seen, and would answer the question left open after 5.3 (rays other
   than iℝ₊). On iℝ₊ the two real parts agree, which is why that ray works with both ratios.
3. **Exact equality for compactly supported pairs (open).** 5.5 gives pairs with one combination c₁m₁ + c₂m₂ equal
   on the whole half-plane; the transformed coefficients are not of compact support. Proposition 5.4(ii) proves that
   to first order at zero no compactly supported variation is invisible. A proof for the nonlinear problem near
   zero would follow from an inverse function theorem in a space of entire functions of ζ of exponential type
   (Paley–Wiener), since 5.4(ii) says the linearization is injective with the two symmetry conditions as its range.
4. **The band condition in 5.7.** B/A ≤ (23/17)³ comes from one choice of density. The question is which compact
   sets of energies admit a measure ν with (**). This is a condenser problem with an external field (weighted
   potential theory); an existence theorem there would replace the interval computation.
5. **Theorem 4.2 for the Green matrix on all of D.** 4.2 asks for one invisible eigenvalue on a uniformly separated
   set; 4.3 hides finitely many on a finite set. Finitely many on an infinite separated set, with a common bound on
   the coefficients, is the natural common extension; the product w of 4.2 would have to be built for several
   energies at once, and the count of free parameters per gap (Theorem IV.2.4) suggests a density condition
   (number of energies times a length less than the spacing).

### Order n

- 2.1–2.3 (reflection; the 2^g choices; divisors of real bounded coefficients) hold for a pair (L_n, P_m) with
  n odd and gcd(n, m) = 1 with the same proofs: the inputs are the Lagrange form, the product formula
  θ = |ψ|² dλ/B on real points, and Stokes on one half of a dividing curve. For general n the Green differential is
  in Paper 0, Section 10. The signature (k, k + 1) enters only through which real points carry B > 0.
- 3.1–3.4: see Extension 1.
- 5.3 (local Borg–Marchenko) in order n needs n − 1 Weyl ratios and the ray on which the n − 1 subdominant
  exponents have equal real part. That happens only for n = 3 (the two exponents ωζ, ω²ζ are conjugate on iℝ₊); for
  n = 5 and real ζ the real parts are 1, cos 72° (twice), cos 144° (twice), and the Weyl space is no longer a
  line. So the bound on T_v in the proof does not carry over as it stands, and the A-function of Extension 2 looks
  like the right tool. This is the obstacle behind the open question "determinism for odd order" in the odd-order
  paper.

### Other proofs

- **2.3(i), dividing type.** A real curve is of dividing type exactly when it carries a real meromorphic function
  that is real only on the real points (a separating morphism). The proof constructs the half 𝒦⁺ from the section
  P₋(λ) by hand. It may be shorter to exhibit the function: on 𝒦⁺ the Weyl ratio m₁ = ψ′/ψ at x₀ is defined on
  the curve, and Im of a suitable combination has a sign on 𝒦⁺ by the Lagrange form (B(ψ, ψ) has a sign off the
  real points). Worth a try; it would also connect with Bridge 1.
- **5.1–5.2.** Nothing shorter exists; these are two-line consequences of the expansion of ξ.

### Bridges

1. **Commuting non-self-adjoint operators and determinantal representations.** Livšic, Kravitsky, Markus and
   Vinnikov attach to a pair of commuting operators a real plane curve with a determinantal representation, and
   Vinnikov classifies self-adjoint representations by a sign condition on the real ovals and a point of a real
   torus in the Jacobian (to read). Proposition 2.3 is the same structure: det(η − 𝒥(x, λ)) is a determinantal
   representation depending on x, 𝒫 is the set of sign-definite differentials, and the admissible divisors fill a
   real torus. The x-flow is a straight line on that torus. This would place 2.3 in a known framework and give the
   count of components.
2. **Separating morphisms.** The degrees of separating morphisms of a real curve form a semigroup (Kummer and
   Shaw; Gabard; Coppens; to read). For the curves of self-adjoint pairs the trigonal map λ is not separating
   (three real points over some λ, one over others). Which functions are, and of what least degree, is a question
   about these curves that the positivity of θ may answer.
3. **Darboux, Crum, and the Grassmannian.** The seeds at λ₀ are the points of the projectivization of N₊(λ₀), a projective line; the
   transformed curve is the old one with two points over λ₀ identified (the remark at the end of Section 3). In
   the Segal–Wilson picture this is the passage to a subspace of codimension one of W, and reality of the
   coefficients is the condition that the two identified points are exchanged by the involution up to the choice
   of seed. KP solutions from curves with non-real nodes of this kind are the "breather-like" real solutions of
   KP1 (to compare with Dubrovin and Natanzon for singular curves).
4. **Interpolation and sampling.** Theorem 4.2 (an eigenvalue can be invisible on D if and only if D is
   uniformly separated) is a statement of the type of the theorems on zero sets and sampling sets in spaces of
   analytic functions: the eigenfunction constructed is e^{g}·∏tanh(x − x_j), a bounded analytic function in a
   strip with prescribed zeros. The necessity is a Bernstein-type inequality for eigenfunctions.
5. **Galois groups of enumerative problems.** 2.5–2.7 compute the monodromy of "choose g of the 2g zeros" (the
   full symmetric group over ℂ, a proper subgroup with a transposition-free loop over ℝ). This is Harris's
   uniform position principle and its real form; the real loop of 2.7 is an explicit element of the real
   monodromy group.

## Velocity note (VI). Ballistic transport and asymptotic velocity (`bsq_6_ballistic_transport.tex`)

### Verdict

No error found. Read in full: Sections 2–8 (Kotani facts, the normalized Weyl solution, the averaging lemma, the
proof that the mean ν of φ² vanishes, the representation, the resolvent profile, Theorem 6.1, the continuum,
Jacobi matrices, Proposition 8.3) and Theorems 9.1, 9.2, 9.3, 9.4, 9.9, 9.10. Read for structure, with the new
steps checked but the inherited steps taken on trust: 9.7 (mixed spectrum) and 9.8 (moving phases), which are
written as lists of changes to earlier proofs. No script was rerun.

Recomputed by hand:

- Theorem 6.1: the Fourier transform of 1_{s>0} e^{−as} U_{σTs} f is −(iσ/T) R f; Plancherel gives the factor
  1/(2πT) = δ/(2πa); the substitution r = avs turns ∫ m e^{−2mr} h(r/a) dr / (2πa) into
  ∫ e^{−2as} h(sv) ds / (2π); p(s) = 2^{−s} − 4^{−s} has its maximum 1/4 at s = 1.
- Section 7: the two-sided inequality c_δ² Im F ≤ P_δ ∗ g ≤ Im F from the Herglotz representations of F and of
  −1/F and Cauchy–Schwarz.
- Theorem 9.1: Im ρ_n = −1/(2a(n)d_n); W_n(∂_E φ, conj φ) = −i ∂_E φ(n)/φ(n) + a(n) d_n ∂_E ρ_n; formula (fgderivative);
  the sharpness step Y(t+s) − Y(t) = U_t^* Y(s) U_t; the entries of [J, A].
- Theorem 9.2: |z|² = (tr B)² − 4 det B + 4; subadditivity of F_N.
- Theorem 9.3: the least second moment 1/(12α²) and b(I) = (α^{−2} − 1)/12; (X − x)ψ = Cψ for an eigenvector of
  PXP; the Sylvester equation J₊D − DJ_I = C₊ with ‖D‖ ≤ ‖C₊‖/Δ; the constant 2√2; the trace computation
  ⟨‖U^*CU − C‖²⟩ ≥ 2(1 − 2/(TΔ))‖C‖².
- Theorem 9.7: the fourth-root device (|q_j| < 1 because principal fourth roots of Herglotz functions lie in a
  sector of opening π/4; q_j is real on K; |q|² = Re q² + 2 (Im q)²).
- Theorem 9.9: φ = √d exp(iw∫dy/F) solves Hφ = Eφ by the Riccati-type equation, with Wronskian i; the derivative
  of the Wronskian with ∂_E φ is −d; (fgdot); [H, A] = 2iq′.
- Theorem 9.10: the WKB states (error terms (η+‖p‖)²/4k², ‖p′‖/2k, k/L), 7/8 ≤ (η/k)‖C‖; the exponential
  Herglotz bound, whose unconstrained maximum is log(1/r).

### Issues

None that affects a statement. Minor:

1. **Section 9 is ten theorems, each proved as "the proof of the previous one with changes".** By 9.7 and 9.8 the
   reader has to hold four earlier proofs in mind, and the two proofs are telegraphic. See Readability for a
   restructuring that would shorten the note and make 9.7–9.8 checkable.
2. **Letters.** `A` is the current and `A_δ(r)` the scaled frame; `C` is a constant, the matrix C(n) of the frame
   lemma and the block (1−P)XP; `K` is a support bound, the correction operator and a compact energy set; `m` is
   πk′, a site index and the Weyl function; `Y` is the remainder operator and, in 9.7, D or D − B; `M` is the bound
   on the potential, a block length and (in 9.9) the operator XF_*(H) + L; `T` is time and the base map (9.3
   writes 𝒯 for it once, for this reason).
3. **9.3, the claim "Uniformly as diam I → 0, α(I) → 0".** Correct, but the proof uses that no phase has an
   eigenvalue, which is the standing hypothesis; say so in the sentence.

### Readability

The first eight sections read well: Section 3 isolates the one new input (ν = 0), Remark 8.2 explains the speed in
three ways, and the Fatou argument with h and 1 − h is clean. Two proposals.

- **Make 9.8 the theorem and the others corollaries.** Theorem 9.8 (moving phase, moving state, only the limit in
  the absolutely continuous subspace) implies 9.7 (constant sequences), and with pure absolutely continuous
  spectrum in I it implies 9.2 and 9.4 including uniformity. Its proof needs three lemmas that are now spread over
  9.2, 9.4 and 9.7: (A) at every phase the waves exist on a common set Z (Remling's theorem and minimality);
  (B) the block means D_L/L → m and B_L/L → 0 in L¹(K), uniformly in the phase; (C) convergence in measure of the
  kernels at moving heights (the fourth-root device, which supersedes the L^{1/2} estimate of 9.2 and the
  direction argument for B_ω). Stated once for lattice and continuum, this would replace about eight pages by
  four, and no proof would be a list of changes.
- **9.1 and 9.9 are the same proof** (band data, growth of ∂_E φ, a bounded polynomial primitive, the correction,
  sharpness). The continuum proof is the cleaner one (Dubrovin angles in place of the theta-function bound). A
  common statement: "X + K acts on the waves as −iv∂_E up to a scalar" and then two short computations.

### Extensions and gaps

1. **One theorem for ergodic canonical systems.** Theorems 1.1, 7.1 and 8.1 here, Theorem VII.4.3 (odd order,
   velocity = minus the flux eigenvalues relative to the spatial mean), and the block Jacobi draft
   notes/strip-velocity.md are different theorems whose proofs follow one plan (see the correction in the last
   section, "Larger pieces of work", item 1): boundary values of the Weyl solutions on the set where
   exponents vanish, an invariant form (Wronskian, Lagrange form B), an averaging lemma for the frame
   coefficients, the vanishing of the off-diagonal means, Plancherel in time, Fatou. A single statement for an
   ergodic first-order system 𝒥u′ = (zW(x) + V(x))u with W ≥ 0 might cover their common part (not proved): on the
   absolutely continuous subspace, position over time converges to the operator whose eigenvalues at energy E are
   the eigenvalues of the flux form 𝒥 relative to the mean of W on the Weyl solutions. This is the "higher
   machinery" version; it would also give Dirac (Zakharov–Shabat) operators and CMV matrices at once. The
   off-diagonal means are the only step whose proof changes with the multiplicity (compare Theorem 3.5 here with
   VII.4.1).
2. **Quantum walks and CMV matrices.** Kotani theory exists for ergodic CMV matrices (Simon's OPUC book, Part 2,
   to read), and a one-dimensional quantum walk with ergodic coins is a CMV matrix. The discrete-time version of
   Theorem 1.1 (X_n/n → 𝒱 with speed the reciprocal density of the rotation number) should hold with the same
   proof, the resolvent being replaced by (U − e^{iθ}(1−δ))^{−1}. Literature to read first: Damanik, Fillman and
   Ong on spreading of quantum walks; Asch, Bourget and Joye.
3. **Moments.** (i) gives convergence in distribution of X/t and (iii) the second moment. On the lattice
   ‖X^n U_t f‖ ≤ C_n(1+|t|)^n for f ∈ D(X^n) by induction on commutators, so all moments
   ⟨|X|^p⟩/t^p → ∫|v|^p dμ_f follow for p < n by uniform integrability. One sentence would record it; the transport
   literature states results in this form.
4. **Between o(1) and O(1/t).** 9.1 and 9.9 give the rate 1/t for finitely many gaps, 9.3 and 9.10 exclude it for
   infinitely many. The proof of 9.3 is quantitative: for every piece I with separation Δ(I),
   the mean of ‖Y(t)‖ over a window of length T ≥ 8/Δ(I) is at least ½√b(I). So the growth of ‖Y(t)‖ is bounded
   below by sup{α(I)^{−1}: Δ(I) ≥ 8/t}, in terms of gap lengths and band masses. An upper bound of the same form
   (Y(t) = O(log t) for exponentially small gaps, say, by summing the finite-gap corrections K over a
   multiscale decomposition) would make this sharp. Open, and a natural next theorem.
5. **The bounded correction as a coboundary.** A = 𝒱 + i[J, K] says that the current is cohomologous to its
   average under the Heisenberg flow. For the almost Mathieu operator in the reducible regime the candidate K is
   the conjugate of the free correction under the reducing transformation, bounded on each spectral piece but not
   uniformly. This connects item 4 with the decay of gaps (dry Ten Martini, Avila–You–Zhou, to read).
6. **Singular spectrum has zero velocity?** The theorems describe the absolutely continuous subspace. The
   complementary statement, U_t^* h(X/t) U_t f → h(0) f on the singular subspace in the time-averaged sense,
   is true for point spectrum (RAGE) and false in general for singular continuous spectrum (quasi-ballistic
   motion, Last 1996). Under Kotani's assumptions (γ > 0 almost everywhere off Z) is there an upper bound on the
   speed on the singular subspace? Open; Damanik–Tcheremchantsev bounds transport by transfer matrix growth.
7. **Remaining open points recorded in the note** (Eliasson threshold, priority) are literature questions, not gaps.

### Order n

The order-three and odd-order counterparts are already in the suite: Theorem VII.4.3 (velocity by flux
eigenvalues), II.2.7–2.10 (i[H, M] = F_η(H, Q) for commuting pairs: the counterpart of 9.1 and 9.9, with the
remark there that for order three the correction exists for every periodic coefficient), VII.4.4–4.8. What is not
there: the every-phase theorems 9.2, 9.4, 9.7, 9.8 for order three. Lemma (A) above needs Remling's theorem for
third-order operators, which is not available (Part IV lists "reflectionless limits in the sense of Remling" as
open). The one-channel case (multiplicity one, Paper VIII and I.5.2–5.4) is the place to try: there the
"reflectionless" statement is empty and the wave is unique up to a phase.

### Other proofs

- **Theorem 3.5 (ν = 0)** is also Avila, Last and Simon (credited). In the periodic case Remark 8.2(iii) gives a
  two-line proof by ∂_E. For almost every phase a third proof: the skew product (ω, ζ) ↦ (Tω, c(ω)ζ) of Lemma 3.2
  is either ergodic (then ν = 0 by Birkhoff, since ∫ζ dζ = 0) or c is a measurable coboundary of a root of unity
  times an eigenvalue; the note's growth argument excludes the second case with nonzero mean. This is the
  structure of the present proof, but saying it in these words (Anzai's dichotomy) would tell an ergodic theorist
  at once what is being shown.
- **Individual times.** The step from Laplace averages to each time uses the Lipschitz bound and the kernels p^j.
  It is elementary and self-contained; a citation of a Tauberian theorem would not be shorter.
- **Theorem 6.1 through the noncommutative Brillouin zone.** For almost every phase the current–current
  correlation measure of Schulz-Baldes and Bellissard (cited in 9.3) describes the time-averaged second moment.
  The note's result is stronger (strong limit, each phase in a full-measure set), but the identity
  E‖𝒱P_ac δ₀‖² = π^{−2}∫_Z dE/k′ could be derived in two lines from τ and the representation, which would be a
  useful cross-check for a reader from that school.

### Bridges

1. **Rotation number.** With α = πk (Johnson and Moser's rotation number), v = dE/dα: the speed is the group
   velocity with the rotation number as quasimomentum, and the gap labelling theorem says where α is locally
   constant. Remark 8.2 has this in substance; the words "rotation number" do not occur in the note.
2. **Asymptotic velocity in N-body scattering.** The operator 𝒱 is the counterpart of the asymptotic velocity
   P^± = s-lim e^{itH}(x/t)e^{−itH} of Sigal–Soffer and Dereziński (to read), with Mourre theory replaced by
   Kotani theory. The statement "𝒱 commutes with H and has trivial kernel on the absolutely continuous subspace"
   is asymptotic completeness in that language.
3. **Noncommutative geometry of the hull.** τ is the trace per unit volume, i[X, ·] the derivation, and
   ‖[X, P_I]‖_{2,τ} the Sobolev norm of a spectral projection. The inequality ‖[X, P_I]‖²_{2,τ} ≥ b(I) τ(P_I) of
   9.3 is an uncertainty principle: a spectral projection onto a set of small density of states has a large
   derivative. Is there a sharp constant, and a version with the density of states of I in place of the
   supremum α(I)?
4. **Hardy spaces on Parreau–Widom domains.** For homogeneous spectra (Sodin–Yuditskii) the reflectionless
   operators are parametrized by characters, and functional models exist (to read). The correction K of 9.1 is
   a multiplier in the finite-gap model; the obstruction of 9.3 says that it leaves the bounded multipliers when
   there are infinitely many gaps. The remark after 9.2 already shows that homogeneity is not the dividing line
   for transport.
5. **Whitham and the KdV hierarchy.** 𝒱 = 2𝒫F_*(H)^{−1}: the velocity is the ratio of two differentials on the
   curve, dE/dp with dp = F_* dE/(2w). The zeros of F_* are the critical points of the quasimomentum. Parts II
   (2.7–2.10) and VI (9.1, 9.9) could share one paragraph saying this for every commuting pair.

## Part VII. Operators of odd order (`bsq_7_odd_order.tex`)

Numbering used here: 2.1 Lemma (Lagrange form), 2.2 high energy, 2.3 trace formulas, 2.4 absolutely continuous
spectrum, 2.5 quasi-periodic perturbations, 2.6 regular arcs; 3.1–3.9 exponents and multiplicity (3.7 the
subharmonic lemma, 3.8 multiplicity n − 2r, 3.9 the zero exponent space); 4.1 mean and flux, 4.2 Green profile,
4.3 velocity, 4.4 periodic fibres, 4.5–4.6 quasi-periodic corrections, 4.7 one-sided propagation, 4.8 channel
beats; 5.1–5.2 slopes and speeds.

### Verdict

No error found. Read in full, every proof. One step rests on a reading of another paper that I could not repeat:
the bound (realcost) in the proof of 2.5 is extracted from the proof of Theorem 1.4 of Wang, Xu, You and Zhou,
page by page. The KAM iteration at the end of the proof of 4.8 ("Multiplicity near zero") is written as a
sketch; its structure is standard and I found nothing wrong, but only an expert reading or a citation can
certify it.

Recomputed (script `vii_consts.py` in the scratchpad, sympy and floating point; not added to the repository):

- 2.2: T₃ = 2.70304, C₃ = 4.44405; C₅ = 30.6591; C₇ = 307.1275. The five leading minors of L for n = 5 are
  27/5, 74528/625, 3836/3125, 9604/46875, 76839/390625, as stated, and 4(1/b₁ + 1/b₂) = 0.99735 < 1. For n = 7, 9
  the quantity S₂ + max(S₁, 1/σ)² is 6.8631 and 8.3359 (stated bounds 6.87, 8.36). Σ d_j^{−2} =
  (n² − 1) sin²(π/n)/12 and Σ d_j^{−1} ≤ log cot(π/4n) hold numerically for n up to 21.
- 3.7: ∫K(t, η) dt = 4π + 2π = 6π; ∫|½ log((t² + a²)/(t² + b²))| dt = π|a − b|.
- 3.8 and 3.9: T_j(conj λ) = T_{n−j}(λ); tr(𝒦B) = p₊ − n/2.
- 4.3: the interpolation exponent 1/(2n); boundedness of (x^{n−1} − 1)/(x^n − 1) on ℝ for odd n.
- 4.4: the limit p_j^{n−r}|K_{j+h,j}| = (n − 1 − r)|b̂_r(h)|/(2πnh).
- 4.7: max over real k of Im(k − is)^n is s^n/sin^{n−1}(π/(n − 1)), and the Legendre transform gives the stated
  Δ(v); for n = 3 it is 2((m − v)/3)^{3/2}, which is Theorem I.5.7.
- 4.8: P′(a) = β(β + π), P′(b) = −βπ, P′(e) = π(π + β), distinct and nonzero; ω_l − π = ½ω_{(2l₁−1, 2l₂)} ≠ 0.
- 5.2: the disk-mean kernel K(t) = log(1/t) − (1 − t²)/2 and ∫_{−1}^{1} K(|u|) du = 4/3.

### Issues

None affects a statement. For the text:

1. **Superseded material in Section 3.** The paper says of Proposition 3.6 (the conditional argument through a
   monotone window quantity) that it "can be skipped", and the page after it describes a monotonicity "which we
   expected at first" and does not hold. Theorem 3.8 needs only 3.4, 3.5(i) and 3.7. Under the concise-papers
   rule, 3.5(ii)–(iv), 3.6 and the discussion after it (about two pages) belong in notes/draft-history.md, with
   one sentence left behind: the window eigenvalues are not individually monotone (free i∂⁵).
2. **Theorem 3.2(ii)–(iii) is now a consequence** of 3.8 with 4.1 (for r = 0, Z is everything, and 4.1 gives
   V = U with B definite). The Kotani-style proof is the one experts will recognize, so keeping it is defensible;
   but then say in one line that 3.8 and 4.1 give a second proof.
3. **The sentence in the introduction** "The search of the literature for this paper is not complete, and no
   result here should be taken as new before it is finished" stands in Parts I–V, VII and VIII in the same
   words, so it is a deliberate caveat of the series and not a slip. It is still a remark of the kind RD asked
   (19 December) to keep out of the main text, and the Acknowledgments carry the same caveat. One decision for
   RD covers all seven papers.
4. **The absence of zeros in 2.2** (n = 5 by an explicit quadratic form, n ≥ 7 by a sup-norm argument) is a page
   of explicit numbers inside the proof of the main high-energy theorem. A separate lemma, with the numbers in
   a table, would let the reader skip it.
5. **Letters.** This is the paper with the most overloading. `D`: diag(ζ^b), −i∂, the matrix of Lemma 3.3, J_z
   in 2.6, the quotient D_N, the determinant D_N in 5.2, the radical block in 5.1, D_j(R) in 2.3. `K`: 𝒦, the
   position correction, two kernels K(t, η) and K(t). `T`: T_n, T(λ), T_j, the formal series, the flow T_x, a time,
   the synthesis map. `M`: the coefficient bound, the mean matrix, the operator of 2.6, the graph matrix in 3.5,
   M(E). `P`: projector, probability, the cubic P(k), P_I. `b_j`: flux eigenvalues in Section 4, but
   coefficients b_j(x) in 2.5 and 4.4 and a phase b(θ, E) in 4.5. `Q` is the commuting operator in 2.6 and the
   position from 4.3 on (the velocity note writes X, Parts I and II write x).
   Proposal: a notation list after the introduction; position X throughout the series; coefficients h_j
   everywhere; flux eigenvalues b_j only.

### Readability

Sections 2 and 3 follow the order-three papers closely and are readable with those at hand. Section 4.1 is the
heart of the paper and its hardest proof ("Discarding the other directions", the quotient D_N); the remark after
it that explains why one cannot restrict the equation to Z is exactly what a reader needs, and should come
before the proof. Theorems 4.5–4.8 are a second paper in spirit (quasi-periodic order three); with VIII already
split off, moving 4.4–4.8 there, or to their own paper with II.2.7–2.10, would leave VII as "multiplicity,
flux, velocity" at about thirty pages.

### Extensions and gaps

1. **Nonnegative current forces one channel (new, two lines).** In the ergodic setting let σ_n i[H, Q] ≥ 0 as a
   form (for n = 3: −3∂² − q₁ ≥ 0). By 4.3, ⟨f, 𝒱f⟩ = lim t^{−1}∫₀ᵗ⟨U_s f, A U_s f⟩ ds has one sign on D(𝒱), so all
   −b_j have that sign. By 4.1 the numbers of positive and negative b_j are p₊ − r and p₋ − r. Hence
   min(p₊, p₋) = r, that is r = k: for almost every energy all exponents but the middle one are nonzero, and the
   absolutely continuous spectrum is simple. For n = 3 this follows from Theorem I.5.4 and Part III; for n ≥ 5 it
   is not in the suite (searched VII and VIII). It is the ergodic odd-order form of the result noted in the
   section on Part II. Question: does the same hold for all bounded coefficients in every odd order, as
   I.5.4 does for n = 3? Theorem 4.7 gives pure absolutely continuous spectrum when m(0) > 0 but says nothing
   about multiplicity or about m(0) = 0.
2. **Theorem 2.4 for Hamiltonian systems of signature (p, q).** The proof uses only: an indefinite conserved
   form, two maximal definite Weyl spaces depending analytically on λ, and a rank formula. For a first-order
   system 𝒥u′ = (λW + V)u with 𝒥 of signature (p, q) and W ≥ 0 it gives multiplicity at least |p − q| for
   all bounded coefficients. Ludwig, Schulz-Baldes and Stolz state the corresponding fact for U(N, M) Dirac
   operators without proof (CLAUDE.md records this). Writing 2.4 at that generality would supply the proof and
   make the "protected channel" a theorem about a class, not about scalar operators of odd order.
3. **σ_r = 2π dρ_ac/dE in general.** 5.1 and 5.2 leave a gap only when the singular part is neither absent nor
   exponentially localized. See Bridge 4 for a possible approach.
4. **4.5–4.6 in every odd order.** The single channel at high energy exists for every odd n (2.2), the wave is
   c·exp(i∫b), and the cohomological equation α·∇h = b − k is the same. The arithmetic criteria should carry
   over on the tails with (n − 1)/n in place of 2/3.
5. **The joint measure at singular points (2.6).** At a real node with two real branches, is the density
   smooth on each branch up to the node? At a cusp? Theorem II.2.8 puts the eigenvalues there; the local form of
   the absolutely continuous part is open.
6. **Missing odd-order counterparts** of results in Parts I, IV, V: the sharp multiplicity threshold I.4.8; the
   theorems I.5.2–5.6 for sign conditions without ergodicity (item 1); prescribed embedded eigenvalues (IV.2.4:
   an eigenvalue costs two real conditions in every odd order, see the section on Part IV); complex double
   commutation (V.3.1: the seed space has dimension k + 1 for one sign of k); the local Borg–Marchenko theorem,
   which is also what determinism on {r = 0} needs.
7. **The integrated trace formulas for n ≥ 7 and variable coefficients** remain as recorded in CLAUDE.md.

### Other proofs

- **3.8 as a theorem about cocycles.** The proof uses a cocycle that is holomorphic in λ, preserves a form of
  signature (p₊, p₋) on the real axis and contracts or expands it monotonically off the axis. That is a
  monotonic cocycle in the sense of Avila and Krikorian (to read), with values in U(p, q). Stated in that
  language, 3.4, 3.5(i), 3.7 and 3.8 would give the Kotani–Simon strip theorem, the block Jacobi theorem of
  Oliveira and Carvalho and the Dirac theorem of Sadel and Schulz-Baldes by one argument, without the
  monotonicity of Im M_±/ε, which is what Lemma 3.7 replaces. This is the most reusable idea in the paper.
- **2.4(i)** is Fatou's theorem for a holomorphic map from the half plane into the matrix ball
  {Z: ‖Z‖ < 1} of size p₋ × p₊ (the bounded symmetric domain of type I). The multiplicity n − dim V₀ − dim U₀
  measures how far the two boundary points are from the Shilov boundary. Saying so costs two lines and tells
  a reader from several complex variables or from Potapov's J-theory what the objects are.
- **4.3** and Theorem 6.1 of the velocity note share the dynamical half of the proof (exponential averages, individual
  times, position cutoff). The inputs and the conclusions differ; see the correction in the last section.
- **4.8, multiplicity near zero.** A citation of a positive-measure reducibility theorem for small analytic
  quasi-periodic systems in a compact-type Lie algebra with a parameter (Eliasson; Krikorian; to read which
  statement fits u(2,1) with elliptic constant part) would replace forty lines of sketch.

### Bridges

1. **Krein spaces and U(p, q).** The jets with the form B are a Krein space of signature (k + 1, k); N_± are
   maximal definite subspaces; Lemma 3.5(i) is a dominated splitting for Im λ > 0 and Z is the central bundle of
   a partially hyperbolic cocycle (Ge, Jitomirskaya and You are cited for the discrete case).
2. **An index.** The minimal operator on a half line has deficiency indices (p₊, p₋), so it is a symmetric
   operator of index ±1 with no self-adjoint extension, and Theorem 2.4 says that the absolutely continuous
   multiplicity on the line is at least the absolute value of that index. For the symbol kⁿ this is the
   spectral flow of the family of fibres. The analogy with edge channels made after 2.4 can be made precise in
   this form: bulk–edge statements of Kellendonk, Richter and Schulz-Baldes type (to read) equate a number of
   protected channels with an index.
3. **The Kaup–Kupershmidt and Sawada–Kotera hierarchies.** L₃ with q₀ = 0 is the Lax operator of the
   Kaup–Kupershmidt equation (Part V says so once), and fifth-order flows are the first nontrivial ones there.
   The order-three results at p = 0 (III.3.2–3.3, VII's zero-energy check, 4.8, whose examples have
   p = −d/u³ and q₁ built from one function u) are statements about that spectral problem. Kaup's 1980 paper on
   the cubic eigenvalue problem (to read) is the place to compare.
4. **Evans functions and a family of densities of states.** In 5.2 the determinants D_N(z), with n − r boundary
   rows at 0 and r at N, are Evans-type functions of a boundary value problem on [0, N] that is not
   self-adjoint, and the proof shows that their zeros have limiting density at least that of the localized
   states. More generally (2π)^{−1}ΔT_j is the limiting density of zeros of the determinant with j conditions at
   one end and n − j at the other: n + 1 "densities of states", of which j = p_± is the real one (the Thouless
   formula). Identifying the zeros of D_N near the axis with the singular spectrum of H would give
   σ_r = 2π dρ_ac/dE (item 3 above). The literature on Lyapunov exponents and zeros for non-self-adjoint random
   operators (Goldsheid and Khoruzhenko, to read) uses the same mechanism.
5. **Higher-order dispersive equations.** For symbol kⁿ + mk Theorem 4.7 is the sharp exponential one-sided
   decay of the Airy-type fundamental solution of order n; for variable coefficients it is a Kato-smoothing
   statement in exponentially weighted spaces (Kato 1983 for KdV, to compare). The constant Δ(v) is the
   steepest-descent exponent, and the proof of sharpness is that computation.

### Addendum, 26 December: Theorems VII.2.7–2.9 (added by Codex after this section was written)

Codex turned Extension 1 of the section on Part V into three theorems of Part VII, Section 2. I read the three
proofs once each. **No error found.**

- **2.7 (oddcommute).** The transformation U g = g − b∫ₓ^e f̄g at the end e where the solutions form a space of
  dimension k + 1 keeps all mixed derivatives ∂ₓ^r∂_y^s G(x_i, x_j, z) below the prescribed orders d_j, Σd_j ≤ k.
  Recomputed: τ = −B(f, f)/(2ν) from I(Hg) = λ̄Ig − iB(g, f); the isometry identity and both boundary terms;
  the inverse (Ig = τ∫ b̄v by differentiation); that the only tail of Ug is a multiple of b, which is square
  integrable by (1/τ)′ = |b|²; PU − UH = (λ̄b − Pb)I and Pb = λ̄b from Uf = 0; the coefficient
  h♯_{n−2} = h_{n−2} − in(bf̄)′ from orders n − 1 and n − 2; the domain argument (UHU⁻¹ ⊂ P closed, P symmetric on
  tests because U⁻¹ maps tests into the domain); B(f, f)(x₀) = (−1)^k|f^{(k)}|² at a zero of order k and hence
  the value 2in(−1)^k C(2k, k)ν; the end rule against the roots of α⁵ = 1; and the case n = 3, which gives
  q₁,ₓ♯(x₀) = q₁,ₓ(x₀) − 12ν as in Theorem V.3.1.
- **2.8 (oddextra).** A seed vanishing at k + 1 distinct points exists at energies λ = iσrⁿ with r near the
  zeros of one sine. Recomputed: there are k + 1 roots of αⁿ = σ in the left half-plane, in conjugate pairs,
  preceded by −1 for even k; the weighted bounds for the forward and backward kernels (1 and O(1/Re r)); the
  reduction of the determinant to blocks by the rearrangement inequality; the pair block 2i sin(b_j r);
  the choice of radius (forbidden length at most (k + 1)K/R against (2k + 2)K/R available); both uses of
  Rouché's theorem. Theorem 2.7 applies to the seed although Σd_j = k + 1, because point evaluations are
  continuous on W^{k,2}.
- **2.9 (oddcount).** The number of admissible r in a strip is ST/π + O(1), and zero if no conjugate pair is
  split between two sites. Recomputed: the frequencies of the leading exponential sum lie in [−S, S]; the
  extreme coefficients are products of Vandermonde determinants; the argument count 2ST on the two horizontal
  edges; the example in order five; that S > 0 forces every run to have length at most k, so the evaluations
  are continuous on W^{k,2}. The uniform vertical cuts (a compactness argument for translates of an exponential
  sum) were read, not rederived.

The four scripts `check_odd_commutation.py`, `check_odd_sites.py`, `check_odd_confluent.py` and
`check_schr_reflection.py` pass. They test identities and samples, not the domain argument or the contours,
as their status notes say. Priority was not examined.

## Paper VIII. One channel at third order (`bsq_8_one_channel.tex`)

Numbering: 2.1 density and speed, 2.2 the ergodic family with an extra density, 2.3 its exponent; 3.1 the
averaged singular measure, 3.2 discontinuities, 3.3 the exponents off the axis; 4.1 close eigenstates,
4.2 limit-periodic example, 4.3 unitary equivalence, 4.4 two frequencies.

### Verdict

No error found. Read in full: 2.1–2.3, 3.1–3.3, 4.1–4.3. Read for structure, with the arithmetic checked but the
induction not reconstructed: the multiscale construction of 4.4 (bounds (C), the window estimate, scales and
cuts, simultaneous matching, smoothness of the limiting controls).

Recomputed by hand:

- 2.2: 2v_j ≥ √3; ‖lα‖ ≥ 1/(√5 l + ½) ≥ 1/(3l) for the golden rotation; the charging of pairs to the changed
  endpoint farthest from the cut and the bound ∏(1 + e^{√3L − η|d|}).
- 2.3: the Poisson mean of log|k − u| is log max(|z − u|, |conj z − u|); log 36 + ∫₀^∞ min(1, 2Be^{−s}) ds = log(72eB).
- 3.1: Σ log r_{ij}^{−1} ≤ 4D(log 15 + 3M), so η > 0 under √3L > 8(log 36 + 3M). The dimension-zero example
  (ℓ_n = 2^{−2n(n+1)}, M ≤ Σ 2^{−n}·4(n+1) log 2).
- 3.2: p_n(x_n) = m_n(1 + log(1/h_n)) = 1 + m_n.
- 3.3: ∏_{a³=z} A(a, t) = 1; log(|κ − b|/|κ − conj b|) = log|t − E| − (3/2) log(r² + ra + a²); the weight
  2 Im κ/|k − κ|² ≤ 4/√3; the slope −W(k)/(3k²).
- 4.2: for the uniform law M = 1 + log 2, and √3·160 = 277.1 > 8(log 36 + 16M) = 245.4.
- 4.4: L₃f = 0 for q₁ = −2g′ − g², f′/f = g; N₀ = 72, N₁ = 1292, 17 < N_{m+1}/N_m < 19;
  ‖N_mα − ½‖ = φ^{−j}/2 < 0.2/N_m with j = 6m + 12 (F_{j−1} is odd); 1/N_{m+1} + β_m < 1/(12N_m);
  1/(3N_m) > β_{m−1}; the tail exponent 0.04·19 − 2.02 < −1.

### Issues

1. **4.4 is ten pages of estimates with fixed numerical constants** (1.98L, 1.99L, 2.02L, .999 < κ < 1.001,
   10^{−4}, 1/20, e^{−1.8Ln}). I found no inconsistency among them, but nobody will check this by reading. The
   theorem is the one result of the suite whose proof I would call unverified by this review. Proposal: a
   finite-scale numerical experiment (two or three levels, modest L) that exhibits the matched states, and a
   statement of the induction as a lemma with named constants (rate λ, loss per level, separation) so that the
   dependencies are visible.
2. **Letters.** `M` is sup P_μ (3.1), the Gram matrix (2.2), the mismatch M_N (4.4) and a level (4.4); `L` is the
   cell length and (4.4) the buffer length; `B` is ‖w‖_∞, the Lagrange form, e^{−2v₁(x−L)} (4.1) and the
   normalized cell matrix (4.4); `A` is the ratio A(a, t), e^{−2v₀x}, the core transfer and A_{m,r}; `F_j` are
   Fibonacci numbers and F_P a map; `D` is the cell period in 4.4 and a block size in 2.2; `Q` is a quantile and
   a product; `R`, `P`, `S`, `h`, `a`, `b`, `r`, `s`, `t` each have two or three meanings.
3. **3.1 says "if and only if"** for measures on [1, 2] "up to scale". The scale is part of the statement in an
   essential way (see Extension 1); the abstract says "up to scale" and is accurate.

### Readability

Sections 2 and 3 are the most readable new mathematics in the series: one construction (a gas of cubic solitons
with norming constants that compensate the displacement), one estimate (changes relative to a reference
configuration), and then exact formulas. The statistical-mechanics language (occupation numbers s_j, weights,
expectation) is used but not named; one sentence saying that Z is the partition function of a lattice gas with
pair interaction log r_{ij} and field 2v_j(x − jL) would orient the reader, and the estimate is then a Peierls
argument. Section 4.4 is the opposite (Issue 1).

### Extensions and gaps

1. **The largest density, and the condensate.** 3.1 realizes μ/L for L above an explicit bound; necessity only
   says M < ∞. What is the supremum of the admissible 1/L for a given μ? Two necessary conditions are visible:
   γ ≥ 0 in the formula of 2.3, and W(k) ≥ 0 in 3.3 (the moving channel cannot have negative density). At
   W(k) = 0 the reciprocal speed vanishes. In the kinetic theory of soliton gases the corresponding limit is the
   soliton condensate (El; Congy, El, Roberti and Tovbis; to read). Is the bound sharp, and what is the operator
   at the critical density? This is the natural next question and it is a finite computation for uniform μ.
2. **Other supports.** Scaling and translation move [1, 2] to any compact interval. A measure whose support
   contains 0 in the scaled picture (energies where Im κ → 0) is not covered: the solitons there do not decay.
   Characterize all averaged singular measures on ℝ.
3. **Which pairs (ρ, 1/v) occur?** In these families the speed is determined by μ and L. For general ergodic
   coefficients VIII.2.1 gives one identity. An inverse theorem in the sense of Hur and Remling (cited after
   3.1) would say which densities of states occur.
4. **4.1 in every odd order and its Schrödinger ancestor.** The proof uses only that B has one positive square:
   two eigenfunctions cancel it. With min(p₊, p₋) = k squares of the minority sign, k + 1 orthonormal
   eigenfunctions with energies within δ have total mass at most k + Cδe^{CR} on an interval of length R; in
   particular eigenvalues have multiplicity at most k. For Schrödinger operators the corresponding statement
   is the universal lower bound on eigenvalue splittings of Kirsch and Simon (1985, to read and cite if it is
   what I remember): 4.1 is its third-order form.
5. **Analytic sampling in 4.4** and the remaining spectral measures are open, as the paper says.
6. **Dynamics in these examples.** By 4.3, H is unitarily equivalent to i∂³ ⊕ diag(E_j). The wave operator is
   explicit (Ψ), so the asymptotic velocity v = 3k²/W(k) > 3k² can be read as a time advance: each localized
   state shifts the wave forward by −∂_E arg A. A two-line remark would connect 3.3 with the velocity theorem
   VII.4.3 and with the collision-rate formula of soliton gases (the references BD24, Do26 are already cited).

### Order n

The soliton formulas need the n-soliton solutions of the corresponding hierarchy on the free background
(Gelfand–Dickey for order n). The Cauchy matrix structure (M_{ij} = δ_{ij}/c_i + i e_i conj(e_j)/(k_i − conj k_j))
and the expansion of Z do not depend on n = 3; what changes is the number of roots a with aⁿ = z and hence the
number of exponents g(a) in 3.3. With r < k the localized states could sit in spectrum of multiplicity
n − 2r > 1. Nothing here is attempted in the suite; it would be a clean way to produce examples for every value
of r in Theorem VII.3.8.

### Other proofs

- **2.2, the measure identity (gasmeasure)** by residues is the quickest route. The same identity is the
  completeness relation of the Darboux-transformed eigenfunctions, which 4.3 proves separately by insertion of
  one state at a time; 4.3 could be derived from (gasmeasure) polarized, or (gasmeasure) from 4.3.
- **3.3** computes exponents from an explicit bounded frame. It is also a direct verification of the Thouless
  formula and of VII.(normalsum) in an example; the paper says so.
- **4.4.** A softer route to "localized states dense in an interval at every phase for some smooth
  quasi-periodic coefficients" would be a Baire-category or anti-resonance argument over the sampling function
  (generic smooth sampling), which gives existence without constants. It would lose the explicit labels s·t_j
  and the lower bound on ρ. Worth a paragraph of thought before investing in a verification of the present proof.

### Bridges

1. **Soliton gases and generalized hydrodynamics** (cited). The new feature against the KdV literature is that
   the solitons are embedded in the continuous spectrum of the Lax operator, so the "gas" and the "radiation"
   occupy the same energies; 2.2 and 3.3 separate them by exact formulas.
2. **Lattice gases.** Z is a grand partition function with a logarithmic pair interaction (a one-dimensional
   log gas on the index lattice with an external linear field). The localization bound is the statement that
   the interface between occupied and empty sites is sharp.
3. **Potential theory.** The admissibility condition sup P_μ < ∞ is boundedness of the logarithmic potential,
   weaker than any Hölder condition on μ and stronger than finite energy. The same condition appears for
   densities of states of Jacobi matrices (Hur and Remling, cited) and, through the Thouless formula, in the
   log-Hölder continuity of Craig and Simon. Capacity-zero supports are excluded; dimension-zero supports are
   allowed (the example after 3.1).
4. **Baire-one functions.** 3.2 characterizes the discontinuity sets of the exponent as the F_σ sets of first
   category, which is the classical description of discontinuity sets of semicontinuous functions; the content
   is that every such set occurs within this class of operators.
5. **Splitting of eigenvalues and tunnelling** (Extension 4).

---

## Paper 0R. Real curves, ovals and amoeba holes (`bsq_0r_real_curves.tex`)

Numbering used here: 3.1 real, 3.2 mcurves, 3.3 class, 3.4 conj, 3.5 torus, 3.6 count, 3.7 thetapeaks; 4.1 sstar,
4.2 patch, 4.3 hole, 4.4 ovalholes, 4.5 pentagon, 4.6 missingorders.

### Verdict

No error found. Read in full. The computer-assisted counterexample to preprint Conjecture 3 of Bernatska and
Skrypnyk (arXiv:2507.19179) was read as a description of a computation; the ball-arithmetic run was not repeated.

Recomputed by hand or by a short script:

- **3.1.** The zero count (an even number of zeros on each oval against degree 2g − 2).
- **3.4.** Positivity by Poisson summation, and the shift identity for theta under the change of basis.
- **3.6.** The isomorphisms Λ/(Λ⁺ + Λ⁻) → (1 ± c)Λ/2Λ^±, and the example from (80) of Bernatska and Skrypnyk
  (the columns (1,1,1), (1,0,1), (1,1,1) modulo two leave a quotient of order two).
- **3.7.** Δ_s L = 2π𝒵 − 2πD dA (the two terms of the quadratic form); the constants 3πD (disc of radius
  √(3/H)) and 2√3·D·T (disc swept along a segment); the genus-one value of D as the density of lattice points;
  the Borel–Cantelli exponents; the Fibonacci bounds in the golden-mean example.
- **4.1.** deg W ≤ 5n + 1 with leading coefficient 4 times that of S; the count ½(5n + 1 + n + 1) = 3n + 1; the
  orientation of the two banks of each slit; the argument changes 4π, 3π per root, −π per bank; 2n + 2 zeros
  against 6n + 2.
- **4.2.** Pick's formula for the triangle DCE; the sign identity (−1)^{1 + v₂d₁ + v₁d₂} for a primitive d.
- **4.3.** The inequality D(ia + jb) ≤ k(iD(a) + jD(b)) for the three choices of D; the counterexample with four
  directions of determinant two.
- **4.5.** The formulas for Im(p/u) and Re(p/u) on the unit torus (symbolically, script in the scratchpad), and
  the numerical inequalities for e = b = 1/16 (2.875 < 4; 0.75 < 1; 1.46 < 2; 0.747 > 1/2).
- **4.6.** The placement (rows 1 + 6i, 2 + 4i, 1 + 2i against m, 2n + 1, n); the ratios 2i + 1/3 to 2i + 2 and
  the separating ratio 2i + 13/6; the rectangle estimates (9/20 − 2e − 4be² > 0, ∂_u G > 0).

### Issues

1. *(Readability.)* The paragraph after Proposition 4.2 is one block of about forty lines that holds the
   literature comparison (Degtyarev, Itenberg and Kharlamov; Nisse), the numerical tests, a second proof of 4.2
   from 3.2, an explicit curve and a random search. Split it: second proof as a remark with the displayed
   curve; literature as one paragraph; the numerical tests to the Computations section.
2. *(Minor.)* "A random search over 10⁵ curves … finds at most two compact ovals for m = 5 and three for m = 8"
   stands next to a proved bound of 3 for m = 5 and 6 for m = 8, and next to explicit curves that attain them.
   As written it reads as evidence against sharpness. Either cut it or say that random curves are far from
   extremal.
3. *(Minor.)* Section 5 "Questions" has one item. Either fold it into the end of Section 3 or add the questions
   that the paper itself raises (see Extensions 1, 3, 4 below).
4. *(Minor.)* In 3.7 the letters D (the constant) and P (the period) collide with the divisor D(x) and the
   points P of Paper 0, and H is both the height and the matrix 2 Re τ of the preceding page.

### Readability

- Section 3 mixes three subjects: real solutions and M-curves (3.1–3.3), the conjectures of Bernatska and
  Skrypnyk (3.4–3.6), and peak statistics (3.7). Three subsections with one opening sentence each would be
  enough.
- 4.1 is the best proof in the paper and the hardest to follow without a picture. One figure of the graph of
  R = T/|S|^{3/2} over a component of {S < 0}, with the levels ±c₀ and the ovals marked, replaces half a page.
- The proof of 4.3 states three estimates and then proves them together. State them as a lemma ("neighbour
  terms dominate on B ≤ 2") before the theorem.
- 4.6 has five steps with clear titles; it reads well. Say at the start that Lemma 4.5 is the only place where
  specific numbers enter.

### Extensions and gaps

1. **Fewer monomials, fewer ovals.** 4.1 treats the vanishing of one coefficient. The critical-point count
   gives, for deg S = d ≤ 2n, at most ⌊½(3n + 2 + d + ⌊d/2⌋)⌋ compact ovals before the argument-principle step.
   Is this sharp for each d < 2n, or does a second step like the one in 4.1 lower it? At d = 0 the question is
   elementary (the ovals sit at local extrema of T with values between ±c₀|S|^{3/2}). The intermediate values
   are a clean finite question, and the method of 4.1 applies.
2. **Classification, not only the count.** R̂² = T²/(−S)³ is, up to an affine change, the reciprocal of the
   j-invariant of the trigonal curve: 1/j = 1 − R²/c₀². The proof of 4.1 is thus a degree count on the real
   dessin of j in the sense of Degtyarev, Itenberg and Kharlamov (cited for the framework). A proof in that
   language would give all real schemes with s_* = 0, not only the maximal number of ovals.
3. **Peak statistics on a real component** (the open question after 3.7). If the torus of real phases meets
   the theta divisor in a set of real codimension two, a Kac–Rice formula gives the two constants as an
   integral over that set of the Jacobian factor |∂θ/∂U₁|-type density; the exponents 1/H and 1/√H stay. If the
   real torus misses theta there is nothing to compute, and if it meets theta in codimension one the solution
   has real poles with positive probability. Deciding which case holds for each component of the real Jacobian
   of the curves of 3.2 is the same question as boundedness in 3.5.
4. **Which real tori miss theta.** For dividing real curves Vinnikov's work on self-adjoint determinantal
   representations (to read) identifies real tori in the Jacobian on which theta does not vanish; Dubrovin and
   Natanzon (cited) do it for M-curves. The Boussinesq flows span only a real two-plane, so a solution can be
   bounded although its real torus meets theta: Question 1 of the paper. A test case small enough to decide:
   genus two, m = 3, one oval.
5. **The count in 3.6.** The rank of 2 Re τ modulo two is Comessatti's invariant of the real structure (Gross
   and Harris, cited, have the count of components). Say in one sentence that 3.6 is this classical count read
   on two families of translates; the new content is the correction of the count in Conjecture 3 of the journal
   version of Bernatska and Skrypnyk.
6. **Amoeba holes beyond one missing point.** 4.6 omits points on one row. Can any set of interior points of
   the triangle be omitted with independently prescribed holes, at fixed signs? The pentagon gadget needs room
   3 × 3; a smaller gadget would extend the range k ≤ ⌈n/2⌉.

### Order n

- **3.1–3.3** hold for the curves of L_p of any order once Paper 0, Section 10 (row closure) supplies the
  solution: real smooth solutions on M-curves with the points on ovals is the theorem of Dubrovin and Natanzon
  for the Kadomtsev–Petviashvili equation, and the Gelfand–Dickey flows are its reductions. What is specific
  to order three here is the explicit family 3.2 by quadrature.
- **3.2 for y^p.** Harnack curves exist for every Newton polygon (Mikhalkin; Kenyon and Okounkov, to read), so
  curves with g + 1 ovals exist in the triangle (0,0), (m,0), (0,p). An explicit family in the normal form of
  the Burchnall–Chaundy curve of L_p, like 3.2, is not written anywhere that I know. Patchworking with the
  Harnack signs as in 4.2 gives it in a few lines.
- **4.1 for order p.** The coefficient s_* is the interior lattice point nearest the long edge. The analogue
  for the triangle of L_p: which single interior points can be omitted without losing an oval? Nisse's theorem
  (cited) says none for Harnack curves; 4.1 says the same for M-curves in one case. The method (critical points
  of a ratio of two coefficients) is special to trinomials in y, so order p needs the dessin or a tropical
  argument.
- **3.7** uses only that the solution is a second logarithmic derivative of theta along a line. It holds for
  every Gelfand–Dickey hierarchy and for the Korteweg–de Vries equation with the constant 3 replaced by the
  normalization of the potential (for u = −2∂²log θ the two constants are 2πD and 2√2·D·T).

### Other proofs

- **4.1** by the real dessin of j (Extension 2).
- **4.3.** The dominance region is Purbhoo's lopsidedness criterion (to read); the convexity estimates are the
  statement that near a unimodular vertex the amoeba of the star of v is a small perturbation of the amoeba
  of a sum of monomials with a strictly concave defining function. A proof through the Ronkin function of
  Passare and Rullgård (its gradient is the order, its Hessian the density of the Monge–Ampère measure) would
  give the monotonicity inequality in 4.6 at once and might shorten "orders that cannot occur".
- **3.7** is the Poincaré–Lelong formula for the theta line bundle with its translation-invariant metric: the
  expected zero current of a random translate is the curvature form. Said this way the mean count needs no
  local estimates, and the higher-dimensional version (expected pole divisor on a flow plane) is immediate.

### Bridges

1. **Real tropical geometry.** Viro's patchworking is the real tropical limit; the sign test of 4.3 is the
   condition that no edge at v is twisted, in the language of Brugallé, Itenberg, Mikhalkin and Shaw and of
   Renaudineau and Shaw (to read). Their bounds on Betti numbers near the tropical limit bear on Extension 1.
2. **Dimers.** Harnack curves are exactly the spectral curves of periodic dimer models (Kenyon, Okounkov and
   Sheffield, to read); holes of the amoeba are the gaseous phases. This matters for the discrete programme:
   for a periodic difference operator the two coordinates of the Bloch variety are a multiplier and an energy,
   and the amoeba has spectral meaning. For the differential operators of this paper the coordinates (z, y)
   are not multipliers, and the amoeba results are about the curve only. One sentence in the introduction
   should say so.
3. **Random zeros.** 3.7 belongs with the equidistribution of zeros of random sections (Shiffman and Zelditch,
   to read) and with the Kac–Rice formula; the Borel–Cantelli growth bound is the shrinking-target problem for
   a linear flow on a torus (Galatolo and Peterlongo, cited).
4. **Real Jacobians and determinantal representations** (Extension 4): the same real tori govern
   self-adjoint determinantal representations of the curve, which is the link to commuting nonselfadjoint
   operators already named under Part V.
5. **Fewnomials.** 4.1 is a bound on real topology from the support and signs, of the kind Khovanskii's
   theory and the bounds of Bihan and Sottile (to read) give in general with weaker constants.

---

## Side notes (discrete, isospectral, recovery)

Six research drafts outside the numbered series. Depth of reading is stated for each.

### Discrete notes 1–3 (`discrete_1_trigonal_green.tex`, `discrete_2_return_moments.tex`, `discrete_3_banded_return_germs.tex`)

**Verdict.** No error found.

- *Notes 1 and 2: read in full.* Recomputed: the jump formula G_n = −[adj(y − J)]₂₁/F_y from Ψ_{n+1} = T_nΨ_n + e₁;
  the genus counts (2g − 2 = −6 + 9 + 1 for period three; (dz/F_w) = (2N − 2)P₊ + (N − 3)P₋ for odd N; 3N − 6
  for even N); the counts 2, 20, 70, 924, 3432; the basis of L(3P₊ + 3P₋); the factorization
  F(λ, w) = (w − 1)(w² − (27λ + 185)w − 6) and the row sums 3, 6, 9 of the example; p = m₂ − m₁² = c₀ + c₁; the
  order count 54 − (N + 2) − 4 − 6 = 42 − N behind the bound 43; the consistency of "two germs from nine
  moments, ten is sharp" (note 2) with the product formula of note 3 at N = 3, r = 2.
- *Note 3: Sections 1–5 read in full, Sections 6–9 for structure.* Recomputed: 2g = n − r − h; the counts 40 and
  4,434,144; the ramification count R = n − d + b; K − 1 = 2g − 2 + 2R + C; the period-two counts (8 arrays, 4
  germs at r = 2; 18 and 3 at r = 3) against (h − 1)!·C(2g, g); the table 2, 27, 24, 50, 675, 735; 9 of 225
  at N = 3, r = 6. The three determinant evaluations of Section 6 (periods dividing the span, shorter spans,
  larger spans) and the limiting systems of Section 9 were followed as arguments, not recomputed. They rest on
  the scripts and on the prime-field certificates.

**Issues.**

1. *(Minor, citation.)* Note 3 cites the second note (Theorem 2.1) for the twenty operators and for "twelve of
   the twenty are positive". Both are Theorem 1.1 of the first note.
2. *(Minor, notation.)* Notes 1 and 2 write the coefficients b, c, d; note 3 writes a_{j,k} with b_j, c_j, a_j.
   In note 1 the letter a is the quadratic minor, the lowest shift of P, and (in note 2) a rate bound.
3. *(Readability.)* Note 3 has nine theorems in thirty pages. Section 6 would be readable after one worked case
   (N = r = 3: write the 12 × 12 matrix, show the blocks) placed before the general block structure. Sections
   7–9 (global counts) are a different subject from Sections 2–5 (what one germ determines, which sites help,
   stability) and could be a fourth note.

**Extensions and gaps.**

1. *Real and positive solutions* (open question 1 of note 3). In note 1 the twelve positive operators are the
   splits in which each cubic takes one of the two roots between the roots of a and two of the four below.
   That is an interlacing rule. Conjecture a rule of the same kind for general (N, r), test it on N = r = 3
   over the rationals, then prove it by the sign argument of note 1.
2. *The symmetric case.* For self-adjoint band matrices (shifts −r to r) the curve has an involution and the
   two halves D and E are exchanged by it. The count should drop from C(2g, g) to a power of two, as for
   Jacobi matrices. This is the statement that would sit next to the Toda literature.
3. *Half-line version.* A banded Hessenberg operator on the half-line is the recurrence operator of multiple
   orthogonal polynomials (Aptekarev, Kalyagin and Van Iseghem; Aptekarev, Kalyagin and Saff, to read). The
   Weyl function there is a vector of r Stieltjes functions, and the germ G₀ is its first entry. What the
   first entry alone determines is the half-line form of Theorem 1.1.
4. *Flows.* L = S + b + cS⁻¹ + dS⁻² is the Lax operator of a lattice of Bogoyavlensky type (to read). The
   twenty operators lie on one isospectral torus. Are they related by a group of translations, as the 2^g
   Jacobi matrices with one diagonal Green's function are by the sign changes?

**Order n.** Note 3 is already the general span r. What is missing is the general forward span (shifts −r to s
with s > 1), where the large end also branches.

**Bridges.**

1. *Non-Bloch band theory.* For a periodic band operator the amoeba of the Bloch polynomial has spectral
   meaning: its central hole governs the spectrum of the half-line and finite sections (Schmidt and Spitzer for
   Toeplitz matrices; the amoeba formulation of the non-Hermitian skin effect, to read). Theorem 0R.4.3 (which
   ovals bound holes) applies to Bloch polynomials. This connects the amoeba half of Paper 0R with the discrete
   programme, where today they are unrelated.
2. *Gauss map of the theta divisor* (cited: Abreu, Pacini and Pagani). C(2g, g) is the degree of the Gauss map
   for a nodal curve; the count of note 3 is an enumerative statement and its monodromy is the full symmetric
   group (Kadets, cited).
3. *Identifiability of Markov models.* Theorem 4.1 of note 1 is a statement about lumped Markov chains: an
   observer who sees every third site cannot identify the generator, and note 2 says how many short-time
   derivatives decide what can be decided.
4. *Dimers and cluster mutations* (open question 2 of note 3; George and Ramassamy, cited).

### Isospectral note (`isospectral_1_free_operator.tex`)

**Verdict.** No error found. Read in full; Lemma 4.1 (Schur complement bounds) and the last step of Theorem 6.1
(lifespan) for structure. Recomputed: κ = 1/(√3π²) and the radius 3/(8κ) = 3√3π²/8; the two endpoint bounds of
the contraction; conservation of ∫(3q² − p_x² + (8/3)p³) under the flow; the identity
⟨(p′² + q²)/3 − a′² + 2a³ + 2pa²⟩ = I/9 at a = −2p/3; I(p, 0) = t²(t − 4π²) for the example; τ > 0 for the
one-mode family and its value 2 + cos kx at ε = ½.

**Issues.** *(Minor.)* H, B, D, S, R each have two meanings (the lifespan proof says so for H). The abstract
promises "a nilpotent two by two matrix at every frequency"; say in Section 4 that this is the Schur
complement S_n and that nilpotency is the double zero of the discriminant.

**Extensions and gaps.**

1. *The line.* The finite determinants of Theorem 5.2 are the periodic counterparts of the embedded solitons
   of Part IV, Proposition 2.3 and Part V, Section 3: there an eigenvalue is inserted without changing the
   Weyl data at one point, here a mode is inserted without changing any multiplier. One paragraph should say
   so, and the soliton gas of Paper VIII is the natural infinite-mode limit to compare with Theorem 6.1.
2. *Which extra datum restores Borg's theorem.* Part V, Theorems 5.1–5.2 are Borg-type theorems. State next to
   Theorem 1.1 here exactly which of their hypotheses fails on 𝒩.
3. *Higher conserved integrals.* Theorem 5.1 reads one conserved integral from one multiplier. The same
   expansion gives every local conserved integral of the Boussinesq hierarchy, all of which vanish on 𝒩. This
   gives a sequence of explicit necessary conditions on p for a real completion (Question 2).
4. *Finite-gap base point* (Question 3). The method needs double points of the multiplier curve off the real
   axis. A finite-gap pair has all but finitely many of them, so the local theory should carry over with a
   finite-dimensional correction.

**Order n.** For i∂ⁿ with n odd the multipliers e^{ζωʲ} collide in pairs at infinitely many non-real energies,
exactly as for n = 3, and the Gelfand–Dickey flows supply the time directions. The construction of Section 3
(residue relations at pairs ζ_n, η_n with ζ_nⁿ = η_nⁿ) is the n-reduction of the KP soliton formula, so
Theorems 1.2 and 5.2 should hold with sign sequences replaced by a choice among pairs of sheets at each
frequency. Positivity of τ (the Gram block) is the step to check.

**Other proofs.** Theorem 1.1 is a Lyapunov–Perron fixed point: 𝒩 near zero is the union of the stable and
unstable manifolds, and of the mixed ones, of the origin for an ill-posed evolution. Said this way, Theorem 1.3
is the statement that every small solution with free multipliers lies on one of these manifolds.

**Bridges.** Homoclinic orbits and Bäcklund transformations at complex double points for the focusing
nonlinear Schrödinger and sine-Gordon equations (Ercolani, Forest and McLaughlin; Li and McLaughlin, to read):
the same mechanism, with the same cone of sign choices. Generalized Jacobians of curves with infinitely many
nodes (McKean, cited for the good equation).

### Recovery notes 1–2 (`recovery_1_spectral_curve.tex`, `recovery_2_finite_gap.tex`)

**Verdict.** No error found. Read in full. Recomputed: the diameter-chord argument for even order; the genus
(p/b − 1)(m − 1)/2; K = s + N²(2rD − s)/p in both parities; H₀, …, H₅ from the residue formula and the two
sharpness rows (both give h = (√5 − 3)/2); the exponent p² + 2p − 1 = 4g² + 8g + 2; the order count
pk² − k(l + 1) = −k; the index-to-exponent rule n ↦ t^{2g + 2n}. The exact rational examples (T₁₂ difference,
sign patterns) were not recomputed.

**Issues.** *(Minor.)* In note 2 the letter B is the operator and B₀ a constant, b a parameter and b_j
coefficients. The bound 34 of Theorem 3.1 at g = 2 stands next to the sharp value 28 of Theorem 1.1; say that
3.1 is not claimed sharp.

**Extensions and gaps.**

1. *The sharp exponent in genus g.* Known: 28 at g = 2 (16 in the symmetric family); bound 4g² + 8g + 2. A
   parameter count suggests the true value and the proof of Theorem 1.1 (a primitive as local parameter) is
   set up to give it.
2. *The same question for L₃.* How many coefficients of the diagonal Green's function of L₃ at one point
   determine S_m and T_m? Paper 0, Theorem 8.1 gives the coefficients as residues of fractional powers, and
   Proposition 3.1 of note 1 gives a finite bound. A sharp value for m = 4 would be the trigonal counterpart
   of Theorem 4.1.
3. *Lower bounds by Borsuk–Ulam* (note 2, Theorems 3.1 and 3.2) are topological and should extend to the
   trigonal sign choices of Part V, 2.7–2.10, where the present lower bounds are by explicit loops.

**Bridges.** Monodromy groups of polynomials (the dihedral case is Chebyshev; Ritt's theory and Müller's
classification, to read) decide which curves share long initial segments of the diagonal. Topological
complexity of inverse problems (Borsuk–Ulam, cited). RD's Galois question in
[three-sheets.md](three-sheets.md): Theorem 2.1 of note 1 says the diagonal generates the Galois closure.

---

## Across the papers: what to do, in order

### Result of the review

Sixteen documents were read: Papers 0 and 0R, Parts I–V, the velocity note VI, Part VII, Paper VIII and six side
notes. **No error was found in any proof.** One sentence of the main text was wrong (Part V, on Schrödinger
operators) and one statement in this note was wrong (my inference from it); both are corrected. One closable
gap was found (Paper 0, residues in every order) and is closed. One new short result came out of the reading
(Part VII: nonnegative current forces one channel in every odd order).

### What this review did not verify

Update, 26 December, after #168: VIII.4.4 is verified through the new Lemma VIII.4.5. The main certified
computations were rerun and pass (list in #168). The remaining items were sent to Codex.

- **Paper VIII, Theorem 4.4** (two smooth frequencies, localized states dense in an interval at every phase):
  read for structure, arithmetic checked, the multiscale induction not verified. It is the one result in the
  series that I would not sign after this reading. A finite-scale numerical experiment and an induction lemma
  with named constants would change that.
- Velocity note VI, Theorems 9.7 and 9.8: structure and the new steps only.
- Part VII: the extraction from Wang, Xu, You and Zhou in 2.5, and the reducibility sketch at the end of 4.8.
- Discrete note 3, Sections 6–9: the determinant evaluations and limiting systems.
- Every computer-assisted statement (ball arithmetic in Paper 0R, interval computations in Parts I and IV,
  prime-field certificates in the discrete notes): described, not rerun. The check scripts rerun for this
  review are named in the sections; all passed.
- Theorem and equation numbers cited from other authors' papers.

### 1. Small corrections (all done on 26 December, see #168 in the ledger)

| Where | What |
|---|---|
| Part IV, 2.2(v) and 3.2(iv) | State that the order m of the zero of n at ζ = 0 is 0 or 2 (the proof of 2.6(iv) shows it), so the jump of ξ_K at zero is 2/3 or 0. |
| Part IV, after 2.2 | Move "We have not looked up for which class of functions f …" to `notes/unread-sources.md`. |
| Part II, after 5.3 | "we have not pursued this" inside the long comparison with Badanin and Korotyaev: shorten the comparison and move the rest to a note. |
| Part III, 2.5(iii) | Cite Theorem I.5.1 for the absolutely continuous spectrum instead of proving it again. |
| Paper 0R, after 4.2 | Split the forty-line paragraph; cut or qualify the random-search sentence. |
| Discrete note 3 | Cite Theorem 1.1 of the first discrete note for the twenty operators and the twelve positive ones. |
| CLAUDE.md, "four developments" | "double commutation with a complex parameter" should read "with a two-dimensional space of seeds" (the complex parameter is also available for Schrödinger operators). |

Done on 26 December by Codex after reading this note, and checked by me: the Part V sentence with the new
Proposition V.3.6 (#162), the redundancy in V.3.1(iii), and the Paper 0 gap (#163).

### 2. Short new results (statement and proof fit on a page)

1. *(Done, in a stronger form for all bounded coefficients: Theorem VII.2.10, #168.)* **Part VII: nonnegative current forces one channel, every odd order, ergodic coefficients.** If
   σ_n i[H, Q] ≥ 0 as a form, then by VII.4.3 all channel velocities have one sign and by VII.4.1 the counts
   are p₊ − r and p₋ − r, so r = k and the absolutely continuous spectrum is simple almost everywhere. For
   n = 3 this is known from Part I, 5.4 with Part III. For n ≥ 5 it is not in the papers. The periodic case
   is the same argument with Part II, 4.2.
2. **Part II, 2.7–2.8 in every order.** The commutator identities i[H, M] = F_η(H, Q), i[Q, M] = −F_λ(H, Q) and
   "eigenvalues only over singular real points" use nothing special to order three. VII.2.6 already has the
   second statement.
3. **Part I: one statement for 4.9, 5.2 and 5.4** in terms of m_* = inf spec(−3∂² − q₁). Open in part: whether
   the tail statement of 4.9 holds with m_* in place of sup q₁.
4. **Part III, 4.9(i)** restated as an inequality between the first three Korteweg–de Vries invariants of q₁
   and the bottom of the spectrum of the Schrödinger operator −3∂² − q₁. In this form it is a statement about
   Schrödinger operators that can be compared with the literature.
5. **Paper VIII, 4.1 in every odd order** (k + 1 eigenfunctions at one energy force multiplicity at most k),
   with its Schrödinger ancestor credited once Kirsch and Simon (1985) is read.
6. **Paper 0R, 3.7 for every Gelfand–Dickey hierarchy** and for the Korteweg–de Vries equation (constants 2πD
   and 2√2·D·T).

### 3. Order n: what is ready and what blocks the rest

Ready now (the proofs in the papers go through with changes of notation):

- Paper 0: the hierarchy and Theorem 8.1 in order p (done, #163); Green's differential on any Weierstrass
  semigroup (12.8, already general).
- Part I: self-adjointness, Weyl spaces of dimensions (k + 1, k), ξ and trace formulas (VII, Section 2 has
  them); the one-sided cone I.5.7 (VII.4.7 has it).
- Part II: 2.7–2.10 (item 2 above); multiplicity from the sign of the current.
- Part IV: the counting of bounded solutions and of conditions for an embedded eigenvalue (k + 1 against k).
- Part V: complex double commutation with a (k + 1)-dimensional space of seeds at one end of the line, hence
  prescribed zeros at k points. Done by Codex on 26 December as Theorems VII.2.7–2.9 (#164–166), checked by me.
- The isospectral note: sign sequences become choices among pairs of sheets; positivity of τ is the step to
  check.

Blocked by one missing theorem each:

- **A local Borg–Marchenko theorem of order n.** Gates determinism in VII, the uniqueness half of Part V,
  Section 5, and exact-data nonuniqueness beyond order three.
- **A Remling-type theorem for order three** (reflectionless limits on the set of multiplicity three). Gates
  every-phase statements in the style of VI.9.2–9.8 for the operators of Part III.
- **Sharp constants.** I.4.8 (multiplicity threshold), I.5.2–5.6 and IV.2.4 (control of transfer matrices)
  use order three explicitly; the statements have obvious analogues and no proofs.

### 4. Larger pieces of work, ranked by value over cost

1. **One velocity theorem for ergodic Hamiltonian systems.** *Corrected on 26 December 2026 by Claude (Opus 5.6) at RD's
   request. The Fable review said here that VI.1.1, VI.7.1, VI.8.1, VII.4.3 and the strip note prove the same theorem five
   times. That is wrong.* They are five results for different classes of operators, with one plan of proof:

   | Result | Operators | What is its own | Proof on the page |
   |---|---|---|---|
   | VI.1.1 (proved as VI.6.1) | discrete Schrödinger | two channels, bounded current | in full |
   | VI.8.1 | Jacobi matrices; contains VI.1.1 as the case a = 1 | Kotani theory from Teschl's book, the bound 2ā sin(πk) | changes only |
   | VI.7.1 | Schrödinger operators on the line | identification of the density, unbounded current, domain H¹ | changes only |
   | VII.4.3 | every odd order | any odd number of channels beside growing and decaying solutions, exact domain, high-energy estimate | in full |
   | strip-velocity.md | symmetric blocks, identity hopping | mixed multiplicity; its limit statements contain those of VI.1.1 for d = 1. A note, not in a paper | dynamical half cited from VI |

   So the only inclusions are the two of VI.1.1. What is written out twice is the dynamical half, in VI.6.1 and VII.4.3: from
   the resolvent at distances 1/δ to exponential averages, to individual times, to the current and the position. *This
   is now Lemma VI.5.2 (#176), and the four proofs in the papers only check its hypotheses.* A single theorem for ergodic systems
   J y′ = (zW + V) y is a proposal, not a result. It would not by itself give the domains, the speed bounds or the
   identification of the density, so it would not replace the five.
2. **Theorem VII.2.4 for systems of signature (p, q)**: absolutely continuous spectrum of multiplicity at
   least |p − q| for all bounded coefficients. It supplies a proof of the statement that Ludwig,
   Schulz-Baldes and Stolz give without proof for U(N, M) Dirac operators, and it is the cleanest formulation
   of the "protected channel".
   *Done on 26 December for the lower bound, without a condition on the potential (VII.2.12, #171). The exact formula
   for signature (p, q) is open.*
3. **Theorem VII.3.8 as a theorem about monotonic cocycles in U(p, q).** The proof uses subharmonicity across
   the axis and nothing about differential operators. Stated for cocycles, it stands next to Kotani and Simon
   and to Avila and Krikorian (to read), and the odd-order operators become an example.
4. **Verify or replace VIII.4.4.** Either the finite-scale experiment and induction lemma, or a softer
   existence proof (generic smooth sampling) that gives up the explicit labels.
5. **A homogeneous Lieb–Thirring-type inequality for Part IV.** The present bound has the constant 70000 after
   a normalization; the scaling-invariant form Σ√|E_j| ≤ C(‖q₁‖₁^{3/2} + ‖p‖₁^{3/4}) is open and would be read
   outside the subject.
6. **Soliton condensate (Paper VIII).** The largest admissible density and what happens to W(k) there.
7. **Which real tori miss theta (Paper 0R, Question 1)** with the genus-two test case, and peak statistics on
   a real component by a Kac–Rice formula.
8. **Discrete programme:** the symmetric (self-adjoint) case, where the count C(2g, g) should drop to a power
   of two, and the rule for positive solutions.

### 5. Readability, in order of effect

1. **Velocity note, Section 9.** Ten theorems, each "the previous proof with changes". Make 9.8 the theorem and
   9.2, 9.4, 9.7 corollaries, through three lemmas (common support; uniform block means; kernels at moving
   heights). Merge 9.1 and 9.9 (finite-gap Jacobi and Schrödinger) into one statement with two proofs of one
   identity.
2. **Part VII, Section 3.** Parts 3.5(ii)–(iv) and 3.6 are superseded by 3.7–3.8, and 3.2(ii)–(iii) follow from
   3.8 with 4.1. Move them to `notes/draft-history.md`.
3. **Part V, Section 2.** Results 2.5–2.10 answer one question (which extra data at x₀ fix the divisor) case by
   case. A table of cases with one proof scheme would halve it.
4. **Part III, Section 4.** Put the bounds first and the constructions after.
5. **Conventions across the series.** Position is Q in VII, X in VI and x in Parts I–II. The letters B, D, K, T
   and τ each carry three or more meanings across (and sometimes within) papers. The sentence "The search of
   the literature for this paper is not complete …" stands in the same words in seven papers: decide once
   whether it stays in each or moves to a common place.
6. **Figures.** Paper 0R, 4.1 (the graph of R with the levels ±c₀); Part I, the sectors and the Weyl lines;
   Part VII, 4.7 (the contour and the two roots). The series has almost no figures.
7. **Long comparisons with other authors' statements** (Korotyaev in IV, Badanin and Korotyaev in II) belong in
   notes, with two sentences left in the paper.

### 6. Bridges, by likely return

1. **Kreĭn spaces and cocycles in U(p, q).** One language for the Lagrange form of Part I, the Kotani theory of
   Parts III and VII, and the protected channel. It is the route to items 4.2 and 4.3.
2. **Determinantal representations and real tori** (Livšic and Vinnikov; Dubrovin and Natanzon, cited). Ties
   Part V, Section 2 (real loops), Paper 0R (which tori miss theta) and commuting non-self-adjoint operators.
3. **Amoebas and non-Bloch band theory.** Gives the amoeba results of Paper 0R a spectral meaning for the
   periodic band operators of the discrete notes.
4. **Soliton gases and homoclinic structures.** Paper VIII (embedded solitons as a gas), the isospectral note
   (finite determinants as homoclinic orbits of the bad Boussinesq equation), and Parts IV–V (single
   insertions) are three views of one construction; none of the three papers says so.
5. **W₃ and Kaup–Kupershmidt.** L₃ with p = 0 is the second Hamiltonian operator of the Korteweg–de Vries
   equation and the Lax operator of the Kaup–Kupershmidt equation; III.4.9 and the q₁-only results of Part I
   are statements about that case.
6. **Whitham theory.** II.2.9 (velocity as dλ/dk through the mean of the Green differential) and VI.9.9 are the
   group velocity of modulation theory, proved as operator statements.
7. **Multiple orthogonal polynomials** for the half-line version of the discrete notes.
8. **Geometric control** (Part IV, 2.4) and **potential theory** (Part III, Section 4; Paper VIII, Section 3):
   the proofs already are arguments from these fields and would be shorter if they cited their standard
   theorems.
