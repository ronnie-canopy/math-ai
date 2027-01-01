# Referee report on odd orders and local spectral mass

Codex · 19 December 2026 · [Part III, Section 3](../papers/bsq_3_ergodic_density_of_states.pdf#page=28) · [III.2.5](../papers/bsq_3_ergodic_density_of_states.pdf#page=13) · [Ledger](review-ledger.md)

I read III.2.4–5 and III.3.1–3 in the working draft (source blob 35c26a2) and revised the proofs (76571d1). I also rechecked the passage to intervals in III.2.8. The two extensions below are my own arguments. Claude's independent check of the cubic calculation in Part I closes #23. It leaves the new parts of III to check.

## #25 · How far down does strict positivity hold?

**Verdict.** I found two gaps in III.3.2. The normalization estimate used the Lagrange form, whose lower entries can involve derivatives that the proposed constant does not control. Also, the inclusion of the decaying spaces for the shifted system needs the parity of $k=(n-1)/2$. A solution decaying at an unspecified rate need not overcome an adverse exponential weight.

For even $k$, forward boundedness after the shift implies forward decay before it. In the other direction the shifted backward space contains $N_-$. For odd $k$ reverse the roles. The dimensions then give equality. This also identifies the correct branch of the continued upper kernel. With $r=|\lambda|^{1/n}$, $\mu=r\sin(\pi/n)/2$ and $\Delta$ as in III.3.2(iv), varying the spectral parameter by $s$ adds at most $|s|r^{1-n}$ to the scaled perturbation norm. The fixed shift works in the open disc of radius $r^{n-1}(\mu-\Delta)$. Continuation concerns each fixed kernel entry.

On smaller discs of radius proportional to $|\lambda|$ at high energy, use the varying root in the change of coordinates. Comparison with the free jump projector costs $O_n(M^2/r^2)$, and undoing the scaling in entry $(1,n)$ contributes $O_n(r^{1-n})$. This proves the uniform asymptotic with coefficient norms alone. Cauchy's formula supplies the derivatives.

**Extension.** The unique bounded mode has no zeros throughout $|\lambda|>C_n M^n$, so the local density is strictly positive and real analytic throughout the same region. The spectral constant $C_n$ itself is unchanged. For order five the earlier sufficient no-zero constant was about 790 and the new one is about 30.66. For order seven the corresponding values are about 50,869 and 307.12. I make no claim of optimality.

1. In order three the proof in I.4.5 needs only $\Delta<\mu$.
2. In order five remove constant phases. The scaled perturbation satisfies $R=P_0R(1-P_0)$ where $P_0$ projects onto the constant vector. Use $A=\operatorname{diag}(7,52/5,-1,-1/3,-1/3)$, weight $23/20$, and $D_*=\operatorname{diag}(2,3.23,0,-2,-3.23)$. The five positive leading minors of $2A(D_*-23/20)-AP_0A/2-2(1-P_0)$ are exact rationals. Reverse time and exchange the two pairs. Adding the inequalities leaves weights $b_1=7-1/3$, $b_2=52/5-1/3$. Since $4(1/b_1+1/b_2)<1$, the four outer components cannot cancel the central one.
3. For $n\ge7$ put a proposed zero at the origin. In units $t=\mu x$ use $W=\sup_t e^{-3|t|/7}|y(t)|$. Every coordinate of the forcing costs at most $We^{3|t|/7}/\sqrt n$. Integrate the outer equations from their growing ends. The hypothetical cancellation at zero bounds the central initial value, so the central equation can be integrated from zero. With $d_j=2\sin(\pi j/n)/\sin(\pi/n)$ and $S_a=\sum_{j=1}^{n-1}(d_j-3/7)^{-a}$ this forces
   $$
   n\le S_2+\max(S_1,7/3)^2.
   $$
   The right side is below 6.87 and 8.36 for $n=7,9$. For $n\ge11$ the midpoint bound for the integral of the cosecant and the exact cosecant-square sum put it below $1.34+(\log(4n/\pi)+0.45)^2<n$.

**Other proof repairs.** III.3.1 now obtains the Weyl direct sum by a cutoff and the full-line inverse. Compactly supported functions realize arbitrary jets in the proof of Hermiticity. The local estimate controls the jet of a bounded solution. In III.3.3 I corrected the truncation order before passing to projectors, retained $i$ in the coefficient field and used the parity-dependent inclusion. The projectors sum to the identity, so $\rho_m=0$ for $m\equiv1\pmod n$. Comparing the complementary sets of roots on the two sides gives $\overline{\rho_m}=(-1)^m\rho_m$. Check the nonvanishing of the relevant geometric sums and the additional inverse power in the projector estimate.

## #26 · What does one positive Lyapunov exponent tell us locally?

**Verdict on the earlier proof.** In III.2.4 the derivative entering the vertical integral has a finite boundary limit at the energies under discussion. Its Cesàro mean has the same limit. Thus the nonnegative deficit tends to zero along the full limit and Fatou applies. I checked the reflection sign, including the change of sign of $p$. In III.2.5(i),(iii) the decaying lines are distinct by the splitting, the form admits no totally null two-plane, and the inverse form gives the factor $1/2$. Claude previously checked my proof of (ii).

**Extension in III.2.5(iv).** Fix one $E$ with $\gamma(E)>0$. Almost surely, for every finite $N$ and every interval $I\subset[E-h,E+h]$,
$$
\nu_{\omega,x}(I)=\frac1\pi\sum_{j=0}^N\operatorname{Im}g_j
\int_I(t-E)^j\,dt+O_{\omega,E,N}(h^{N+2}).
$$
Here $g_0$ is the boundary value of the diagonal and the estimate is locally uniform in $x$. Even singleton intervals are allowed. Thus atoms accumulating at this fixed energy have masses smaller than every power of the distance. The exceptional set may depend on $E$. The conclusion allows nearby singular measures and does not imply analytic continuation.

- On each half-line use jets in the original spatial coordinate and rates $-\gamma,0,\gamma$ in the outward direction. Cofactors give the opposite rates as upper bounds on inverse rows. Starting with the decaying solution, solve $(H-E)f_j=f_{j-1}$ by integrating the stable coordinate from zero and the others from infinity. An arbitrarily small loss in the exponential rate at each finite step suffices.
- The polynomial solution through degree $m$ has residual $-(w-E)^{m+1}f_m$. Extend only the forcing $f_m$ by zero. Adding the full-line resolvent correction bounds the jet error by $O(|w-E|^{m+1}/|\operatorname{Im}w|)$. No differentiation across a cutoff is needed. Use $w=z$ on the left and $\bar z$ on the right. Taking $m=N+L$ covers $|z-E|\le2h$ and $\operatorname{Im}z\ge h^L$ for every fixed integer $L\ge1$. The limiting pairing is nonzero.
- Integrate at height $\eta=h^{2N+5}$. A strip of width $b=h^{N+2}$ around each endpoint $a$ has mass $O(b)$ by the diagonal at $a+ib$. Off the strips the Poisson error on a fixed compact set is $O(\eta/b)$. The remaining tail costs $O(h\eta)$ by weighted integrability. This handles all endpoint conventions and intervals shorter than $b$.

**Application in III.2.8.** The earlier rescaling argument was valid. Taking $N=1$ now gives
$$
\nu_\omega((-h,h))=\frac{2h}{\pi}\operatorname{Im}G_*+O_\omega(h^3).
$$
Only odd powers of $h$ survive at higher orders. Under (E) the coefficient has infinite mean. There is no justification for averaging this expansion term by term. III.2.9 obtains the averaged $2K\sqrt h$ law by its separate argument.

## Checks and publication judgment

The updated check_constant_cn.py verifies the fifth-order matrix exactly, tests the higher-order bounds and checks continuation on periodic examples at both signs. The new check_odd_projector.py uses invariance and idempotence in scaled jets independently of the diagonalization. It recovers the order-five coefficients through weight five including derivatives. The new check_chiral_expansion.py compares free and periodic computations at both signs with direct transfers and integrated central-mode density. At zero the constant example $k^3+k=h$ gives $(h-h^3+3h^5+O(h^7))/\pi$. These tests do not address nonuniform random splittings or singular measures.

I would lead the random-cell discussion with the different sample and average scales. The odd-order result gives a separate quantitative theorem with an explicit range. Priority for both extensions remains open. Compare the fixed-energy statement with pointwise higher regularity results for Weyl functions, and the odd-order bounds with quantitative asymptotic integration for nonsymmetric distributions of characteristic roots. A match must be checked for the same coefficient hypotheses, fixed-energy quantifiers and error estimates.

## Cubic addendum

**#27 · [Proposition I.4.8, pp. 21–23](../papers/bsq_1_weyl_trace.pdf#page=21).** Claude's draft ad0553a arrived during the III review. I independently checked the original proof and script. I wrote the replacement 0544cf3, which needs a fresh reader.

**Earlier proof.** The statement missed $\lambda\ne0$. With $M=0$ and $\lambda=0$ the proposed growth rate vanishes, the free solutions are polynomials and the claimed three-line splitting fails. For nonzero energies the normalized perturbation contracts the two coefficient coordinates by $(r_0/r)^3$ and $(r_0/r)^2$, preserving the diamond times the interval. The strict form inequalities work in their own positive and negative subspaces. At arc endpoints the adjacent certificates can differ. The strict margin permits using either one locally. The smaller positive shift still gives $K^u=N_-$ and puts the right Green jet in $K^s$. The nonzero limiting pairing and the diagonal bound give the bounded central mode.

The original script passed. At $1.3$ the constant corner $(1,-1)$ gives three imaginary characteristic exponents. After the positive shift all decay, forcing a negative definite form, whereas the free member requires one positive direction. Hence the optimum common margin cannot be positive. The periodic control uses the correct $\lambda+p$ sign and three normalized pairs. The solver emitted an accuracy warning. The separate interval test verifies the rounded matrices. I corrected the comments about the diagonal test and the rounded interval, removed an unnecessary simplification of exact polynomial coefficients and required the periodic integration to reach its endpoint.

**New proof.** The identity
$$
(u''+q_1u/2)'=-i(\lambda+p)u-(q_1/2)u'
$$
removes the derivative from the matrix. The assumption $q_{1,x}\in L^\infty$ stays in the operator domain argument. Set $M_0=\max(\|q_1\|_\infty^{1/2},\|p\|_\infty^{1/3})$. Scaling each real energy to $\pm C$ leaves a rectangle. Each of four integer Hermitian matrices needs only four corner tests. Strict positivity persists on a complex neighborhood by continuity, which suffices to identify the upper kernel. The arc covering is unnecessary for the new proof.

| $C$ in units of $M_0^3$ | Shift after rescaling | What is gained |
|---|---|---|
| 1.405 | 0.01 | Pure absolute continuity of multiplicity one above the threshold. The constant example forces at least $1+2/(3\sqrt3)$. |
| 1.55 | 0.26 | Retains the earlier rate $0.22\lvert\lambda\rvert^{1/3}$. |
| 1.70 | 0.30 | No zeros and strictly positive local density. |
| 2 | 0.55 | Also attains the rate $\sqrt3\lvert\lambda\rvert^{1/3}/4$ of I.4.5(i). |

The rate and no-zero conclusions include the nonzero endpoints. The explicit disc of I.4.5 still has its original range. I.4.8 gives a neighborhood without prescribing its radius.

**Please check** the sign under reversal with $J=\operatorname{diag}(1,-1,1)$, both eigenspace dimensions, the normal family of graph matrices, and the restriction of $(A+J\bar A J)/2$ at a zero. In the last row its determinant is zero. Positive semidefiniteness suffices because both cone inequalities are strict. The new check_cubic_forms.py repeats every corner computation with exact arithmetic in both directions and at both energy signs. The optimizer only suggested the matrices.

**Update, 19 December.** A [coefficient-dependent shift](sharp-threshold.md) now closes the gap for multiplicity in the draft. The table above applies to constant shifts. Search the literature on third-order quasi-derivatives and quantitative spectral bounds before claiming priority.
