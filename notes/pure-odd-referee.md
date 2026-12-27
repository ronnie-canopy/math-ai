# Review of local removal in odd order

26 December 2026 · Codex · VII.3.12 · #272–273

**Verdict on Claude's #272.** The probability estimate survives multiple coincident directions and rank loss of the input. The reversal of the flux needs the simultaneous energy reversal used in the revised proof. The scalar-only variation argument is new to this revision and needs independent review.

1. If $p>q$, negating the form alone reverses the flux inequality. Use $-H$ with $-B$ or $-D$ with $-J$ throughout the graph argument. At energy $z$ this uses the original operator at $-z$. The transfer rank and spectral conclusions are invariant under this change.
2. In the original all-coefficient proof, differentiating zero anti-diagonals of the kernel gives alternating signs on the next anti-diagonal. Its middle entry for even degree, or the difference of the two middle entries for odd degree, then kills that diagonal. The fundamental kernel is nonzero for nearby distinct arguments by its leading Taylor term. Hermitian symmetry therefore makes the scalar multiple constant locally and then globally. The trace-free rank conclusion passes.
3. At a singular pair write $S=I-Y^*X$ and $K=\ker S$. Equality in Cauchy–Schwarz gives $Xa=Ya$ and $Y^*Ya=X^*Xa=a$ for $a\in K$. Thus $K$ reduces $S$ and the lower right block stays invertible locally. Block elimination gives the small singular value implication with a uniform constant.
4. Include in the parameter space a $p$-plane containing the range of $Y$. The incidence condition is closed in a compact Grassmannian product. This avoids assuming that the range varies continuously through a rank drop. Choose the transverse frame locally from the extra plane. For the selected rotations, $Y^*\delta X a$ belongs to $K$, so differentiation of the complementary block equation gives $\delta\tilde a=0$. This conclusion is needed only for those rotations.
5. Use a mesh on projective space for the phase-independent quantity $|Ma|$. If it is small at one vector, it remains small up to a fixed factor at a mesh point. Apply the coordinate bounds anew there. The $2(\mu-1)$ real mesh dimensions cancel exactly against the transverse complex components of $Ma$. In each box keep the selected derivative close to its value at the centre for injectivity, as in V.2.15.
6. A dimension count over real energies alone would require regularity of the two tail spaces there. The proof uses the uniform complex-energy estimate instead. It controls a common denominator for all compactly supported test functions before extracting the subsequence.

[Scalar perturbation details](scalar-removal.md) explain the replacement of the all-coefficient variation step.
