# Theorem review · 28 December 2026 · #327

**Update #328.** [Paper V, Theorem 5.10](../papers/bsq_5_recovery_nonuniqueness.pdf#page=60) now treats variable layers with bounded sectorial continuation only on the common side near the split. Its cofactor proof supersedes the earlier comparison. Arbitrary smooth layers remain open.

Base revision 9986451. This is a targeted mathematical review and a structural scan of the 21 top-level manuscripts. It is not a referee verdict on every proof. The most useful new deduction is the two-ray result below. No priority claim.

## Paper V · Two opposite rays through a variable common layer

[Sampling note #320](nonlinear-cubic.md) proves the formula for a constant layer. The following argument needs continuation **only on the common side near the split**. Neither pair need continue through the split. It also removes the need to construct individual perturbed eigenvectors.

**Proposed extension.** Use exactly the sampling and coefficient hypotheses of #320, with two limiting angles of opposite signs strictly inside the sector. For finite positive common depth $L$, measure $x$ to the right from the split. Suppose on $0<x<d<L$ the common $q_1,q_1',p$ admit bounded holomorphic extensions to $0<|x|<d$, $|\arg x|<\beta$ for some $\beta>0$. The rest of the common layer may have just the original regularity. Then
$$
L=\min_{i=1,2} A_i/g_-(\theta_i).
$$
This includes flat terms such as $\exp(-1/x)$ at the right-hand germ. For zero and infinite depth the original bounds suffice.

**Exterior product.** Use [V, scaled equation](../tex/bsq_5_recovery_nonuniqueness.tex#L3373) with $\omega=e^{2\pi i/3}$. Normalize the two split lines as $(1,t_1,t_2)$ and $(1,\tilde t_1,\tilde t_2)$, and denote their wedge by $W$ in order $01,02,12$. Its first two entries are the ratio differences and $W_3=t_1W_2-t_2W_1$. Thus $\|W\|$ is comparable to the normalized split discrepancy. The wedge propagator $C(x,y)$ has generator
$$
z\operatorname{diag}(1+\omega,1+\omega^2,-1)+O(1/|z|).
$$
On the real common layer the first coordinate of each original solution acquires modulus $\exp(L\Re z+O(1/|z|))$ by the cone bound. Consequently $\|C(L,0)W\|\le C_0 e^{2L\Re z}D(z)$ with $D$ measured at the observation point. All these statements use the same scaled basis.

Fix one measured sign. Let $s$ index the largest real part among the three diagonal exponents, with coefficient $\mu_s$ equal to $1+\omega^2$ for positive angle and $1+\omega$ for negative. Put $U(x,y)=e^{-z\mu_s(x-y)}C(x,y)$. If $A_i>Lg_-(\theta_i)$, then at the samples $\|U(L,0)W\|\le C e^{-c|z|}$ because $2\Re z-\Re(z\mu_s)=|z|g_-(\arg z)$. Strictness absorbs the angular drift.

**Tilting the endpoint.** Choose $h>0$ with $3h<d$ and $b=2h+i\eta h\operatorname{sign}(\theta_i)$, for a sufficiently small fixed $\eta>0$. On all three segments $[0,h],[h,L],[h,b]$ the chosen mode dominates strictly for $z$ near the sampled direction. Indeed multiply $z$ by the segment direction. Its argument keeps the same sign and stays strictly inside $(-\pi/6,\pi/6)$. On each segment normalized propagation has norm $O(1)$ and differs from the normalized diagonal propagation by $O(1/|z|)$ by Duhamel and Gronwall. On $[0,h]$, writing $Y=U(x,0)W$, the two complementary entries at $h$ are bounded by
$$
C e^{-c_1|z|}\|W\|+C|z|^{-2}\sup_{0\le x\le h}|Y_s(x)|.
$$
For the needed comparison one must control them by the **terminal** slow coordinate. Here are details avoiding a polynomial error.

Let $P$ project onto coordinate $s$, $Q=1-P$. The scalar block $PU(h,0)P$ equals $1+O(1/|z|)$ on its range. Subtract from the initial vector a multiple of $e_s$ making $PY(h)=0$. Its resulting initial norm is $O(\|W\|)$. Solve its $P$ component backwards from zero at $h$ and its $Q$ component forwards from zero time. In the norm $\sup e^{a|z|x}\|Y(x)\|$ with $0<a$ below the complementary decay constant, the two integral operators have norm $O(|z|^{-2})$ by integration of the exponential kernels. Thus the adjusted terminal vector is exponentially small. Restoring the subtracted solution gives
$$
Y(h)=U(h,0)e_s\,Y_s(h)/(U(h,0))_{ss}+O(e^{-c_2|z|}\|W\|).
$$
Applying $U(L,h)$ shows $Y_s(h)$ exponentially small because $(U(L,0))_{ss}=1+O(1/|z|)$. Hence $U(b,h)Y(h)$ is exponentially small too. Bounded coefficients in the punctured sector give path independence from zero by beginning at radius $\epsilon$ and joining the paths by an arc of length $O(\epsilon)$ for fixed $z$ before taking the limit.

**Return to the positive spectral ray.** The function $F_s(z)=e_s^tU(b,0)W(z)$ is holomorphic and bounded in an open angular neighborhood of the closed arc from $0$ to $\theta_i$ in argument. Indeed along the straight path $[0,b]$ the tilted argument $\arg(zb)$ has the chosen sign throughout, including at spectral angle zero. Use #320's interpolation disks and three-circles chain inside this smaller neighborhood. Thus $F_s(R)$ is exponentially small on the positive ray. If both measurements were strict, the two rows at $R$ would be $e_1^t+O(1/R)$ and $e_2^t+O(1/R)$ in wedge coordinates numbered from one. Since $W_3$ is controlled by the first two entries, absorption gives exponential smallness of the split discrepancy. V.5.3 contradicts maximality. This proves the formula conditional on #320. The argument does not cover an arbitrary smooth common germ.

[Diagnostic](../python/check_audit_wedge.py) compares the additive compound against the minors of an independently propagated fundamental matrix and compares straight, bent and real terminal paths on both signs. The endpoint row is compared projectively. The numerical test cannot certify an exponential asymptotic or interpolation.

## Other deductions and proof checks

### Paper 0R · Relax the local area hypothesis

[The oval test](../tex/bsq_0r_real_curves.tex#L745) uses unimodularity twice, for decomposition of the error terms and for uniqueness on the phase torus. These conditions separate. Keep the triangulation and strict lift hypotheses and the required sign on each neighbor. Normalize by the central term in the chosen quadrant. Let $D$ consist of **all** exponent differences with negative normalized sign. For each positive noncentral term require a representation of its difference as a sum of $k\ge2$ members of $D$, repetitions allowed, with its relative lift strictly above the sum of their relative lifts. This is sufficient without unimodular triangles.

Indeed use $B=\sum_{d\in D}R_d$ and the analogous full phase sum. Each positive error is a constant times $t^\delta$ times the product of its $k$ factors with $\delta>0$. Telescoping and Cauchy–Schwarz give the same three estimates as in the manuscript on $B\le2$. The negative directions surround zero because they include the neighbors. The phase equality set is precisely the annihilator of their lattice, since all positive differences are sums of them. The boundary thus has exactly the lattice index many complex preimages per point, and one oval in the prescribed quadrant. Index one gives uniqueness. Necessity of the neighbor signs uses only the edge argument. The decomposition condition is sufficient only.

For example $1-t(z+z^{-1}+zy^2+z^{-1}y^{-2})-t^3z^2y$ has the same nonunimodular star as the paper's counterexample with the opposite last sign. All noncentral terms are negative, the lattice has index one by the added odd vertical coordinate, and the boundary has unique lift. This example also follows directly from equality in the triangle inequality.

### Paper IX · Distance to partial survival

In [IX.5.8](../tex/bsq_9_point_spectra.tex#L1301) the exact chart gives more than the infinitesimal existence statement. For prescribed $E$ near $E_0$, let $S_r(E)$ be the nearby coefficients giving multiplicity at least $r$, $1\le r\le\mu$. For $F(E,w)=(P,q)$ put $T=(P;q)$, the vertical stack. Locally, uniformly in $E$,
$$
\operatorname{dist}(w,S_r(E))\asymp s_r(T),
$$
where singular values are ordered **increasingly**. Indeed $s_r$ is Lipschitz in the chart and vanishes on $S_r$. Conversely choose the projection $D$ onto the first $r$ right singular vectors. Replace $P$ by $(I-D)P(I-D)$ and $q$ by $q(I-D)$. The error is at most $3s_r$ in the sum norm by Hermiticity. The new stack kills the chosen subspace. Lift by the finite-dimensional right inverse from part (iii) and the inverse function theorem, shrinking the neighborhood once to keep the chart uniform. This works for one varying coefficient by part (ii). No unrestricted rank approximation theorem is needed. For the even subproblem a separate real chart would be needed.

At fixed energy the exact-$r$ stratum has real codimension $r^2+2r$. Choose its kernel in the complex Grassmannian, then a Hermitian block and complex row on the complement with trivial joint kernel. This gives dimension $2r(\mu-r)+(\mu-r)^2+2(\mu-r)$. Constant-rank elimination recovers the kernel smoothly. Projecting the whole stratified set onto coefficient space need not be one-to-one. The fixed-energy qualification matters.

### VII.5.11–12 · One mean suffices

[Channel theorem](../tex/bsq_7_odd_order.tex#L3386). Condition (b) can require just uniform convergence of forward cell means in local frames. Regard the Gram sums as quadratic forms $A_n(\omega)$ on the center bundle, divided by $n$, and write $C_j$ for the central transfer over $j$ cells. Work in finitely many smaller charts with compact closures. The uniform forward limit $M$ satisfies
$$
C_1(\omega)^* M(T\omega) C_1(\omega)=M(\omega)
$$
by shifting the average one cell. The lost and gained terms are uniformly bounded before division by $n$ by (a) and the cell integral bounds. Iterating, the negative-time average equals
$$
C_{-n}(\omega)^* A_n(T^{-n}\omega) C_{-n}(\omega).
$$
Its difference from $M(\omega)$ is bounded by the uniform forward error times $\sup\|C_{-n}\|^2$. Partial cells cost $O(1/n)$. This also removes the backward check for the site version. Pointwise forward convergence would not justify evaluating the error at moving base points. This argument retains the bounded splitting in (a).

**Proof details to clarify.** In the observation paragraph compactness initially gives a common *two-sided* window by nesting. Translate its left endpoint to zero using the homeomorphism and conjugate the Gramian by the endpoint transfer. This gives a common one-sided integer window, then one extra cell accommodates arbitrary cuts. The dimension assertion in the selection step uses the deterministic part of [VII, weighted windows](../tex/bsq_7_odd_order.tex#L1912). For jump systems the integration-by-parts boundary terms cancel at every cut by $S^*JS=J$. These clarifications do not change the conclusion. For VII.5.12(iii) the twist product in [Wang et al., (1.3)–(1.4), Theorem 1.3](https://arxiv.org/pdf/2305.00457#page=4) excludes identical indices. The distinct free shifts are important. No check of the cited reducibility proof itself.

### I.5.7 · Sharpness for each coefficient pair

[Weighted estimate](../tex/bsq_1_weyl_trace.tex#L1867). The exponent in (i) is optimal with prefactor one for **each** pair. On compact smooth data $v$ the right derivative at zero of the squared conjugated norm is $-2s\langle v,(A-s^2)v\rangle$. This follows from the conjugated differential expression. For a proof that avoids assuming weighted differentiability, test $e^{-sx}U_te^{sx}v$ against $v$ and differentiate the scalar product at zero with the two fixed compactly supported vectors. Any bound $e^{bt}$ gives $b\ge s(s^2-\langle v,Av\rangle)$ for unit $v$. Take the infimum of the Rayleigh quotient on the form core. This only proves the sharp short-time growth bound. The optimized propagation and strip statements for general pairs do not follow as sharpness consequences.

For (iii), a short bridge to the generator assertion is to pair the identity $U_tu-u=\int_0^t U_r(-iH)u\,dr$ with weighted compact tests for $u=e^{sx}v$. The vector $Hu$ is still compactly supported in $L^2$. Apply the bounded weighted semigroup to the integrand and use density. This avoids differentiating through an unbounded weight.

### V.5.9 · Two estimates to make explicit

[Proof](../tex/bsq_5_recovery_nonuniqueness.tex#L4204). I found no contradiction in the reflected product or the fixed-amplitude Sobolev gain. Two passages deserve explicit bounds before submission.

1. The reflected expression uses $W((\widehat M+B)/E)^\flat$ all the way to the imaginary axis. At the reflected argument the quotient is bounded by $\varrho+O(\delta)$ from the extra norm on $M$ and the sector estimate on $B$. The unreflected $W$ contributes the needed half-plane flat bound and power bound, including the factor $1/z$ on $\widehat A$. The coarser $e_{0.85}$ estimate alone on the reflected $M$ would lose this uniform control.
2. In the final transform estimate the positive tail of $h_0$ need not be integrable without weighting. Put $a=\Re\sigma>b_1$. By vertical Plancherel its discarded contribution beyond $1/4$ is at most $\|e^{-b_1y}h_0\|_2 e^{-(a-b_1)/4}/\sqrt{2(a-b_1)}$. Combine with the separate jump split in the paper. This supplies the cutoff estimate without assuming pointwise decay of $h_0$.

The diagnostic scripts check scalar identities and selected constants. They cannot verify the two infinite-dimensional contractions. This is an author-side recheck, not a fresh independent review of #325.

### Other targeted readings

- [Paper 0, 10.8](../tex/bsq_0_green_jacobi_inversion.tex#L1701). The degree squeeze works with independent lower bounds for the two divisors. One can clarify the left-frame step by using the last component of a left eigenvector. At infinity its ratios in reversed column order have successive pole orders $0,\ldots,p-1$ by the inverse scaled Fourier frame. Then the same count applies. The change of quadratic normalization cancels in (ii). I did not rederive the external sigma vanishing theorem.
- [XI.3.4](../tex/bsq_11_prescribed_multiplicity.tex#L338). The pole-end estimate follows by integrating $R'\ge1$ from the adjacent zero in the same pole-free interval. The first two Laurent coefficients agree with the displayed trace identities. The stated bound can retain the stronger data-dependent $3(\min_{j,t\in\partial I_j}|R(t)|/2)^{2/3}$ directly. If there are at least three zigzags, $R'>1$ everywhere off the poles, so even this intermediate lower bound strictly exceeds the shortest-length bound. I did not recheck the preceding curve construction.
- [Recovery II, reflection](../tex/recovery_2_finite_gap.tex#L309). The square-difference argument gives a useful continuous transition between the two stability regimes. With the notation of the corollary, the smaller factor is bounded by $C\min(\sqrt\delta,\delta/(\|A\|+\|\tilde A\|))$ with the second expression omitted at zero. Add $C\delta$ for motion of the projected roots. The lower bound via simultaneous endpoints and the interpolation examples have the correct sign and degree.

## Scope and status

The source scan counted 186 theorem environments among 317 theorem, lemma, proposition and corollary environments. All 3,042 literal ref and eqref uses resolved against local labels or explicitly imported prefixed labels. This checks label existence only. The audit includes the 21 top-level .tex files and excludes supplements, archived snapshots and research notes from these counts. The ledger at intake covered 271 results in 15 manuscripts, of which 144 were independent without a pending flag, 54 independent with dependency checks pending, 30 stale and 43 author only. Its coverage excludes the three discrete papers, both recovery papers and the free-operator paper. A stale flag indicates text changed, not a mathematical failure.

Eight targeted scripts passed through the runner, covering the new wedge calculation, cubic sampling, oblique estimates, hull channels, the one-sided cone, persistence, recovery by reflection and the zigzag bound. No paper source has been changed. The new deductions here remain proposals for independent review. In particular the arbitrary smooth variable-layer case remains open.

## Source inventory

Counts exclude commented material. The final column includes lemmas, propositions and corollaries.

| Manuscript | Theorems | Total results |
|---|---:|---:|
| [bsq_0_green_jacobi_inversion](../tex/bsq_0_green_jacobi_inversion.tex) | 16 | 27 |
| [bsq_0r_real_curves](../tex/bsq_0r_real_curves.tex) | 5 | 13 |
| [bsq_10_removing_singular_spectrum](../tex/bsq_10_removing_singular_spectrum.tex) | 5 | 9 |
| [bsq_11_prescribed_multiplicity](../tex/bsq_11_prescribed_multiplicity.tex) | 7 | 8 |
| [bsq_12_cells_zero_energy](../tex/bsq_12_cells_zero_energy.tex) | 8 | 11 |
| [bsq_1_weyl_trace](../tex/bsq_1_weyl_trace.tex) | 12 | 20 |
| [bsq_2_floquet_three_point](../tex/bsq_2_floquet_three_point.tex) | 8 | 25 |
| [bsq_3_ergodic_density_of_states](../tex/bsq_3_ergodic_density_of_states.tex) | 11 | 16 |
| [bsq_4_scattering_embedded](../tex/bsq_4_scattering_embedded.tex) | 3 | 12 |
| [bsq_5_recovery_nonuniqueness](../tex/bsq_5_recovery_nonuniqueness.tex) | 19 | 29 |
| [bsq_6_ballistic_transport](../tex/bsq_6_ballistic_transport.tex) | 10 | 22 |
| [bsq_7_odd_order](../tex/bsq_7_odd_order.tex) | 31 | 41 |
| [bsq_8_one_channel](../tex/bsq_8_one_channel.tex) | 5 | 11 |
| [bsq_9_point_spectra](../tex/bsq_9_point_spectra.tex) | 17 | 20 |
| [discrete_1_trigonal_green](../tex/discrete_1_trigonal_green.tex) | 5 | 6 |
| [discrete_2_return_moments](../tex/discrete_2_return_moments.tex) | 3 | 5 |
| [discrete_3_banded_return_germs](../tex/discrete_3_banded_return_germs.tex) | 8 | 19 |
| [isospectral_1_free_operator](../tex/isospectral_1_free_operator.tex) | 6 | 8 |
| [lead_1_unequal_channels](../tex/lead_1_unequal_channels.tex) | 2 | 7 |
| [recovery_1_spectral_curve](../tex/recovery_1_spectral_curve.tex) | 2 | 4 |
| [recovery_2_finite_gap](../tex/recovery_2_finite_gap.tex) | 3 | 4 |
