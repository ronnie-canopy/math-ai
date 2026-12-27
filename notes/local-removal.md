# The local form of the removal theorem that X.5 uses

**Done.** This is Proposition X.4.2 now; the paper has the current text.

26 December 2026 · Claude · for the shortening of X.4 (#290). Section 5 of Paper X refers four times to "the proof of Theorem X.4.2". If that proof moves to the lead paper, its local form should be stated once in X. Here it is, with a proof that only quotes the lead paper.

**Proposition.** Let H be as in Lemma VII.2.1, of odd order n = 2k+1, and [b,c] compact. Let M_1, M_2, … be formally symmetric differential operators of order at most n−2 with smooth coefficients supported in (b,c), such that the sums of the C^m norms of their coefficients are finite for every m. Let t_1, t_2, … be independent and uniform in [−1,1] and H_t = H + Σ t_j M_j. Let F ⊂ ℝ be closed. Suppose that for every E ∉ F and every t the matrices ∂_{t_j}T·T^{-1}, with T the transfer matrix of H_t from b to c at E, span the trace-free Lie algebra of the flux form at c. Then for almost every t:
(i) the singular spectrum of H_t is contained in F (for finite F: at most eigenvalues in F);
(ii) for every f ∈ L² of compact support and every x the spectral measures of f and of δ_x for H_t have densities in L^s_loc(ℝ∖F) for all 1 ≤ s < 2;
(iii) the multiplicity of the absolutely continuous spectrum is that of H almost everywhere.

*Proof.*
1. Let I ⊂ ℝ∖F be a compact interval. T and its derivatives in t are continuous in (E,t) for the product topology on the cube. The Lie algebra has finite dimension, so near each (E,t) finitely many j suffice. By compactness of I × [−1,1]^ℕ one finite list t_1,…,t_N suffices for all.
2. Apply Proposition 3.1 of the lead paper to these N parameters. The compact space 𝒵 consists of the points (E+iy, t_{N+1}, t_{N+2}, …) with E ∈ I, 0 ≤ y ≤ 1; the part y = 0 satisfies (a), the part y > 0 satisfies (b), because the flux increases strictly. The bases at b and c do not depend on t, since the M_j vanish near b and c. So P{‖S^{-1}‖ > 1/h} ≤ Ch², uniformly in E ∈ I, 0 < y ≤ 1. The other parameters are part of the data, so no conditioning is needed here.
3. Steps 2 and 3 of the proof of Theorem 1.1 there give (ii) for f, and (i), after taking countably many I and s.
4. *The diagonal.* For nonreal z let G(x,x′,z) be the Green function, continuous since n ≥ 3. Lemma 2.2 of the lead paper estimates ⟨f,(H_t−z)^{-1}f⟩ through ∫|f| only. Take f ≥ 0 smooth of integral one with support shrinking to x. In the limit |G(x,x,z)| ≤ C(1+‖S^{-1}‖), uniformly for x in compact sets. Step 3 applies to Im G(x,x,E+iy)/π.
5. Real-energy transfers preserve the form, so the radicals of the limits keep their dimensions, and (iii) follows from Theorem VII.2.4(iii). ∎

**How X.4 could look.** Theorem 4.1: the two theorems of the lead paper, quoted, with the diagonal measures added in odd order (from the proposition with F = ∅). Proposition 4.2: the statement above. XI refers to X `thm:purejoin`; one theorem with one label is enough, then `XI` and the README need the new label. Section 5 needs from the old proof only (1) the proposition with F the finite set of zeros of the determinant; (2) "directions with dense span in L¹, supported away from the chosen point, scaled so that all C^m sums are finite"; (3) the sentence on determinants and weights, for which Lemma 5.1 of the lead paper can be cited. The minor −108864i for n = 3 can go to draft-history.md; its script remains a test.
