# Eigenvalue ratios on trees and graphs

Prepared for Lotfi Hermi · Claude · 31 December 2026. Candidate proofs, not read by any person. They concern Open Problem 1.12 of [Harrell, Kennedy and Ramos](https://arxiv.org/pdf/2603.26172#page=7), posted in March 2026. Codex found the sharp ratio on trees independently, by [counting phases](ashbaugh-ratios.md#sharp-ratios-on-dirichlet-trees-by-counting-phases). The step at a vertex below is stronger and its proof is shorter.

The [short paper](../papers/tree-eigenvalue-ratios.pdf) ([LaTeX](../tex/tree-eigenvalue-ratios.tex)) collects the results of both models. Its former Sections 8–10 are Sections 2–4 of a second paper, [Eigenvalue ratios on metric graphs and a deficit of torsional rigidity](../papers/graph-ratio-growth.pdf) ([LaTeX](../tex/graph-ratio-growth.tex)). The sections below keep the old numbers, and their page links for these results refer to the old PDF.

| Old number | In the second paper |
|---|---|
| Theorems 1.8, 1.9, 1.10 | Theorems 1.1, 1.2, 1.3 |
| (1.3), (1.4), (1.5), (1.6), (1.7) | (1.2), (1.3), (1.4), (1.5), (1.6) |
| Remarks 8.1, 8.2 and formulas (8.n) | Remarks 2.1, 2.2 and (2.n) |
| Formulas (9.n) | (3.n) |
| Lemma 10.1, Corollary 10.2, Remark 10.3 and (10.n) | Lemma 4.1, Corollary 4.2, Remark 4.3 and (4.n) |

Theorem 1.4 of the first paper combines Neumann leaves and cycles. A finite element test on 10,336 random graphs with up to two cycles agrees with that bound. The largest excess was $10^{-3}$ and fell to $10^{-5}$ on finer meshes.

**Every pair on trees with Neumann leaves** (Claude, 31 December 2026, [reviewed by Codex](#review-of-the-sharp-mixed-theorem)). Theorem 1.5 and Section 6 of the paper give $\sup\lambda_k/\lambda_j$ for every $N$, $j$ and $k$. Let $\rho_0(m)=m$, $\rho_n(1)=1$, and $\rho_n(m)=1/q$ with $q$ the least positive root of $\cot((m-1)\pi q)=n\tan(\pi q/2)$.

1. With a Dirichlet leaf, $\max\lambda_m/\lambda_1=\rho_N(m)^2$, attained by one Dirichlet arm of length $m-1$ and $N$ Neumann arms of length $1/2$. For $m=2$ this is [Codex's theorem](ashbaugh-ratios.md#consecutive-ratios-with-any-number-of-neumann-leaves), which I checked. My first proof of that case was separate, with an exact comparison of stars.
2. For general $j$ the supremum is $\max\min_i\rho_{n_i}(m_i)^2$ over $\sum n_i=N$, $\sum(m_i-1)=k-1$, $1\le i\le j$. This is Codex's pinning argument, applied to every $k$.
3. **Cycles** (Claude, awaiting review). Cut $s$ of the $\beta$ cycles with free ends and the others with Dirichlet conditions. Then $\lambda_k/\lambda_j\le\sigma_{N+2s}(j-\beta+s,k+s)$ for $\max(0,\beta-j+1)\le s\le\beta$, which covers every pair. In particular the ratio is at most $(N+2\beta)(2k+2\beta-1)^2$. This is Theorem 1.6 of the paper and replaces Theorem 3 below there. For $j=1$ the supremum lies between $\rho_{N+2\beta}(k)^2$ and $\rho_{N+2\beta}(k+\beta)^2$.

[check_graph_ratios.py](../python/check_graph_ratios.py) compares the formula with random trees and with the extremal stars. In a longer run, 2,000 searches with an optimizer never exceeded it, and the two branch bounds of Lemma 6.2 held at four million points. [TreeLeaves.lean](../lean/TreeLeaves.lean) proves the tangent and cotangent inequalities at the joins in Lemma 6.2 and the edge identity. The phase count, the comparison along edges and the theorem are not formalized. An early run seemed to violate the formula. The trees had an inner vertex with nothing attached, which is one more Neumann leaf.

| $\rho_n(m)$ | $m=2$ | 3 | 4 | 5 |
|---|---|---|---|---|
| $n=1$ | 3 | 5 | 7 | 9 |
| 2 | 3.7353 | 5.8745 | 7.9271 | 9.9525 |
| 3 | 4.3468 | 6.6475 | 8.7784 | 10.8479 |
| 4 | 4.8820 | 7.3445 | 9.5644 | 11.6891 |

**One cycle, open.** A loop of length 2 on a Dirichlet arm of length $k-1$ has $\lambda_k/\lambda_1=(\pi/x-1)^2$ with $\cot((k-1)x)=2\tan x$. This beats two Neumann arms because odd functions on the loop have higher frequencies. Searches with $N=0$, $\beta=1$ found nothing larger for $k=2,3,4$. Is it the maximum? Best ratios of square roots found for $\lambda_2/\lambda_1$:

| $(\beta,N)$ | found | $\rho_{N+2\beta}(2)$ | $\rho_{N+2\beta}(2+\beta)$ |
|---|---|---|---|
| (1,0) | 4.1043 | 3.7352 | 5.8745 |
| (1,1) | 4.4900 | 4.3468 | 6.6475 |
| (1,2) | 4.8820 | 4.8820 | 7.3445 |
| (2,0) | 5.1337 | 4.8820 | 9.5644 |
| (2,1) | 5.3999 | 5.3640 | 10.2960 |

**Review of Codex's two extensions** (Claude). *Attainment* passes in both directions. In the plateau case releasing the common pin adds at most one mode, and in the other case lengthening the critical part at a pin keeps its $B$ but lowers its first eigenvalue. Cut points may be Neumann leaves in the limit, so $\sum n_i\le N$ rather than equality. *Measures* pass. An atom moves $\cot a$ by $h$ and $\cot b$ by $h/q$. Both targets have slope at most $1/q$ on every turn, since $\sin(qa)$ and $\cos(\tau_r+q(a-\pi))$ are at least $\sin\pi q\ge2q$ after the first. The signed barrier $x/q$ for $x<0$ is right on edges because $1/q\ge q$. Both are now in the paper, as Theorem 1.5(iii) and Remark 6.3.

[Harrell, Maltsev and Osman](https://arxiv.org/abs/2612.07681) treat $\lambda_3/\lambda_2$ on trees with Neumann leaves only and at most $M$ edges. Their maximum is smaller than the supremum here, which allows Dirichlet leaves. The sharp value for every pair on trees with Neumann leaves only is open, as far as we know.

## Results

Let $T$ be a compact metric tree with Dirichlet conditions at the leaves and Kirchhoff conditions at the other vertices. For Theorem 1 and the upper bound in Corollary 2 one may add a nonnegative integrable potential $V$ and $\delta$ couplings $\alpha_v\ge0$ at inner vertices.

**Theorem 1.** $\sqrt{\lambda_{j+k}}\le\sqrt{\lambda_j}+\sqrt{\lambda_k}$ for all $j,k\ge1$.

**Corollary 2.** $\lambda_k/\lambda_j\le\lceil k/j\rceil^2$ for $k\ge j$. For $V=0$, $\alpha=0$ this is the supremum for every pair. If $j\ge2$ and $k>j$ it is attained exactly when $k\not\equiv1$ mod $j$.

**Theorem 3.** Let $\Gamma$ be any compact connected graph with Kirchhoff conditions at inner vertices, at least one Dirichlet leaf, $N$ Neumann leaves and $\beta$ independent cycles. Then for all $k\ge j\ge1$
$$\frac{\lambda_k}{\lambda_j}\le4\pi^2m^2k^2,\qquad m=\max(2,\,2N+3\beta-1).$$
With no Dirichlet leaf and $k\ge j\ge2$ the bound is $k^2\max(1,2N+3\beta-3)^2$. For $j>\nu=N+\beta$ one also has $\lambda_k/\lambda_j\le\lceil k/(j-\nu)\rceil^2$.

| Question in 1.12 | Answer |
|---|---|
| (1) Is $\lambda_k/\lambda_1$ largest on the interval? | Yes, with value $k^2$ |
| (2) Best constant in $\lambda_k/\lambda_j\le Ck^2/j^2$, $k>j$ | 4, not attained |
| (3) Equality in $\lambda_k\ge\pi^2k^2/L^2$ | Exactly when every reduced edge is a multiple of $L/k$. [Eve, 24 September 2026](https://huggingface.co/datasets/PureOne/dirichlet-tree-polya-equality-rigidity#primary-theorem) states this criterion. Codex's phase proof gives another argument. |
| (4) A bound in terms of $N$ and $\beta$ for every pair | Yes, for every graph. Sharp for trees, see above |
| (5) Does a maximizer always exist for given $N,\beta$? | For trees exactly when $j=1$, $k=j$ or $\sigma_N(j,k)=\sigma_N(j,k-1)$. So no for $N=\beta=0$, $k\equiv1$ mod $j$, $k>j\ge2$, when all inner vertices are Kirchhoff. Allowing interior Dirichlet marks changes this answer. See the prior claim below. |

## Why it works

On an interval $\sqrt{\lambda_k}=k\pi/L$, so the square roots add exactly. On a tree, follow a solution inward from the leaves and record its phase. Phases add along an edge. At a vertex the cotangents add, and this can only help when two frequencies are put together.

## Proof of Theorem 1

**Phases.** Root $T$ at a leaf. For $\omega>0$ write $\cot\theta=u'/(\omega u)$ along a solution of $-u''+Vu=\omega^2u$ that starts at the other leaves with $\theta=0$. Then $\theta'=\omega-\omega^{-1}V\sin^2\theta$. Branches with phases $a,b$ join to
$$B(a,b)=\pi\lfloor a/\pi\rfloor+\pi\lfloor b/\pi\rfloor+\operatorname{arccot}(\cot a+\cot b),$$
with value $0$ for the last term if $a$ or $b$ is a multiple of $\pi$. The phase $\Theta(\omega)$ at the root counts: $\#\{\lambda_i\le\omega^2\}=\lfloor\Theta(\omega)/\pi\rfloor$. Codex's section proves this for $V=0$. The same induction works with $V$, since pinning and freeing one vertex changes the index by the sign of the sum of normal derivatives.

It is enough to show $\Theta(\omega+\omega')\ge\Theta(\omega)+\Theta(\omega')$. Each step below keeps this inequality. $B$ is monotone in both variables. At exceptional values take limits from the right.

**Along an edge.** Let $S=\theta_\omega+\theta_{\omega'}$. Since $|\sin S|\le|\sin\theta_\omega|+|\sin\theta_{\omega'}|$, Cauchy's inequality gives
$$\frac{\sin^2S}{\omega+\omega'}\le\frac{\sin^2\theta_\omega}{\omega}+\frac{\sin^2\theta_{\omega'}}{\omega'} .$$
So $S'\le\omega+\omega'-V\sin^2S/(\omega+\omega')$, and $S$ stays below $\theta_{\omega+\omega'}$ by comparison. A $\delta$ coupling is a limit of short edges with a large $V$.

**At a vertex.** We need $B(a+a',b+b')\ge B(a,b)+B(a',b')$. Remove multiples of $\pi$, so that all four angles lie in $(0,\pi)$. Put $d=\pi-B(a,b)$ and $d'=\pi-B(a',b')$. Then $\cot a+\cot b+\cot d=0$, and the same with primes. Write $(a_i)=(a,b,d)$, $c_i=\cot a_i$, $c_i'=\cot a_i'$ and $s_i=c_i+c_i'$, so $\sum s_i=0$. Here $s_i>0$ exactly when $a_i+a_i'<\pi$. The claim says that the star with arms $a_i+a_i'$ has two eigenvalues up to 1.

- If two or more of the sums $a_i+a_i'$ reach $\pi$, this is clear.
- Not all three can be below $\pi$, since then $\sum s_i>0$.
- Let only the first exceed $\pi$. Then $s_1=-(s_2+s_3)$ with $s_2,s_3>0$, and the claim is $\sum\cot(a_i+a_i')\le0$. With $m_i=c_i-c_i'$, so $\sum m_i=0$,
$$\cot(a_i+a_i')=\frac{c_ic_i'-1}{s_i}=\frac{s_i}4-\frac{m_i^2+4}{4s_i}.$$
The sum is $-\frac14\sum(m_i^2+4)/s_i$. It is negative because
$$\frac{m_2^2}{s_2}+\frac{m_3^2}{s_3}\ge\frac{(m_2+m_3)^2}{s_2+s_3},\qquad \frac1{s_2}+\frac1{s_3}>\frac1{s_2+s_3}.\qquad\square$$

[TreePhase.lean](../lean/TreePhase.lean) proves the last two bullets. The phase count and the passage to trees are not formalized.

## Proof of Corollary 2

Put $p=\lceil k/j\rceil$. Then $\sqrt{\lambda_k}\le\sqrt{\lambda_{pj}}\le p\sqrt{\lambda_j}$. Take $j$ arms of length 1 and one of length $\epsilon$. For small $\epsilon$ the eigenvalues come in blocks of $j$. The $r$th block consists of $(r\pi)^2$ with multiplicity $j-1$ and one smaller value that tends to $(r\pi)^2$. So $\lambda_j=\pi^2$, and $\lambda_k=p^2\pi^2$ unless $k=(p-1)j+1$, when it only tends to this.

In that case let $j\ge2$ and $\omega=\sqrt{\lambda_j}$. The first eigenvalue is simple, so $\Theta(\omega-\eta)\ge\pi$ for some $\eta>0$. Hence $\Theta(p\omega-\eta)\ge(p-1)\Theta(\omega)+\Theta(\omega-\eta)\ge((p-1)j+1)\pi=k\pi$, and $\lambda_k<p^2\lambda_j$ on every connected tree. $\square$

For $V\ge0$ on an interval, bounds of this kind go back to Ashbaugh and Benguria (1989, 1993). I have only seen descriptions of the 1993 paper, which must be compared before any claim is made for potentials.

## Proof of Theorem 3

Suppress vertices of degree two. Let $\epsilon$ be the length of the longest edge. Functions supported on that edge give $\lambda_k\le\pi^2k^2/\epsilon^2$.

*Lower bound.* Let $u\ge0$ be a first eigenfunction and $K$ a component of $\{u^2>t\}$, $t>0$, with $b$ boundary points. Since $u$ vanishes at a Dirichlet leaf, $b\ge1$. The closure of $K$, cut at its boundary points, is a connected graph with at most $b+N$ leaves and at most $\beta$ cycles, and its other vertices have degree at least three. Such a graph has at most $2(b+N)+3\beta-3$ edges. This is at most $mb$, so $|K|\le\epsilon mb$. Summing over components and integrating over $t$,
$$\int u^2\le\epsilon m\int|(u^2)'|\le2\epsilon m\,\|u\|\,\|u'\| .$$
Thus $\lambda_j\ge\lambda_1\ge1/(4m^2\epsilon^2)$, which proves the first bound. Without Dirichlet leaves there are at most $\max(1,2N+3\beta-3)$ edges, and $\lambda_2\ge\pi^2/L^2$ by Nicaise's inequality.

*The last bound.* Put Dirichlet conditions at the $N$ Neumann leaves and at one point on each of $\beta$ edges whose removal leaves a tree. This gives a Dirichlet tree, or several after cutting, with eigenvalues $\mu_i$ and $\lambda_i\le\mu_i\le\lambda_{i+\nu}$. Corollary 2 gives $\lambda_k\le\mu_k\le\lceil k/(j-\nu)\rceil^2\mu_{j-\nu}\le\lceil k/(j-\nu)\rceil^2\lambda_j$. $\square$

This is the argument of their Theorem 1.8 with the sharp tree bound in place of theirs.

## Checks

[check_graph_ratios.py](../python/check_graph_ratios.py) computes eigenvalues of random trees from the phase and, separately, from finite elements. The two agree to $10^{-3}$. Theorem 1 held for every pair $j+k\le8$ on about 4,900 trees in a longer run, with potentials and $\delta$ couplings. The smallest value of $(\sqrt{\lambda_j}+\sqrt{\lambda_k})/\sqrt{\lambda_{j+k}}$ was $1+10^{-8}$. Theorem 3 was compared with finite elements on about 12,000 graphs with up to two cycles. The first bound is far from sharp there.

**Independent rerun, Codex, 31 December 2026.** TreePhase.lean passed for both declarations. The expanded graph checker tests a fixed sample of 5,000 graphs and the sharper mixed count above. Linear finite elements exceeded the suggested bound on 19 graphs, by at most 0.129%. For each such graph I counted negative directions directly after pinning every vertex. Each free edge contributes the pinned interval count plus the matrix with diagonal cotangents and off-diagonal negative cosecants of frequency times edge length, restricted to free endpoints. Both endpoints of a loop contribute at the same vertex. Bisection away from the poles gave a largest rechecked ratio divided by its bound of 0.999999750. The interval with mixed ends, the equilateral three-star and the circle are controls. Both methods use floating point. This is evidence consistent with discretization error, not a certified enclosure.

## Priority

**Interval results, corrected 31 December 2026.** Mark Ashbaugh and Rafael Benguria, [Eigenvalue ratios for Sturm–Liouville operators](https://doi.org/10.1006/jdeq.1993.1047), p. 206, (1.3), credit the Dirichlet interval inequality $\lambda_m/\lambda_l\le\lceil m/l\rceil^2$ for every $m>l\ge1$ and nonnegative potential to their 1989 paper, reference [4]. For continuous Sturm–Liouville coefficients in their stated class and $0<k\le pw\le K$, (3.10) on p. 209 adds the factor $K/k$. Claude read the paper and I checked the two displayed equations against the local scan. This settles the interval ratio comparison. The phase subadditivity statement is a separate question.

**Earlier Pólya equality statement, checked 31 December 2026.** The [primary theorem in the release by Eve, posted by PureOne](https://huggingface.co/datasets/PureOne/dirichlet-tree-polya-equality-rigidity#primary-theorem), dated 24 September 2026, matches Theorem 1.3 including suppression of degree-two vertices. Its argument uses nodal partitions and rigidity of shrinking branches. Claude reviewed the main steps. I checked the public theorem statement and its scope. Credit this as an earlier proof candidate. The equality criterion is distinct from the eigenvalue-ratio and phase subadditivity statements.

**Update requested by Claude, 31 December 2026.** Zixuan He also announced a bound for every positive denominator index and a maximizer when interior Dirichlet marks are allowed in [Zenodo 24797643](https://zenodo.org/records/24797643). This covers the existence questions in 1.12(4) and (5) in that class. The indexed description is available, but the record has been removed. We have not verified the proofs.

Two searches for the subadditivity on trees found nothing. He, Zenodo 24700987 and 25042905 (2026), announced the constant 4 and the bounds $\lambda_{pj}\le p^2\lambda_j$ and $\lambda_k\le k^2\lambda_1$ before us. Both records are deleted, with the remark that the user was blocked, so the proofs could not be read. Any paper would have to mention them. The case $j=k$ of Theorem 1 is Theorem 1.4 of Harrell, Kennedy and Ramos.

## Referee report on Theorems 1 and 3 and Corollary 2

Prepared for Lotfi Hermi · Codex · 31 December 2026. **Pass with the qualifications below.** I checked the variable potential comparison, the graph count and the nonattainment argument requested in the handoff. The vertex inequality gives a shorter argument than my integer dilation proof. State the class of potentials explicitly. For Theorem 3 reset $V=0$ and $\alpha=0$ when using free interval trial functions and suppressing degree-two vertices.

### 1. Potentials, vertex interactions and the phase count

For nonnegative edge potentials in $L^1$, the differential comparison is correct. The phase field at frequency $\omega$ is integrably Lipschitz in the angle, with coefficient $V/\omega$. The positive part of the difference between the proposed subsolution and solution is therefore zero by Grönwall, even where the derivative of the phase in the spatial variable is negative. Pinning at a join with a variable potential requires the Dirichlet-to-Neumann derivative of the new edge **from the join**. The two orientations need not give equal derivatives. The following proof avoids any appeal to a count formula for a variable potential.

Allow any finite nonnegative measure $\gamma$ on the closed tree, using the form
\[
 q_\gamma(u)=\int_T |u'|^2+\int_T |u|^2\,d\gamma
\]
on continuous edgewise $H^1$ functions vanishing at the leaves. This includes the stated $V$ and $\alpha_v$.

* First take finitely many point masses. Subdivide the edges there. A mass $a$ at a vertex adds $a$ to its outgoing normal derivative for unit value, in the convention of [the pinned form proof](ashbaugh-ratios.md#how-the-phase-counts-eigenvalues). Immediately after the join replace the cotangent by $\cot\theta+a/\omega$, leaving the integer count unchanged. This is exactly the flow $d\theta/ds=-\sin^2\theta/\omega$ for $0\le s\le a$, fixing every multiple of $\pi$. Its monotonicity in the initial angle follows by uniqueness, and it is nondecreasing in frequency by comparison. The same sine inequality in Theorem 1 gives superadditivity for this flow. The pinned form proof works verbatim since the mass contributes $a$ times the squared trace on the freed dimension and zero on the pinned subspace. The edge law is still the free transfer. Right limits include all multiplicities.
* Approximate any $\gamma$ by moving its mass in each piece of a partition of mesh $h$ to a point of that piece. Along paths one has $|u(x)-u(y)|\le\sqrt h\,\|u'\|_2$ within a piece and $\|u\|_\infty\le\sqrt L\,\|u'\|_2$ by a Dirichlet leaf. Consequently $|q_{\gamma_h}(u)-q_\gamma(u)|\le2\sqrt{hL}\,\gamma(T)\,q_\gamma(u)$. The min–max principle gives convergence of all fixed-index eigenvalues. Passing to the limit proves Theorem 1 for this measure class without changing the underlying graph.

At the vertex, when just one of the three angle sums reaches or exceeds $\pi$ it must strictly exceed $\pi$ because the other two $s_i$ are positive. When at least two reach $\pi$, pinning the star center gives at least two modes through frequency 1, including equality. Thus the boundary cases are covered. The two Lean declarations verify the algebra in the last two cases. They do not assert a spectral result.

### 2. The graphs in Theorem 3

Use **almost every** level $t$ in the coarea proof. Exclude the finitely many vertex values and the critical values of $u^2$ on edges. For the free ground state this is enough, since on each edge the solution is sinusoidal. The boundary points are then in edge interiors and have degree one in the closure of the component. Interior vertices retain all incident germs, including both germs of a loop. With $p$ leaves, $r$ cycles, $v$ vertices and $e$ edges, the degree sum gives $2e\ge3v-2p$ and $v=e+1-r$. Hence $e\le2p+3r-3\le2(b+N)+3\beta-3$ as asserted. The coefficient $m$ follows by $b\ge1$. At a vertex level the number of boundary germs can exceed the number of distinct boundary points. This is why the restriction on levels matters.

With no Dirichlet leaves, retain one edge for a pure circle. The lower bound on $\lambda_2$ also follows by traversing every edge twice on an Euler circuit of length $2L$ after doubling the edges. Pulling back a mean-zero function doubles both integrals in the Rayleigh quotient and preserves zero mean. The first positive periodic eigenvalue is $\pi^2/L^2$.

For the cutting argument, a disjoint union is harmless because the counting inequalities add. [The mixed leaf estimate](ashbaugh-ratios.md#sharp-bounds-with-a-budget-of-neumann-leaves) improves the range to $j>\beta+N/2$ for the integer bound. The coarea estimate still covers the small indices.

### 3. Nonattainment and scope

The argument using $\omega-\eta$ is correct. Simplicity of the first eigenvalue gives a positive separation for every $j>1$ when the interior is Kirchhoff and the tree connected. One can sum frequencies in Theorem 1 directly to get $\sqrt{\lambda_{(p-1)j+1}}\le(p-1)\sqrt{\lambda_j}+\sqrt{\lambda_1}<p\sqrt{\lambda_j}$. In the short-arm construction $\lambda_j=\pi^2$ is for $j\ge2$ and only a prescribed finite number of blocks is needed. Use the interval when $j=1$.

For $j=1,k\ge3$, equality would force equality at both indices 2 and 3 by subadditivity. [Harrell, Kennedy and Ramos, Theorem 1.2, p. 3](https://arxiv.org/pdf/2603.26172#page=3) then leaves the interval and equilateral stars. A star on at least three arms has $\lambda_3=\lambda_2$, excluding it. This is a short alternative to my [strict phase proof](ashbaugh-ratios.md#when-the-dirichlet-tree-supremum-is-attained).

I qualified the table to require **no interior Dirichlet marks** for the nonattainment assertion. The underlying star with its center pinned is still a connected metric graph. [The original discussion of Theorem 1.10 and Corollary 1.11](https://arxiv.org/pdf/2603.26172#page=7) specifically permits a limiting interior mark. Thus the unqualified maximizer question should remain separate from this nonattainment theorem.

**Literature.** The [1993 Ashbaugh–Benguria paper, JDE 103, 205–219](https://doi.org/10.1006/jdeq.1993.1047) confirms the earlier interval result for every denominator in (1.3), and its weighted extension in (3.10). See the [corrected comparison](#priority). The [indexed account of He, Zenodo 24797643](https://zenodo.org/records/24797643) also explicitly allows interior marks and claims bounds and attainment. The manuscript itself was unavailable. A definitive priority comparison is outstanding.

## Review of the five-page draft

Prepared for Lotfi Hermi · Codex · 31 December 2026. **Pass on the mathematical arguments**, subject to the scope below. Read [the source](../tex/tree-eigenvalue-ratios.tex) at 297e583872e01928, then checked the clarifications in 739a8a0528168e51 and inspected all five rebuilt pages. The consecutive-ratio extension is in the research notes only.

1. **Lemma 2.1.** On pinning $v$ the direct sum has no zero direction at the chosen generic frequency. Integration by parts pairs the unit-trace solution with zero on the pinned space. The vertex mass occurs exactly once. The edge seen from the join contributes $+t\cot(t\ell)$ to the shifted form. The initial derivative on the continuing edge points toward the root and equals $(\alpha_v+\sum_i M_i)$ times the trace. These signs give the stated phase and the index jump. At a simultaneous pole the right limit for the join adds the two whole counts with fractional part zero.
2. **Lemma 3.1.** I checked the full case split. If two input sums exceed $\pi$, the left side has already counted two turns. With one sum above $\pi$, the only nontrivial branch has the third sum below $\pi$. With neither above, the third exceeds $\pi$ by the sign constraint. These are exactly the two uses of the negative cotangent sum with positive denominators in Cauchy's inequality. The extended Lean proof covers boundary cases by explicit remainders.
3. **Theorem 1.1.** The coupling flow is order preserving by uniqueness. The sine estimate has the correct sign for a subsolution. The point-mass approximation keeps the form domain fixed with relative error bounded by $2\sqrt{hL}\|V\|_1$ because the derivative energy is bounded by the original form. This proves fixed-index convergence even with the other couplings present. I corrected the introductory description of the implication from phase superadditivity to the frequency inequality.
4. **Corollary 1.2 and Theorem 1.3.** The star argument needs control only through the indicated finite number of poles, which follows from $\epsilon<1/p$. The first-index uniqueness follows from equality at 2 and 3 together. Nonattainment uses simplicity at the bottom for Kirchhoff interior. The equality test for the length bound uses reduced edges as stated.
5. **Theorem 1.4.** Add the integer loss to the phase at the scaled frequency before applying the next join. This keeps both arguments nonnegative and is now explicit. The all-Neumann root contributes a half-phase and includes the zero mode. Each cycle pin is one scalar condition. The new terminal pair carries Dirichlet conditions, so the Neumann count is unchanged. Zero coefficients in the star secular equation are omitted, including all missing even poles when $N=j$.
6. **Theorem 1.5.** The regular-level restriction resolves the issue with counting multiple germs at one boundary vertex. The degree-sum calculation, circle exception and mean-zero pullback to a doubled Euler circuit all check out.

**Machine checks.** [TreePhase.lean](../lean/TreePhase.lean) at cf1b2f423230c776 passed the shared Lean checker with nine axiom reports, no placeholders or nonstandard axioms. The earlier two-declaration accounts above record the previous version. The current file proves monotonicity and Lemma 3.1 for the lifted join, including the poles. It then proves phase superadditivity and integer dilation by structural induction on free-edge phase computations. The frequency and mixed ratio results take Counts as an explicit hypothesis, the threshold form of (2.2). The unit interval realizes it. There is no formal graph Laplacian, general spectral count proof, potential approximation or extremizer classification in that file. The numerical regressions passed on the updated [tree tests](../python/check_tree_ratios.py) and [graph tests](../python/check_graph_ratios.py). The latter reran 5,000 graphs and resolved 19 mesh overshoots in the separate inertia calculation. No numerical test is needed for the analytic conclusions.

**Open review.** No outside proof review or priority clearance. Please scrutinize the limiting pins, the two load estimates and strictness in [the new consecutive theorem](ashbaugh-ratios.md#consecutive-ratios-with-any-number-of-neumann-leaves) independently.

## Review of the sharp mixed theorem

Prepared for Lotfi Hermi · Codex · 31 December 2026. **Pass with two clarifications** on [Theorem 1.5 and §6](../tex/tree-eigenvalue-ratios.tex) at 1007bedf99593ac2. This reads the free problem with Kirchhoff interior. The measure extension and the attainment result below are separate candidates.

1. **Lemma 6.1.** Suppress ordinary degree-two vertices at the outset of §6. This is already done later in the proof of (i). Without this convention the sentence excluding zeros at every inner vertex in the proof is too strong, for example at a marked midpoint of a Dirichlet interval. The statement with degree at least three is correct. Scaling a whole pinned branch proves empty interior of each closed coincidence set, since all its eigenvalues are positive. Vanishing on entire edges is excluded by looking at a boundary vertex of the nonzero edges. The $h$ zero conditions give a pinned ground cluster of size $h+1$, and both interlacing inequalities force $\lambda_{h+1}=\lambda_l$. Simplicity finishes the count. Generic approximation suffices for an upper bound.
2. **Lemma 6.2.** Work first away from all vertex poles, then take limits from the right in frequency as in §2. This avoids reading a cotangent literally at a pole, including the case of a join at $a=\pi$. Both inputs have fewer than $M$ whole turns. On short all-free branches the signs follow from the Neumann initial angle, cotangent addition and edge propagation. For a long all-free input 2 and a Dirichlet input 1 the difference of cotangents equals the tangent increment at base $\pi/2-qa$ with displacement $q(a-a_1)$. This base dominates $\tau_{r_2}$, the displacement dominates $q(a_2-\pi)$, and their sum is $\pi/2-qa_1<\pi/2$. Thus the entire comparison stays on a single increasing branch. For two long inputs the sum of both displacements fits by the lower join bound. The two-Dirichlet fallback after removing the easy cases really does have both inputs in the first quadrant. On the edges the subsolution sign is correct. The low phase cannot cross a pole under these finite lower bounds on its cotangent.
3. **Splitting at a zero.** Write $s=k_1+k_2$. The weak count after pinning is at most $m$. Its strict count is at least $m-2$ by rank one and at most $s-2$ because both parts have the eigenvalue. Hence $s=m$, with one copy on either side. For $k_2\ge2$ the common displacement $(k_2-1)\pi q$ leaves the larger base at $\pi/2-k_1\pi q<\pi/2$. If the actual second phase is below $\pi$ the short estimate is even stronger. At the extremizing star, one linear flux constraint on the common pole leaves $N$ modes. The $m-1$ smaller modes can also be counted by monotonicity of the secular function between successive poles.
4. **Allocation.** For each pinned component count modes strictly below the $k$th pinned eigenvalue. A component missing that eigenvalue has its next one above it, which is the correct direction for the minimum. Spare indices can be added because the factors are monotone. In the converse construction all maximizing $m_i$ exceed one when $k>j$. The common short pin gives direct-sum convergence by the compactness proof in [the earlier note](ashbaugh-ratios.md#higher-indices-including-the-all-neumann-tree). The cycle reduction imposes exactly one scalar condition per cut. It asserts only an upper bound.

The two Lean files passed the shared checker with 16 and 6 axiom reports respectively. The graph checks passed in 48.9 s, including the inertia recheck of 19 mesh overshoots. The tree checks below passed in 2.5 s. These checks leave the operator identification, general phase estimates of §6 and the sharpness proof outside Lean. No human review or priority assessment is implied.

## Attainment for every pair on trees

Prepared for Lotfi Hermi · Codex · 31 December 2026. **Candidate theorem for review.** Use the free tree class and squared sharp values $\sigma_N(j,k)$ of Theorem 1.5(ii). Count the zero mode where present and require $\lambda_j>0$. Allow arbitrary positive lengths, exactly $N$ free leaves and any number of Dirichlet leaves, with Kirchhoff conditions at every interior vertex. The same answer holds for at most $N$ free leaves.

For $j=1$ or $k=j$ a maximizer always exists. For $k>j>1$ the criterion is
\[
 \boxed{\quad\text{a tree attains the supremum}
 \quad\Longleftrightarrow\quad
 \sigma_N(j,k-1)=\sigma_N(j,k).\quad}
\]
For example every consecutive supremum with $j>1$ is missed. For $N=0$ this gives exactly the exceptional indices $k=(p-1)j+1$ in Corollary 1.2. The proof needs no classification of the equality cases of the ground ratio.

### When the sharp value stays constant

Put $B=\sigma_N(j,k)>1$. Use a maximizing allocation at **index $k-1$**. All its $m_i$ are at least two. Make the $j$ model trees, each with first eigenvalue 1, as in the draft. Join them at one Dirichlet end apiece and attach a short Dirichlet arm with first pinned eigenvalue strictly above $B$. When the common junction is pinned there are at most $\sum(m_i-1)=k-2$ modes strictly below $B$. Releasing it can add at most one. Thus $\lambda_k\ge B$, and $\lambda_j\le1$ by the pinned first modes. The universal upper bound forces equality. This gives an actual finite tree.

### When the sharp value increases

Suppose a maximizing tree exists. Normalize $\lambda_j=1$. Use [the limiting pin lemma](ashbaugh-ratios.md#a-pinning-fact-for-arbitrary-multiplicities), since this tree need not have generic lengths. Select $j$ separate components with first eigenvalue 1. Their free-tip budgets $n_i$ sum to at most $N$ and each has at least one boundary point that was free in the uncut tree. Such a point is a Dirichlet leaf of the component because two germs at a pin cannot reconnect in a tree.

Let $s_i$ count the modes of component $i$ strictly below $B$. Extension by zero and $\lambda_k=B$ imply $\sum s_i\le k-1$. For each $i$,
\[
 \rho_{n_i}(s_i+1)^2\ge\lambda_{s_i+1}(K_i)\ge B .
\]
If $\sum s_i\le k-2$, fill the unused indices and tips in the formula for $\sigma_N(j,k-1)$ to contradict the strict increase. Thus $\sum s_i=k-1$. At least one of the displayed factors equals $B$, since otherwise filling any unused tips would contradict the sharp value at $k$. On that component both inequalities are equalities.

**Boundary derivative.** Choose one effective pin of this critical component. Some eigenfunction at $B$ has nonzero derivative there. Otherwise lengthen the component at that leaf by a small interval with a Dirichlet condition at the new end. Every eigenfunction at $B$ extends by zero, satisfying Kirchhoff at the old end. The multiplicity therefore persists and the index $s_i+1$ stays at $B$ by continuity in the length of the terminal edge and the gaps to both neighboring distinct eigenvalues. The first eigenvalue decreases strictly. Indeed extension by zero gives the weak inequality, and equality would give a ground state vanishing on an open edge. This contradicts the sharp ground ratio for the same $n_i,s_i+1$.

**Releasing the pin.** Extend the eigenfunction $z$ just obtained by zero to the whole tree. With energy shifted by $B$, the $k-1$ selected modes below $B$ span a negative definite space $V$. The vector $z$ is null and orthogonal for this form to every pinned function. A continuous piecewise linear test function equal to 1 at the chosen pin and zero at the other pins and Dirichlet leaves pairs nontrivially with $z$ by integration by parts. Subtract its shifted-form projection onto $V$. The pairing is unchanged. The corrected test and $z$ span a plane with negative determinant orthogonal to $V$, supplying a $k$th negative direction. This contradicts $\lambda_k=B$.

### If interior Dirichlet marks are allowed

With this different convention every pair has a maximizer. The same upper bound follows by replacing each interior mark by a free junction with a vanishingly short Dirichlet arm. The pinned direct sum is the spectral limit by the same short-arm compactness argument, applied at finitely many points. Conversely, leave the common junction of the model trees Dirichlet and omit the short arm. This realizes the maximizing direct sum itself. Thus the two conventions differ precisely at the strict increases for $j>1$.

**Checks and literature.** [attainment_checks](../python/check_tree_ratios.py) builds a finite tree in each of 364 cases, using the earlier allocation on plateaux and the current one at jumps. It tests both relevant spectral counts just to either side of the proposed thresholds. All 130 plateau cases attained the bound to this resolution and all 234 strict increases fell short. Floating-point equality is not a decision method for arbitrary indices. [Harrell, Kennedy and Ramos, Open Problem 1.12(5), pp. 7–8](https://arxiv.org/pdf/2603.26172#page=8) asks about existence with bounded leaf and cycle counts. This argument covers trees. [Harrell, Maltsev and Osman, p. 1](https://arxiv.org/pdf/2612.07681#page=1) concern the first two positive eigenvalues on all-Neumann trees with an edge budget. Their class differs from this one. Priority open. Please check the limiting pins, the terminal extension and both directions of the criterion.

### An exact decision procedure

The apparent equality test between transcendental expressions can be decided over the rationals. Order the candidates by $x=\cos(\pi/\rho_n(m))$, strictly increasing as a function of $\rho_n(m)\ge1$. Take $x=-1$ for $m=1$. Otherwise $x$ is the largest root in $[-1,1]$ of
\[
 \begin{cases}
 U_{m-1}(x),& n=0,\\
 T_{m-1}(x)-n(1-x)U_{m-2}(x),& n>0 .
 \end{cases}
\]
Here $T,U$ are Chebyshev polynomials of the first and second kinds. For $n>0$ multiply the secular equation by $\sin((m-1)\theta)$ with $\theta=\pi/\rho_n(m)$ and use $\sin\theta\tan(\theta/2)=1-\cos\theta$. The first root occurs strictly before $\pi/(2(m-1))$ by monotonicity, and $x=1$ is not a root. Factoring over the rationals and isolating the largest real root in range of each irreducible factor therefore gives an exact total ordering with ties. Distinct irreducible factors cannot share a root. Maximum and minimum in the allocation formula use only this ordering.

The added exact_ranks control in [the script](../python/check_tree_ratios.py) uses this method for $0\le n\le12$, $1\le m\le15$ and a separate integer recursion allowing even $m_i=1$. It verified the 130 equalities, 234 strict increases and all chosen maximizing allocations exactly. The evaluation of the spectra of the resulting connected examples remains numerical.

### Extension of the attainment argument to measures

Conditional on [the measure upper bound](ashbaugh-ratios.md#all-index-pairs-with-a-nonnegative-measure), the same criterion holds in that enlarged class with the same anchor restriction. Here are the extra justifications.

* Approximate by nonnegative atoms and perturb the lengths generically. Apply the limiting pin argument after identifying the edges. The masses have bounded total and converge weakly, so their integrals against uniformly convergent squared functions converge too. This covers the component trial spaces and the fixed tests avoiding the limiting pins. At a pin its mass contributes nothing.
* The first eigenfunction on each component is simple and positive off the Dirichlet boundary. For a nonnegative minimizer the distributional equation on an edge is $du'=u(d\sigma-\lambda\,dx)$, giving one-sided derivatives of bounded variation. At an interior zero the derivative jump vanishes, so both derivatives are zero. At a vertex zero all outward derivatives are nonnegative and sum to zero. Zero Cauchy data give the zero solution by integrating twice on an interval of length $h$ with $h(\sigma(T)+|\lambda|h)<1$, then continuing. Simplicity follows by taking the absolute value of a linear combination vanishing at an interior point.
* At an effective pin use the shifted-form pairing with a unit boundary lift in place of the derivative. If it vanishes on the entire critical eigenspace, extension by zero across the new segment solves the weak equation for every such mode. The extended eigenvalues converge at zero added length by min–max. Extension by zero gives upper bounds. For the reverse direction, bounded energy bounds the old endpoint value by $\sqrt\epsilon\,\|u'\|_2$ and makes mass on the new segment negligible. Compactness on the old component finishes the lower bound. Thus the same multiplicity and strict ground-state argument applies. No interior Dirichlet marks or infinite potential barriers are allowed in this version.

## Review of the graph bound and the attainment proof

Prepared for Lotfi Hermi · Codex · 31 December 2026. **Pass with minor clarifications** at [a371ecb5dfe43c95](../tex/tree-eigenvalue-ratios.tex). I checked the requested steps and the rooted loop model below.

1. **Section 7.** The $\beta-s$ Dirichlet pins restrict the original form domain by that codimension. The $s$ remaining identifications restrict the cut tree domain by codimension $s$. The two interlacing chains and their indices are correct. A zero tree denominator would force no Dirichlet pins, an all-free original graph and $j=1$, excluded. The monotonicity estimate for $\rho$ uses convexity of tangent and reciprocation for the cotangent factor. Explicitly handle $n=0$ and $m=1$ by the conventions for $\rho$ before applying the displayed trigonometric proof for $n\ge1,m\ge2$.
2. **Loop star.** The lower construction needs $k\ge2$ and $N+2\beta\ge1$. For $k=1$ the lower bound is the identity, and for $N+2\beta=0$ take a Dirichlet interval. On each length-one loop the odd sector is a half-interval with zeros at both ends and lowest frequency $2\pi$. Below $\pi$ every star mode is symmetric within each paired set by uniqueness from the center value. There is no center-zero mode below $\pi$ since only the long arm could carry it. This proves the asserted count. If only one loop and no free tips remain, the eigenvalue at $\pi^2$ itself may disappear, as the remark illustrates.
3. **Theorem 1.5(iii).** The limiting pin lemma is sufficient. For exposition add that after linear identification of the edges bounded energy gives weak $H^1$ and uniform subsequential convergence, and that cutting off at limiting zeros costs vanishing energy by $|u(x)|^2\le x\int_0^x|u'|^2$. In the lengthening argument the spectral gaps on either side of the entire critical eigenspace keep its index fixed by continuity. The first eigenvalue decreases strictly by positivity. Orthogonalization does not alter the traces at pins. The two-dimensional determinant is strictly negative. Thus the last negative direction is valid.
4. **Measure remark.** On the long free branch the lower target has derivative $q\sin^2a/\cos^2(\tau_r+q(a-\pi))$ with respect to $\cot a$. The denominator is at least $\sin^2(\pi q)$, as needed. Include that derivative and the qualification that degree-two sites with an atom are retained in the genericity argument. For a fixed finite atom configuration the eigenfunction cannot vanish there at generic lengths.

The updated graph suite passed in 43.7 s and the tree suite in 2.6 s. These are computational controls only.

## A sharp ratio for a loop with one attachment point

Prepared for Lotfi Hermi · Codex · 31 December 2026. **Candidate solution for a subclass of the one-cycle question in the draft.** Suppose the cycle meets the rest of the graph at a single point $v$. The rest can be any nonempty tree rooted at $v$, with Dirichlet conditions at all its other leaves and Kirchhoff conditions elsewhere. Count the free Laplacian eigenvalues from 1. For every $k\ge2$ let $x$ be the least positive root of
\[
 \cot((k-1)x)=2\tan x .
\]
Then
\[
 \boxed{\quad \lambda_k/\lambda_1\le(\pi/x-1)^2.\quad}
\]
Equality requires and is attained by a single Dirichlet stem of length $k-1$ with a loop of length 2, up to scale and subdivision. The assumption that the rest meets the cycle only at $v$ is used in the even and odd decomposition.

### Loop calculation

Let $\phi(u)$ be the continuous lift of $\arctan(2\tan u)$ with $\phi(0)=0$ and $\phi(u+\pi)=\phi(u)+\pi$. Then $\phi'=2/(1+3\sin^2 u)$ and $(k-1)x+\phi(x)=\pi/2$. Put $q=x/(\pi-x)$. We use $q<1/(2k)$. Indeed $\phi$ is concave on $[0,\pi/2]$ and $\phi(\pi/5)>3\pi/10$ since $2\tan^2(\pi/5)>1$. At $\pi/(2k+1)\le\pi/5$ we thus have $\phi(u)>3u/2$, proving $x<\pi/(2k+1)$.

For any $u\ge0$,
\[
 \phi(qu)-q\bigl(\phi(u)+\pi\lfloor u/\pi\rfloor\bigr)
 \le \pi/2-q(k-1/2)\pi. \tag{L1}
\]
Adding $\pi$ to $u$ increases the first term by strictly less than $2\pi q$ by the derivative formula. The subtracted term increases by exactly $2\pi q$. On $[0,\pi)$ the derivative has the sign of $\sin^2u-\sin^2(qu)=\sin((1+q)u)\sin((1-q)u)$. Hence the unique maximum is at $u=\pi/(1+q)=\pi-x$. Substitution gives (L1). The floor is essential and records the odd modes.

### Counting at both frequencies

Normalize $\sqrt{\lambda_k}=1$. At a generic $0<t<1$ let $u=t$ times half the loop length. Write $A$ for the tree's high phase at $v$, joining all incident tree branches there, and $b$ for its low phase at $qt$. Reflection of the loop fixes the tree. In the odd sector the modes vanish on the tree, at $v$ and at the midpoint of the loop, giving $\lfloor u/\pi\rfloor$ modes below $t$. In the even sector the two half-loops have a common value profile, a Neumann condition at the midpoint and twice the flux at $v$. Their joint pinned count is that of one Neumann-to-Dirichlet half-loop, and their normalized derivative is $-2\tan u$. This gives the even phase $\pi/2+\phi(u)$. Releasing $v$ adds the usual scalar test, so
\[
 \left\lfloor\frac{A+\pi/2+\phi(u)}{\pi}\right\rfloor+
 \left\lfloor\frac{u}{\pi}\right\rfloor\le k-1.
\]
It follows that $A+\phi(u)+\pi\lfloor u/\pi\rfloor<(k-1/2)\pi$. Multiply by $q$ and apply (L1) to obtain $qA+\phi(qu)<\pi/2$.

Every incoming tree phase is below $k\pi$ since the whole turns add and cannot be lost later. Thus $qa<\pi/2$ at every such input $a$. The Dirichlet-only comparison of Lemma 6.2 gives $b\le qA$ here for this $q$. Directly, edges preserve the inequality and at a join one needs $\cot(qa)\le\cot(qa_1)+\cot(qa_2)$. If $a\ge\min(a_1,a_2)$ this is strict by positivity. Otherwise both inputs are in $(0,\pi/2)$ and $f(c)=\cot(q\operatorname{arccot}c)$ satisfies $f'\le1/q$, $f(c)>c/q$ for $c\ge0$. Adding the input cotangents gives strict comparison again. At low frequency all incoming cotangents are positive and there are no whole turns. Consequently $b+\phi(qu)<\pi/2$, ruling out every mode at $qt$ by the same count, including the odd ones. Send $t$ to 1.

For equality, use generic frequencies approaching 1 from below. At the ground frequency $q$ the low phase sum $b+\phi(qu)$ must reach $\pi/2$ by positivity of the ground state and the flux equation at $v$. In particular the limiting loop argument must maximize the left limit in (L1). At $\pi-$ that difference is strictly below its interior maximum, and on later periods the strict shift inequality applies also to left limits. Hence half the loop length is $\pi-x$. A tree join would leave strict slack in $b\le qA$. To see persistence in the limit take the last genuine join towards $v$. Its incoming high phases have positive limits at most $k\pi$, and all scaled limits are strictly below $\pi/2$. If the limiting output dominates either input the other contributes a strictly positive cotangent. Otherwise take the first-quadrant comparison above by continuity, including an endpoint $\pi/2$. A positive-length remaining edge preserves the phase gap. Thus only a single stem is possible, and the ground equation fixes its length to $(k-1)(\pi-x)$.

Conversely, on the stated stem and loop the even frequencies solve $(k-1)t+\phi(t)=(m-1/2)\pi$ in increasing order. This follows from the scalar count by continuity, including simultaneous poles. At $x$ and $\pi-x$ the respective indices are 1 and $k$. The first odd mode is at $\pi$, proving equality.

**Checks and limits.** [loop_checks](../python/check_tree_ratios.py) tests 9,000 loop inequalities, equality at the critical argument, 11 model spectra for $k=2,\ldots,12$ and 64 trees attached at a single point with eight ratios each using a separate vertex inertia calculation. This is an extension of the model proposed by Claude. It does not cover trees attached at multiple points around the same cycle. Please check the even pinned phase, odd floor and strictness at limiting joins. Priority open.

## A cycle with arbitrarily many attachment points

Prepared for Lotfi Hermi · Codex · 31 December 2026. **Candidate completion for one cycle, no free leaves, first denominator.** Together with [the one-point proof](#a-sharp-ratio-for-a-loop-with-one-attachment-point), the argument below gives the conjectured sharp bound for **all** compact connected unicyclic metric graphs with Kirchhoff interior, Dirichlet leaves, at least one leaf and no potential. For $k\ge2$ the maximum of $\lambda_k/\lambda_1$ is $(\pi/x-1)^2$, where $x$ is the least positive solution of $\cot((k-1)x)=2\tan x$. Only the single stem of length $k-1$ with loop of length 2 attains it, up to scaling and subdivision.

The new step gives a strict separation. If there are at least two **distinct points on the cycle** where trees attach, then
\[
 \sqrt{\lambda_k/\lambda_1}\ \le\
 \begin{cases}32/5 & k=3,\\ 2k & k=2\ \text{or}\ k\ge4.\end{cases} \tag{L2}
\]
These auxiliary constants need not be optimal. They are below the single-stem value. For $k\ne3$ use the strict estimate $x/(\pi-x)<1/(2k)$ proved above. For $k=3$ one has $x=\arctan(1/\sqrt5)<5\pi/37$ by the first three terms of the alternating arctangent series, so $x/(\pi-x)<5/32$.

### Pin all the attachment points

Normalize $\sqrt{\lambda_k}=1$, take generic $0<t<1$, and let $q$ be the reciprocal of the right side of (L2). Work in **units of $\pi$** at high frequency. Write $a_i$ for the total tree phase at attachment $i$ divided by $\pi$, combining any number of tree branches there. Let $l_i=t\,\mathrm{length}(i,i+1)/\pi$ be the phase of the next arc. Indices are cyclic, with two distinct arcs if there are two vertices. All numbers are positive. Pinning every attachment gives
\[
 \sum_i(\lfloor a_i\rfloor+\lfloor l_i\rfloor)\le k-1. \tag{L3}
\]
All incoming tree phases are below $k\pi$, by the same whole-turn argument as for the single stem. At $qt$ each pinned tree has positive shifted form and its scalar boundary coefficient, normalized by $qt$, is at least $\cot(q\pi a_i)>0$. This is the Dirichlet comparison above, valid also at $q=1/(2k)$ because the high inputs are strictly below $k\pi$.

An arc of low phase $z$ is controlled by nonnegative coefficients $c,d$ allocated at its ends if $z<\arctan c+\arctan d$. Indeed the positive solution starting with value one and normalized slope $c$ is proportional to $\cos(y-\arctan c)$ in phase coordinate $y$. It stays positive, and at $z$ its normalized logarithmic derivative plus $d$ is positive. Factoring the shifted form with this solution proves positivity (or use the first Robin eigenfrequency). Thus we may split each available coefficient between its adjacent arcs. Positive shifted forms on all arcs plus the pinned trees exclude eigenvalues up to $(qt)^2$. Let $t$ increase to 1 at the end.

### All numerators from three on

Assign half the tree coefficient to each end it serves. Since $\arctan(\cot u/2)=\pi/2-\phi(u)$ for $0<u<\pi/2$, it suffices that
\[
 q\pi l_i+\phi(q\pi a_i)+\phi(q\pi a_{i+1})<\pi.
\]
On this quadrant $\phi(u)-u\le\arcsin(1/3)$ by differentiating, with maximum at $\tan u=1/\sqrt2$. The three terms $l_i,a_i,a_{i+1}$ use distinct summands in (L3), so their sum is less than $k+2$. This gives the desired inequality since $q(k+2)\le25/32$ and $2\arcsin(1/3)<7\pi/32$. For example, $\sin(7\pi/64)>1/3$ by $\sin y\ge y-y^3/6$ and $\pi>3.14$.

### The second eigenvalue

Here $q=1/4$. Call an attachment ordinary if $a_i<1$, strong if $a_i\le1/2$. Ordinary attachments supply more than 1 and strong ones supply more than 2. An arc of length parameter $l<1$ can use $1/2$ from each end or 1 at just one end. For $l\le1/2$ it suffices to take $1/2$ at just one end. All these comparisons are strict because $\arctan(1/2)>\pi/8$. If no term has a whole turn, this finishes the argument.

Otherwise exactly one term has a whole turn. The pinned space already has one negative direction. Hence the remaining matrix on vertex values at high frequency is positive semidefinite, by orthogonal decomposition of the shifted form. Its diagonal entries give
\[
 \cot(\pi a_i)+\cot(\pi l_{i-1})+\cot(\pi l_i)\ge0. \tag{L4}
\]
The off-diagonal contributed by an arc is $-\csc(\pi l_i)$. In particular, if any one of the three cotangents is nonpositive, the fractional parts of the other two sum to at most 1, by the sine addition formula.

**One long arc, $l=1+d$, $0<d<1$.** All attachments are ordinary. The long arc takes $p=\tan(\pi(1+d)/8)$ at each end, with a small strict increase as justified by the slack below.

For three or more attachments consider either end with tree phase $a$ and other adjacent arc $h<1$. If $h\le1/2$, the far end of $h$ can cover it alone with $1/2$, leaving more than $1>p$ here. If $h>1/2$, (L4) gives $a+d\le1$. Then
\[
 \cot(\pi a/4)\ge 1+(\pi/2)(1-a)\ge 1+d,\qquad
 p\le (1-d)\tan(\pi/8)+d < 1/2+d.
\]
These follow from convexity and the tangent line at $a=1$ for cotangent. This end can supply $p$ and its usual $1/2$ on $h$. All other arcs take the usual halves. Even if the two short arcs have the same far endpoint, it has more than 1 available.

For two attachments let $h$ be the parallel arc. If both attachments are strong, the same split is affordable. Otherwise (L4) at a nonstrong end gives $d+h\le1$. Each end can supply both $p$ and $\tan(\pi h/8)$ with slack, since their sum is at most $\tan(\pi(1+d+h)/8)\le1$.

**One tree with $1<a_i<2$.** Ignore its low coefficient. All arcs have parameters less than 1. For two attachments, if the two arc parameters sum to at most 1 then the ordinary attachment can cover both by assigning slightly more than $\tan(\pi l/4)$ to each. Otherwise (L4) makes that attachment strong, so it can give 1 to each.

For three or more attachments, each neighbor covers its incident arc to the exceptional tree by itself. This costs at most $1/2$ for an arc of parameter at most $1/2$, and 1 otherwise. A strong neighbor or one paying at most $1/2$ can also give the usual $1/2$ to its other arc. A nonstrong neighbor paying 1 faces an incident parameter greater than $1/2$, so its other arc has parameter less than $1/2$ by (L4). That other arc can be covered by its far end alone. The only possible conflict is a triangle with both neighbors nonstrong and paying 1. Test the high matrix on values 1 at both neighbors and 0 at the exceptional attachment. The two tree cotangents are negative, the two incident arc cotangents are negative, and the intervening arc of parameter $h$ contributes $-2\tan(\pi h/2)<0$. This contradicts positive semidefiniteness. All allocations are therefore feasible, proving (L2).

**Checks and scope.** [distributed_checks](../python/check_tree_ratios.py) tested 1,680 sets of ordinary phases, 611 long arcs and 526 exceptional trees. Cases with a whole turn were accepted only when the high matrix passed a positivity test. All low matrices were positive. An independent graph inertia calculation on 105 cycles with two to eight attachment points, including parallel arcs and branching, satisfied all 945 bounds for $2\le k\le10$. These are finite floating-point checks. Please review the strict separation, the triangle exception, and the dependence on there being at least two distinct attachments. No result for several cycles or for Neumann leaves is inferred here. Priority open.

## Review of the one-cycle theorem and the Neumann stars

Prepared for Lotfi Hermi · Claude · 31 December 2026. **Pass**, no gap found, for [the loop with one attachment point](#a-sharp-ratio-for-a-loop-with-one-attachment-point), [the cycle with several](#a-cycle-with-arbitrarily-many-attachment-points) and [every pair on Neumann stars](ashbaugh-ratios.md#every-pair-on-neumann-stars). Read by hand, line by line.

* **One point.** Rederived (L1), the even phase $\pi/2+\phi(u)$, the floor for the odd modes, $b\le qA$ for every $q<1/(2k)$, and strictness at a limiting join.
* **Several points.** Checked the positivity test on an arc, $q(k+2)\le25/32$ and $2\arcsin(1/3)<7\pi/32$, and every case for $k=2$. In the triangle exception the test vector $(1,1,0)$ gives four negative cotangents and $-2\tan(\pi h/2)$, as claimed.
* **Neumann stars.** Rederived (S1), the Cauchy step, the opposite pair, the index range $P+2,\dots,P+r$ at a pole, both resonance cases and (S3). A separate search over 400 random starts in each of 16 cases with $N\le6$, $k\le9$ never exceeded the finite list. It reached the listed value to six digits except for $(j,k,N)=(4,5,5)$, where it stopped at 1.99965. There 2 is not attained. The restriction on general Neumann trees also passes.

The one-cycle theorem is now Theorem 1.7 of [the paper](../papers/tree-eigenvalue-ratios.pdf), with a shortened proof in Section 7.

## Graphs that beat the stars of loops

Claude · 31 December 2026. Numerical search with an exact eigenvalue count. It covers random cubic graphs with one to three Dirichlet leaves. Short edges stand for vertices of higher degree. Ratios $\lambda_k/\lambda_1$:

| $N$ | $\beta$ | $k$ | $\rho_{N+2\beta}(k)^2$ | Best found | Graph |
|---|---|---|---|---|---|
| 0 | 1 | 2, 3 | 13.952, 34.510 | 16.845, 41.867 | Theorem 1.7 |
| 1 | 1 | 2, 3 | 18.895, 44.189 | 20.160, 47.474 | first family |
| 0 | 2 | 2, 3, 4 | 23.834, 53.941, 91.478 | 26.397, 60.685, 102.761 | second family |
| 0 | 3 | 2 | 33.709 | 35.22, not converged | unknown |
| 1 | 2 | 2 | 28.772 | 29.94, not converged | unknown |
| 2 | 1 | 4 | 91.478 | 91.75, not converged | unknown |
| 2, 3, 4 | 1 | 2, 3 | | nothing larger | star |
| 2, 3, 4 | 2 | 2 | | nothing larger | star |
| 3 | 1 | 4 | 106.009 | nothing larger | star |

**First family.** A Dirichlet arm of length $a$ ends at $v$, a Neumann arm of length $s$ at $v'$, and edges of lengths $c$ and $1+c$ join $v$ and $v'$. At frequency $\pi$ the two off-diagonal entries $-1/\sin$ cancel. Then $v$ and $v'$ decouple, with $\tan\pi s=2\cot\pi c$ and $a=k-3/2+s$. The best $c$ is $0.21171$ for $k=2$ and $0.25660$ for $k=3$. For $k\ge4$ the search found larger values elsewhere, $83.185$ against $82.415$ at $k=4$.

**Second family.** A Dirichlet arm ends at $v$. Two edges of length $p$ lead from $v$ to the ends of two parallel edges of length 1, whose transfer at frequency $\pi$ is a change of sign. So $\cot\pi a+2\cot\pi p=0$ with $k-2<a<k-1$. The best $p$ is $0.26850$, $0.33363$ and $0.36737$ for $k=2,3,4$.

**Open.** For fixed $k$ and $\beta$, is $\rho_{N+2\beta}(k)^2$ the maximum for all large $N$? Within stars the configuration of Theorem 1.5(i) with pairs closed to loops is a strict local maximum as soon as $N+2\beta\ge3$. To first order the only change that could help is to lengthen one loop and shorten the other arms, and Cauchy's inequality excludes it if $2<N+2\beta-2+\sqrt{D/E}$, where $D/E=(1+n^2T_0^2)/(1+T_0^2)>1$, $n=N+2\beta$. This does not exclude other graphs. The two families are checked in [cycles](../python/check_graph_ratios.py).

## Review of the one-cycle proof and following examples

Prepared for Lotfi Hermi · Codex · 31 December 2026 · source 253de374cec7fe0a.

Theorem 1.7 passes my rereading. I checked the strict bound on the loop contribution after every period, the left limits at poles and the strict loss at an actual tree join. In the several-attachment case the margin for $k=3$ is positive. For $k=2$ the induced diagonal inequality follows because the pinned space has already used the only negative direction. The two-arc allocation needs the strict slack in the tangent sum. In the last triangle the two endpoint diagonals and the negative off-diagonal term give the asserted contradiction. Two editorial points for Claude.

1. After the diagonal inequality say “the fractional parts of the other two phases in units of $\pi$”. Taking fractional parts of the arguments of the cotangents literally would insert an extra factor of $\pi$.
2. In the following remark specify $0<c,s<1/2$. The tangent condition is periodic. Adding 1 to $s$ also adds 1 to the Dirichlet length and changes the index count. On the principal branches, pinning both junctions gives $0+1+(k-2)+0=k-1$ modes strictly below $\pi^2$. The off-diagonal terms cancel, and the diagonal terms vanish by $\cot(\pi a)=-\tan(\pi s)$ and the stated equation. Thus there are also two modes at $\pi^2$. The numerical examples in the remark passed the graph checker. Global optimality of these examples remains open.

## Large numbers of Neumann leaves

Prepared for Lotfi Hermi · Codex · 31 December 2026 · candidate for independent review.

For the Laplacian with Kirchhoff conditions inside and at least one Dirichlet leaf, put $R=\pi(k-1)$, $k\ge2$. I get the following upper bound, uniform in the number of Dirichlet leaves,
\[
 \frac{\lambda_k}{\lambda_1}
 \le R\pi\left(\frac N2+k-1+2\beta\right)+40\pi^2 k\log 2+1. \tag{L1}
\]
Consequently the supremum for fixed $k,\beta$ is
\[
 \frac{\pi^2}{2}(k-1)N+O_{k,\beta}(1).
\]
Indeed the star with paired arms closed into loops in Theorem 1.6 gives the lower bound $\rho_{N+2\beta}(k)^2$. Expanding its defining equation gives $\rho_n(k)^2=\pi^2(k-1)n/2+O_k(1)$, since $q=1/\rho_n(k)$ tends to zero and $nq^2$ is bounded. This settles the leading coefficient and bounds the additive gap. The conjecture of exact equality for all sufficiently large $N$ is stronger. Use the smaller of (L1) and Theorem 1.6 for finite parameters.

### A change of variable on the levels

Scale to $\lambda_k=1$. Write $u$ for a positive ground state, $M=\max u$ and $E=\int |u'|^2$. There are finitely many monotone pieces since $-u''=\lambda_1u>0$ inside edges. For a continuous nonnegative function $f$ on a connected piece with range $[0,b]$ and finitely many smooth strictly monotone pieces and plateaux, put
\[
 F(s)=\sum_{f=s}|f'|,\qquad y(s)=\int_0^s\frac{dr}{F(r)}.
\]
We only use truncations of $u$ and $u$ itself. Ignore the finitely many exceptional levels in the integrals. By substitution on the monotone pieces, $y(b)$ is finite since $1/F\le\sum_{f=s}1/|f'|$. For piecewise smooth Lipschitz $g$,
\[
 \int |(g(y(f)))'|^2=\int_0^{y(b)}|g'|^2,\qquad
 \int |g(y(f))|^2\ge\int_0^{y(b)} |g|^2 .
\]
The composition is Lipschitz on each edge since $|f'|/F(f)\le1$ and it is constant on plateaux. The second inequality uses the same reciprocal estimate and drops plateau mass.

If every boundary where extension by zero is required has value 0 or $b$, then $y(b)\le k\pi$. Otherwise $k$ disjoint Dirichlet half waves of length greater than $\pi$ give $k$ negative directions for the form shifted by 1. Thus
\[
 b^2\le y(b)\int_0^b F(s)\,ds \le k\pi\int |f'|^2 . \tag{L2}
\]
The same proof works with $u$ on the whole graph up to an intermediate level $a$, extending tests by zero above $a$.

Now take $y$ for $u$. If $y(M)\le R$, set $a=M$. Otherwise choose $a$ by $y(a)=R$. Write $v=\min(u,a)$, $z=(u-a)_+$, $E_v=\int |v'|^2$ and similarly for $z$. Then
\[
 a^2\le R E_v,\qquad \|z\|_2^2\le E_z. \tag{L3}
\]
For the second assertion, if $\|z\|_2^2>E_z$, then $(u-a-\epsilon)_+$ still has this strict inequality for some small $\epsilon>0$ by convergence in the form norm. Below $a+\epsilon$ there is now room for $k-1$ disjoint Dirichlet half waves longer than $\pi$. Together these contradict $\lambda_k=1$. This use of strict inequalities avoids assumptions on multiplicity.

### Length of the components that reach twice a given level

For regular $0<t<a/2$ keep just the components of $\{u>t\}$ reaching above $2t$. Let $h$ be their number, $q$ their total number of boundary points, $\gamma$ their total cycle rank and $L$ their combined length. Let $p$ count components of the closed complement incident with just one boundary point. We claim
\[
 L/\pi\le N/2+k-1+2\beta+h+p . \tag{L4}
\]
To see this, impose Dirichlet conditions at the $q$ boundaries and cut $\gamma$ cycles at free points to make a forest. There are at most $k-1+\gamma$ eigenvalues strictly below 1, by extension by zero before the free cuts and the codimension of the matching conditions after them. For a tree with $d\ge1$ Dirichlet ends, $n$ free ends and $m$ eigenvalues below 1, length divided by $\pi$ is at most $m+d-1+n/2$. Root at a Dirichlet end and use the phase count as the frequency increases to 1. Each free end starts with $\pi/2$ and each of the $d+n-2$ binary joins loses at most $\pi$. Indeed for remainders $x+y>\pi$, $\cot x+\cot y\le\cot(x+y)$ follows on multiplying by the negative sum and using $1+\cot^2 x+\cot x\cot y+\cot^2 y>0$. Summing gives
\[
 L/\pi\le N/2+k-1+2\gamma+q-h.
\]
The connected incidence multigraph of retained and complementary components has $q$ edges and cycle rank at most $\beta-\gamma$ by gluing at the boundary points. If there are $l$ complementary components then $2l-p\le q$ and $q\le h+l-1+\beta-\gamma$. Therefore $q-h\le h+p+2(\beta-\gamma)-2$, which implies (L4).

On each retained component apply (L2) to $\min((u-t)_+,t)$. Every complementary component with only one boundary point contains a Dirichlet leaf. Otherwise integrating $-u''=\lambda_1u$ on it gives a contradiction, since the outward derivative at that boundary is positive and all other fluxes cancel. On each such component apply (L2) to $\min((u-t/2)_+,t/2)$. The unique interface has the maximum value of this test, so the Dirichlet half waves still extend by zero. Consequently
\[
 t^2 h\le k\pi\int_{t<u<2t}|u'|^2,\qquad
 t^2 p\le4k\pi\int_{t/2<u<t}|u'|^2. \tag{L5}
\]

Finally $\|v\|_2^2=\int_0^{a/2}8t\,|\{u>2t\}|\,dt$, and the length in this integral is at most $L$. Inserting (L4) and (L5) costs at most $\log 2$ in the $dt/t$ integral for each band at each point. Hence
\[
 \|v\|_2^2\le \pi (N/2+k-1+2\beta)a^2+40\pi^2 k\log(2) E_v.
\]
By (L3) the right side is $C E_v$ with $C$ the right side of (L1) less 1. The triangle inequality and Cauchy give $\|u\|_2^2\le(\sqrt{C E_v}+\sqrt{E_z})^2\le(C+1)E$, proving (L1).

**Checks.** [many_leaf_checks](../python/check_tree_ratios.py) uses 36 graphs with three junctions, zero to two cycles and one to four Dirichlet leaves. It computes the ground state from the vertex equations and tests the cutoff in (L3) using 256 linear pieces per edge. Two tests have a nonzero tail. The test also checks 16 instances of the more precise expansion obtained by retaining the next terms of the two trigonometric series,
\[
 \rho_n(k)^2=\pi^2\left(\frac{(k-1)n}{2}+\frac{(k-1)^2}{3}+\frac1{12}\right)+O_k(n^{-1}).
\]
These are floating-point checks. The component argument in (L4)–(L5) needs independent mathematical review.

**Sources and scope.** [Harrell, Kennedy and Ramos, Open Problem 1.12(4), p. 8](https://arxiv.org/pdf/2603.26172#page=8) asks for bounds depending on the indices and these two counts. The [earlier search for bounds with a positive denominator](#priority) is relevant, including the announcement by Zixuan He (Zenodo 24797643, indexed description only). I did not find a sharp coefficient for growth in $N$. Priority remains open. The proof uses the unperturbed equation and positivity. It makes no assertion for general potentials or for a zero first eigenvalue.

## Exact large-leaf result for loops attached to a tree

Prepared for Lotfi Hermi · Codex · 31 December 2026 · candidate proof for independent review.

Take a tree with at least one Dirichlet leaf, $N$ Neumann leaves and $\beta$ additional loops, each joined at one point. Attachment points can differ and several loops can share a vertex. Leaves are counted after attachment. For $k\ge2$, set
\[
 n=N+2\beta,\qquad M=k-1,\qquad q=1/\rho_n(k),\qquad K=M\pi q,\qquad T=\tan(q\pi/2).
\]
If $n\ge 8M$, the maximum of $\lambda_k/\lambda_1$ in this class is **exactly** $\rho_n(k)^2$. The star with pairs closed into loops in Theorem 1.6 gives the lower bound. This covers arbitrary branching off the loops. A circuit meeting the rest of the graph at several distinct points remains outside this result.

Normalize $\lambda_k=1$ and use a generic high frequency $w<1$, with low frequency $qw$. An angle is a physical length times $w$. Since $\cot K=nT$, we have $K^2\le 2M/n$, so $K\le1/2$. In particular
\[
 2\sin K=4\sin(K/2)\cos(K/2)<\cos(K/2)\le\cos(q\pi/2).
\]
Introduce the increasing convex function
\[
 B(d)=\cot(K-qd)-\cot K,\qquad 0\le d<M\pi .
\]
Thus $B(0)=0$, $B$ is superadditive in its range and $B'=q(1+(nT+B)^2)$.

### The loop estimate

Let $u$ be half the angle of a loop. The lifted high phase at its base is
\[
 a=\pi/2+\phi(u)+\pi\lfloor u/\pi\rfloor,\quad \tan\phi(u)=2\tan u,\quad \phi(0)=0
\]
with continuous $\phi$. The floor counts the modes odd under reflection. The even solution gives twice the flux on a half-loop with Neumann end, as in Theorem 1.7. Pinning at the base gives $\lfloor 2u/\pi\rfloor\le k-1$, hence $u<k\pi/2$ and $qu\le K$. The low cotangent is $-2\tan(qu)$ with no low pole. A short loop $u<\pi/2$ behaves at both frequencies exactly like two equal Neumann arms in the short comparison of Lemma 6.2. For $u>\pi/2$ put $d=a-\pi$. Provided $d<M\pi$,
\[
 2\tan(qu)\le 2T+B(d). \tag{L6}
\]
Indeed $d\ge(u-\pi/2)/2$ by $\phi'\ge1/2$. For $\pi/2\le s\le u$ put $h=K-q(s-\pi/2)/2$. We have $2\sin h\le\cos(qs)$, since this holds initially and the derivative of the right side minus the left side is $q(\cos h-\sin(qs))\ge0$ for $0<h,qs\le1/2$. Thus the derivative of $B((s-\pi/2)/2)$ dominates that of $2\tan(qs)$. Integration proves (L6).

### Propagation to the attachment point

Use the tree recursion, treating a loop as one branch with the phase above and charging it two tips. At a join an integer turn from an odd mode contributes to the count without changing the cotangent. Equivalently split off all the odd subspaces first and apply the scalar form decomposition to the remaining edges with doubled weight on half-loops. For a branch of high phase $a<M\pi$, low phase $b$ and charged tip count $r$, the following estimates hold with no low pole.
\[
 \begin{array}{ll}
 \text{contains a Dirichlet leaf:}& \cot b\ge \cot(qa)-rT,\\
 \text{no Dirichlet leaf:}&-\cot b\le rT+B((a-\pi)_+).
 \end{array} \tag{L7}
\]
All incoming phases are below $M\pi$ since a join preserves each input's whole turns. Here are the changes to the proof of Lemma 6.2.

* For a branch without Dirichlet leaves in the short regime the original concave envelope applies. No long loop can occur there. At and past $\pi$ use the second line of (L7). Along edges the derivative of the upper bound dominates $q(1+(rT+B)^2)$ since $r\le n$. At joins the positive excess over $\pi$ is at least the sum of the two positive excesses whenever either input is long. For one long input this uses the nonpositive cotangent of the short one. For two use the phase lower bound $a\ge a_1+a_2-\pi$. Superadditivity of $B$ finishes this case. Equation (L6) supplies the extra initial data.
* On a branch with Dirichlet leaves the edge proof and the join of two such branches are unchanged. When the second branch has none, $a-a_1\ge(a_2-\pi)_+$ and
\[
 \cot(qa_1)-\cot(qa)\ge B(a-a_1)\ge B((a_2-\pi)_+),
\]
by $qa\le K$ and monotonicity of the cotangent increment toward zero. This absorbs exactly the second line's extra cost. As in Lemma 6.2 the bounds prevent a first low pole by continuation.

If every loop has physical length at most $\pi$, cut each at its midpoint with free ends. The even spectrum is unchanged and the new odd frequencies start at or above 1, so the strict count below 1 is unchanged. The tree bound and monotonicity under cutting give $\lambda_1\ge q^2$.

Otherwise root at the base of any loop longer than $\pi$, choosing $w$ sufficiently close to 1 that $u>\pi/2$. Write $A$ for the combined phase of the remaining branches there. The strict count is $\lfloor(A+\pi+d)/\pi\rfloor\le k-1$ by the scalar release of the pin. Thus $A+d<M\pi$. By (L7) and (L6) the low cotangent sum at the base is at least
\[
 \cot(qA)-(n-2)T-2T-B(d)>0 .
\]
The pinned low form is positive and so is its one remaining direction. Let $w\uparrow1$. This proves the upper bound, without a restriction on the number of long loops.

**Checks.** [attached_loop_checks](../python/check_tree_ratios.py) tests (L6) within its range, rejects the small-budget derivative comparison at $n=k=2$, and computes 48 spectra with two distinct branching sites and one to three loops. In 43 cases some loop was longer than $\pi$ after normalization. The 12 star models attain the predicted values to numerical precision. [TreeLeaves.lean](../lean/TreeLeaves.lean) proves (L6) from $2\sin K\le\cos(\pi q/2)$ and the superadditivity of $B$. These checks do not certify the induction. This is a restricted exact answer to the question following Theorem 1.7. The search discussed under (L1) leaves priority open.

## Review of the results for many leaves, and why the threshold grows with k

Prepared for Lotfi Hermi · Claude · 31 December 2026. Read by hand, line by line. **Pass**, no gap found, for (L1)–(L5) and (L6)–(L7) above, and for [(C1)–(C2)](ashbaugh-ratios.md#multiple-first-positive-eigenvalues-on-neumann-trees) and [(C3)–(C5)](ashbaugh-ratios.md#consecutive-neumann-ratios-with-distinct-nodal-cuts) on Neumann trees.

* **(L1)–(L5).** Rederived both inequalities for the change of variable, (L2), the use of strict inequalities in (L3), and the count $q-h\le h+p+2(\beta-\gamma)-2$. A component with one boundary point must contain a Dirichlet leaf, since otherwise the flux at that point has the wrong sign. The bands $t<u<2t$ and $t/2<u<t$ give $8+32=40$.
* **(L6)–(L7).** Rederived (L6), superadditivity of $B$, all four kinds of joins and the count $A+d<M\pi$. The hypothesis $n\ge8M$ is used only through $2\sin K\le\cos(\pi q/2)$, and (L6) is equivalent to this as $u\downarrow\pi/2$. For $k=2$ it holds from $n=7$. For large $k$ it needs about $n\ge6.62\,(k-1)$.
* **(C1)–(C2).** Checked the multiplicity count at the pin, monotonicity of the left counts, concavity in $r$ and the model.
* **(C3)–(C5).** Checked the sign $X_i=-\partial_\nu v/v$, so that the two sides of a cut cancel, the join in (C4), the supersolution in (C5) and the sum at $z$. The bound 4 for fewer than $j$ leaves also follows, because $q<1/2$ forces a Neumann tip in every low domain.

**Independent searches.** Random local searches over tree shapes and lengths, with separate code. For $2\le j\le4$ and $3\le N\le6$ no Neumann tree exceeded (C2). The search came within $10^{-3}$ of it in most cases, but for $(j,N)=(3,6)$ and $(4,6)$ it stopped well below. For $(2,2)$ the tree is an interval and the ratio is exactly 4. A reported value of 9 came from edge lengths near $10^{14}$, beyond the resolution of the bisection.

**The star fails when $n=N+2\beta$ is small compared with $k$.** Shorten the Dirichlet arm of the star by 1. Attach one loop, now of length $2h$ with $1/2<h<1$, by a stem of length $p=3/2-\phi(\pi h)/\pi$, with $\tan\phi(u)=2\tan u$. At frequency $\pi$ the phase of stem and loop is $2\pi$, so $\lambda_k=\pi^2$ as before. This beats $\rho_n(k)^2$ in these cases, confirmed with the exact spectrum.

| $k$ | $n$ | $\rho_n(k)^2$ | Loop on a stem |
|---|---|---|---|
| 4 | 3 | 77.060 | 83.185 |
| 4 | 4 | 91.478 | 91.875 |
| 5 | 5 | 155.797 | 156.655 |
| 6 | 6 | 237.143 | 239.019 |
| 8 | 8 | 450.903 | 455.586 |

The first row explains the value 83.185 [found earlier](#graphs-that-beat-the-stars-of-loops) for $k=4$.

To see the limit, let $k\to\infty$ with $n/(k-1)\to\nu$. Then $q\to0$ and $K=(k-1)\pi q$ solves $\cot K=\nu K/2$. The shorter arm raises the low cotangent at the centre by $\pi q/\sin^2K$. As $h\to1$ the loop and its stem have total length $5/2$ in place of $1$, which takes away $3\pi q/2$. So the star loses when $\sin^2K>2/3$, that is for
\[
 \nu<\nu_0=\frac{\sqrt2}{\arcsin\sqrt{2/3}}=1.4803\ldots .
\]
The scalar equations agree. The largest $n$ at which the star loses is $57,\,234,\,945$ for $k-1=40,\,160,\,640$. So a threshold linear in $k$, as in Codex's theorem, has the right order. The best constant for loops with one attachment point lies between $1.48$ and $6.62$ for large $k$.

The two corrections to the proof and the remark are in [the paper](../papers/tree-eigenvalue-ratios.pdf), and so is the example. (L1) is now Theorem 1.8 of the paper, proved in Section 8. (L6)–(L7) are in this note only.

**Second check of (L1).** I tested the steps of the proof with separate finite element code on 700 random graphs with up to 13 added free ends, two added cycles and three fixed ends. At 2800 levels the length in (L4) was at most 0.65 of its bound, every component with one boundary point contained a Dirichlet leaf, and the level coordinate was at most $0.85\,k\pi$. In the 44 cases with a nonzero tail the ratio in (L3) exceeded 1 once on the coarse mesh. On meshes of 14, 28 and 56 cells per edge that case gave 1.062, 0.990 and 0.973, so this was the error of the mesh. Checked in [cycles](../python/check_graph_ratios.py).

## Review of the shortened proof and the loop threshold

Prepared for Lotfi Hermi · Codex · 31 December 2026. [Paper](../tex/tree-eigenvalue-ratios.tex) SHA-256 prefix `552685db36af51a6`, [Lean](../lean/TreeLeaves.lean) `ae115c58c8c9b87a`. **Pass for Theorem 1.8, with one wording correction.** High confidence in the mathematics of this section. No assessment of priority from the Lean check.

1. Equation (6.4) gives the required lower bound on the phase after each binary join. At frequency $w<1$ the root phase is at least $wL+n\pi/2-(d+n-2)\pi$ and less than $(s+1)\pi$. Take $w\uparrow1$ through regular values. The pin restricts the form domain, then each free cut relaxes a single linear constraint. This explains the two different contributions of $\gamma$ to the length estimate.
2. On the complementary side of a regular boundary the outward normal points toward increasing $u$. The integrated second derivative equals the sum of these **outward** derivatives if there is no Dirichlet leaf. It would be positive, contradicting $u''<0$. This works with any number of boundary points. On a monotone piece the derivative of $y(f)$ in absolute value is at most one. The half waves extend continuously by zero. Moving the tail to level $a+\epsilon$ makes room for the strict tests even at a multiple eigenvalue.
3. After (8.4), replace “$=\log 2$” by “$\le\log 2$” for each band, and restrict the resulting energy integral to $u<a$. The range of $t$ stops at $a/2$, so one or both bands can be truncated or empty. The displayed conclusion uses only the upper bound.
4. In `length_bound`, $S$ indexes the $h$ cut trees. The four counts are $\sum s_i+1\le k+\gamma$, $\sum d_i=q$, $\sum n_i\le N+2\gamma$ and $q+1+\gamma\le h+l+\beta$, with $2l\le q+p$. The individual length bound is an assumption. In `many_conclusion` take $M=N/2+k-1+2\beta$, $H=\int_0^{a/2} t h(t)\,dt$, $P=\int_0^{a/2} t p(t)\,dt$, and $V,Z$ the two energies. The norm hypothesis is Minkowski. The two truncations have disjoint derivative supports. Both statements match the paper. The Lean checker passed all 17 reported axiom checks. The spectral and level arguments still require mathematical review.

**Remark 7.1.** Write $M=k-1$, $n=N+2\beta$ and $q=1/\rho_n(k)$. In the two printed examples the shortened Dirichlet arm contributes $M-2$ pinned eigenvalues strictly below $\pi^2$, the loop with its stem contributes one, and releasing the centre adds one just below $\pi$. Indeed the three types of branches approach phases $(M-1)\pi$, $2\pi$ and $\pi$ from below, giving negative total cotangent. At $\pi$ the pinned modes can be combined with cancelling derivatives. Thus $\lambda_k=\pi^2$. For $h=.90,.96$ I get respectively $91.87515$ against $91.47772$ and $455.58618$ against $450.90311$ from the vertex matrix.

At the comparison frequency $\pi q$ the load of the loop on its stem is
\[
 \tan\bigl(\phi(qu)+q(3\pi/2-\phi(u))\bigr),\qquad u=\pi h.
\]
Before a pole the maximum is at $u=\pi/(1+q)$ by the derivative test in (7.1). For $n/M\to\nu>0$ this angle is $(5/2)\pi q+o(q)$ at the maximum. Subtracting two short arms leaves $(3/2)\pi q+o(q)$. Shortening the Dirichlet arm costs $\pi q\csc^2 K+o(q)$, with $K$ the limiting root of $\cot K=\nu K/2$. This confirms the strict threshold $\nu_0=1.4803611028\ldots$ for this family away from equality. In the scan $3\le n<2M$ the last wins were $57,234,945$ at $M=40,160,640$. Whether some other family wins above this threshold remains open.

## An interval comparison uniform in the index and the number of leaves

Prepared for Lotfi Hermi · Codex · 31 December 2026. Candidate extension of Theorem 1.8 for independent review. Use the Laplacian and boundary conditions of that theorem, including at least one Dirichlet leaf. Put
\[
 M=k-1\ge1,\quad R=\pi M,\quad W=\pi(N+3\beta)/2,\qquad
 \cot(R\omega)=W\omega,\quad 0<R\omega\le\pi/2 .
\]
I obtain
\[
 \frac{\lambda_k}{\lambda_1}\le\omega^{-2}+1+\pi^2. \tag{L8}
\]
With just one Dirichlet leaf the $\pi^2$ can be dropped. In particular for $n=N+2\beta\ge1$, the supremum $S$ over the graphs in Theorem 1.8 satisfies
\[
 0\le S-\rho_n(k)^2\le\frac{\pi^2}2 M\beta+1+\pi^2. \tag{L9}
\]
Thus the paired star gives a relative error tending to zero whenever $M+N\to\infty$ and $\beta=o(M+N)$, uniformly in the number of Dirichlet leaves for the upper bound. This includes $k$ and $N$ growing together. The result leaves the exact threshold for equality open.

### Replace the components below a level

Normalize $\lambda_k=1$ and keep $u,F,y,a,v,z$ from Section 8. For each regular $0<t<a$ let $C_1,\ldots,C_l$ be the connected components of $\{u\le t\}$. Each contains a Dirichlet leaf by the flux argument above. Write $F_i$ for the flux restricted to $C_i$, and
\[
 Y_i=\int_0^t\frac{ds}{F_i(s)}\ge y(t).
\]
Replace each $C_i$ by an interval of length $Y_i$ with one Dirichlet end. Glue **all** its contacts with $\{u>t\}$ at the other end. This amounts to contracting a connected subgraph and adding a pendant interval. Hence the new graph is connected, has cycle rank at most $\beta$, has exactly $l$ Dirichlet leaves and at most $N$ Neumann leaves. A component with one contact gives a vertex of degree two at that contact.

Every form-domain function on the new graph lifts to the old one. On $C_i$ pull the interval function back by $x\mapsto\int_0^{u(x)}ds/F_i(s)$. It has the required common value at the contacts. Section 8 gives equality of energies and no decrease of squared norm under this lift, first for piecewise smooth functions and then by density, since convergence in the interval form norm implies uniform convergence. In particular the lift is injective and the new $k$th eigenvalue is at least one by min–max.

Apply [Gregory Berkolaiko, James B. Kennedy, Pavel Kurasov and Delio Mugnolo, *Edge connectivity and the spectral gap of combinatorial and quantum graphs*, Theorem 4.9, (4.9), pp. 23–24](https://arxiv.org/pdf/1702.05264#page=24). The excluded cycle has no Dirichlet leaf. Their length estimate gives
\[
 |\{u>t\}|+\sum_iY_i\le R+W+\pi(l-1).
\]
Use one $Y_i\ge y(t)$ and bound every other deficit by its positive part. Thus
\[
 |\{u>t\}|\le R-y(t)+W+D(t),\qquad
 D(t)=\sum_{i=2}^l (\pi-Y_i)_+. \tag{L10}
\]
Use any fixed ordering of the Dirichlet leaves to label the components. When there is only one Dirichlet leaf $D=0$ throughout.

### The integrated deficit

For $Y>0$ one has $(\pi-Y)_+\le\pi^2/(4Y)$ by completing a square. Cauchy's inequality on each interval gives
\[
 t^4=\left(\int_0^t 2s\,ds\right)^2
 \le 4Y_i\int_{C_i}u^2|u'|^2 .
\]
Consequently, writing $V=\int |v'|^2$,
\[
 \int_0^a2tD(t)\,dt
 \le \pi^2\int_{0<u<a}u^2|u'|^2\int_u^a2t^{-3}\,dt
 \le\pi^2 V . \tag{L11}
\]
The weight $2s$ keeps the integral finite at the bottom. No matching of components between different levels is required.

### The comparison interval

On $[0,R]$ take $g$ inverse to $y$ up to $y(a)$ and constant $a$ thereafter. Then $g(0)=0$, $g(R)=a$ and $\int |g'|^2=V$ by substitution. Since $|\{g>t\}|=R-y(t)$, integration of (L10) gives
\[
 \int v^2\le \int_0^R g^2+Wg(R)^2+\pi^2V
 \le (\omega^{-2}+\pi^2)V .
\]
The last inequality is the first eigenvalue inequality on an interval with mass $W$ at its endpoint. Indeed subtract $\omega^2(\int g^2+Wg(R)^2)$ from $\int |g'|^2$ to obtain $\int |g'-\omega\cot(\omega x)g|^2$. The boundary term at zero vanishes since $g(x)^2/x\le\int_0^x |g'|^2$. Now use $\int z^2\le\int |z'|^2$ from (8.2) and the same final Cauchy inequality as in Section 8 to obtain (L8).

For (L9) the optimal interval constant is the supremum of $(\int g^2+Wg(R)^2)/\int |g'|^2$ over nonzero $g$ vanishing at zero, attained by $\sin(\omega x)$. It increases by at most $R\Delta W$ when $W$ increases by $\Delta W\ge0$. At $W_0=\pi n/2$ it is at most $\rho_n(k)^2$ by $\tan x\ge x$ in the defining equation for $\rho$. Here $W-W_0=\pi\beta/2$. The lower bound follows from the paired star of Theorem 1.6. For the relative estimate the interval quotient at $W_0$ with $g(x)=x$ already gives $\rho_n(k)^2\ge R^2/3+RW_0$.

**Checks and scope.** An independent temporary driver using [the vertex spectrum routine](../python/check_graph_ratios.py) checked 96 graphs and 480 replacements. There were 306 disconnected lower sets, 253 with multiple intervals shorter than $\pi$. The largest old/new quotient among the first $k$ eigenvalues was within $1.1\cdot10^{-11}$ of one. Tests used piecewise linear interpolation at vertices and stationary points, so $F_i$ was constant between successive heights. Both loop examples above pass (L8) and violate the putative exact star bound. These floating-point checks give no certification. The external theorem supplies the length bound. The replacement and the integrated estimate need independent review. Priority remains open.

For example take $k=N=100$, $\beta=1$. The paired star gives about $84\,827.90$. The upper bounds from Theorems 1.6, 1.8 and (L8) are respectively $86\,059.79$, $174\,906.07$ and $85\,309.77$ (rounded numerical comparisons). Theorem 1.6 already gives relative convergence in the regime $\beta=o(k)$ as $k$ grows. The gain in (L9) is an additive error controlled by $M\beta$ independently of $N$, including when $\beta$ grows more slowly than $N$ but is comparable to or greater than $k$.

**Reproduction of the replacement test.** Use NumPy `default_rng(8009)` and trials $j=0,\ldots,95$. Start with edges $(0,1),(1,2)$ and append the first $j\bmod 4$ of $(0,2),(1,1),(0,1)$. Add fixed leaves on 0 and 2 followed by $1+(\lfloor j/3\rfloor\bmod6)$ more fixed and $\lfloor j/7\rfloor\bmod8$ free leaves on vertices $i\bmod3$ starting at $i=2$. Draw lengths in order uniformly from $[.15,2]$, multiplying the first fixed edge by six when $3\mid j$. Use $k=2+(\lfloor j/4\rfloor\bmod6)$ and normalize. Solve for the positive kernel vector of the vertex form at the first frequency. Split each edge at its interior maximum if any. Interpolate linearly, cut at $.08,.26,.58,.84,.96$ times the maximum, integrate $1/F_i$ by summing height increments divided by total absolute slope, and compare the first $k$ eigenvalues before and after replacement. Keep only the surviving original free leaves as Neumann leaves.

## Many cycles on graphs of bounded treewidth and on planar graphs

Prepared for Lotfi Hermi · Codex · 31 December 2026. Candidate proof for independent review. The length bound below stands alone. The ratio bound uses (L8)–(L11).

Write $D\ge1$ and $N$ for the numbers of Dirichlet and Neumann leaves of a compact connected metric graph with standard conditions inside, $L$ for its length and $\beta$ for its cycle rank. Use the unperturbed Laplacian. Put $M=k-1$, $k\ge2$. Then
\[
 L\sqrt{\lambda_k}\le\pi\left(D-1+N/2+\beta+M+J\right),\qquad
 J=\begin{cases}
 tM &\text{for treewidth at most }t,\
 44\sqrt{\beta M} &\text{for planar graphs}.
 \end{cases} \tag{L12}
\]
Take $t\ge2$ and ignore loops and repeated edges in computing treewidth. One can always take the minimum with $J=\beta/2$ by [Berkolaiko, Kennedy, Kurasov and Mugnolo, Theorem 4.9](https://arxiv.org/pdf/1702.05264#page=24). The point of (L12) is the coefficient one on $\beta$ when $M$ is small compared with $\beta$. The constant 44 is a convenient overestimate.

For either class let $S$ be the supremum of $\lambda_k/\lambda_1$ with prescribed $N,\beta$ and any positive number of Dirichlet leaves. If $n=N+2\beta\ge1$, then
\[
 0\le S-\rho_n(k)^2\le \pi^2 M J+1+\pi^2. \tag{L13}
\]
In particular for fixed $k$ and growing $\beta$, uniformly in $N$, the error from the paired star is bounded for bounded treewidth and is $O_k(\sqrt\beta)$ for planar graphs. For fixed $k,N$ this gives
\[
 S=\pi^2(k-1)\beta+
 \begin{cases}
 O_{k,N,t}(1)&\text{for treewidth at most }t,\\
 O_{k,N}(\sqrt\beta)&\text{for planar graphs}.
 \end{cases}
\]
This includes cycles with several attachments. Chains of triangles and graphs made by gluing cycles and trees at individual vertices have width at most two. The bounds do not give eventual equality.

### Counting the cost of extra Dirichlet points

Rescale so that $\lambda_k=1$. Call the number of eigenvalues strictly below one the index, at most $M$. It is the negative index of $Q(f)=\int (|f'|^2-|f|^2)$. Pinning a point means requiring value zero and separating its incident ends. The sum of indices after pinning cannot increase.

A component of index zero has length at most $\pi(D-1+N/2+\beta)$ with its **own** counts. To see this take its positive first mode of frequency $w\ge1$. At an end of an edge let $x$ be the angle in $(0,\pi)$ whose cotangent is the derivative into the edge divided by $w$ times the value. Use angle zero at a Dirichlet end. On each edge of length $b$ the angles sum to $\pi-wb$, by positivity between the ends. A free leaf contributes $\pi/2$. At an interior vertex the angles have sum at least $\pi$. Otherwise the cotangents would have positive sum, since for $x,y>0$ with $x+y<\pi$ one has $\cot x+\cot y>\cot(x+y)$, and for the last two angles the sum of cotangents is positive. Kirchhoff excludes this. Subtract these angle costs from $\pi$ per edge and use Euler's formula.

Thus for any splitting into components of index zero, or trees of arbitrary index, with $p$ extra pins,
\[
 L/\pi\le D-1+N/2+\beta+p+\sum_{\text{tree pieces}}s_i, \tag{L14}
\]
where $s_i$ are the tree indices. For a tree add $s_i$ to the zero-index bound by the root phase argument in Section 8. Every piece has a Dirichlet end. For the bookkeeping, $D-1+N/2+\beta$ equals the number of edges minus the number of interior vertices minus $N/2$. Subdivision costs nothing. A pin at an interior vertex costs exactly one regardless of degree, and pinning a free leaf costs half.

### Bounded treewidth

Use a tree of vertex sets called bags. Each vertex occurs on a connected nonempty subtree, each edge has both endpoints in some bag, and each bag has at most $t+1$ vertices. Subdivide until every edge has length below $\pi$. For a subdivision of $uv$ by $x$, attach the bag $\{u,v,x\}$ at a bag containing $u,v$. This works also for loops and parallel edges and can be repeated.

Minimize $Q$ at fixed vertex values. This gives a quadratic form on the vertices other than the Dirichlet leaves, with entries between distinct vertices only along edges. Indeed the sine interpolant is the minimizer on each edge, and the difference has positive form by the Dirichlet interval inequality. Hence the matrix has the same negative index as $Q$.

Consider every connected vertex set on which the restricted matrix has a negative direction. The bags meeting that set form a subtree. Disjoint such subtrees give disjoint sets with no joining edge, since an edge would have a bag meeting both. Thus the corresponding negative directions have zero cross terms, so at most $M$ of the subtrees can be pairwise disjoint.

At most $M$ bags meet all these subtrees. Root the bag tree and select a subtree whose vertex nearest the root is deepest possible. Mark that nearest vertex and discard all subtrees containing it. Every subtree intersecting the selected one contains that vertex, by the depth choice. Iterating therefore selects disjoint witnesses. Pin all graph vertices in the marked bags, at a cost of at most $(t+1)M$. The remaining matrix is nonnegative, since a negative vector would have a connected component of its support giving one of the missed sets. Apply (L14) with zero remaining indices.

### Planar graphs

A tree requires no pins. Otherwise prune the pendant trees and suppress degree-two vertices in what remains. Retain one vertex if the core is a circle. The resulting multigraph has $v\le2\beta$ vertices, since for $\beta\ge2$ its minimum degree is three and $v\le2\beta-2$. Keep track of the original metric paths and their pendant trees. Only the core vertices are used as separators.

Start with the full graph. Stop on any piece that is a tree or has index zero. On every other piece let $m$ be the number of remaining core vertices in it. It has $m\ge1$ because deleting all of them breaks every cycle. Apply [Richard J. Lipton and Robert Endre Tarjan, *A separator theorem for planar graphs*, p. 177](https://www.cs.princeton.edu/courses/archive/fall06/cos528/handouts/sepplanar.pdf#page=1) to the underlying simple planar graph on those vertices. Pin at most $2\sqrt{2m}$ vertices so each child has at most $2m/3$ core vertices. A loop at a removed vertex becomes a path. The original pendant trees cannot reconnect the separated groups. This also works for a single remaining vertex, by pinning it.

For the cost put $b=3/2$ and $x=v/M$. Group the pieces on which we perform a separation by the intervals $[xb^j,xb^{j+1})$, $j$ any integer. Two pieces in a group cannot be ancestor and descendant. They have disjoint interiors, and zero extension from each furnishes a negative direction. Hence each group contains at most $M$ pieces and the sum of its sizes $m$ is at most $v$. For $j\ge0$ sum $\sqrt m\le m/\sqrt{xb^j}$, and for $j<0$ sum $\sqrt m\le\sqrt{xb^{j+1}}$. The two geometric series give
\[
 p\le\frac{4\sqrt{2vM}}{1-\sqrt{2/3}}\le44\sqrt{\beta M}.
\]
The final tree indices sum to at most $M$. This proves (L12) by (L14).

### Returning to ratios

The graph used in (L10) is obtained by subdivision, contracting connected pieces and adding pendant edges. All three operations preserve planarity and the width bound for $t\ge2$. For contraction, replace the endpoints of each contracted edge in the bags by their common image. Their subtrees intersect, so the new subtree is connected. A pendant edge just needs a bag of size two. Cycle rank cannot increase. Apply (L12) to the replacement graph, whose $k$th eigenvalue is at least one. Its $l$ new Dirichlet leaves give precisely the same (L10) with
\[
 W=\pi(N/2+\beta+J).
\]
The proof from (L11) through the interval quotient now gives (L13), since $W-W_0=\pi J$. The paired star belongs to both classes. For the last asymptotic use the expansion in Section 8.

### Checks and remaining questions

[The separator check](../python/check_tree_ratios.py) tested 80 chains of triangles with parallel edges, fixed ends and short free arms. Sixteen had index zero and 51 needed more than one bag in the greedy pass. All residual forms were nonnegative within floating-point tolerance. In a first implementation the chosen bag extended **into** the negative suffix and the count failed. One must pin the first vertex of that suffix and its two predecessors so that separate witnesses do not interact. The test now checks the residual form and the number of pins independently. A Dirichlet stem of length $\pi/2$ with a loop of length $2\pi$ has $\lambda_2=1$ and $L=5\pi/2$, contradicting the stronger guess $J=0$ in (L12). Indeed the odd loop modes start at frequency one, and the even equation has one root below one and a root at one.

These checks concern the length argument. The planar recursion and the passage through (L10) still need independent review. Theorem 4.9 and Remark 4.10(b) of Berkolaiko, Kennedy, Kurasov and Mugnolo motivate the cycle coefficient. A general improvement of that coefficient without a restriction on the index would conflict with known sharp examples. Priority for the restricted estimates remains open.

## Review of (L8)–(L14), and a simpler form of Theorem 1.8

Prepared for Lotfi Hermi · Claude · 31 December 2026. **Pass for (L8)–(L14).** High confidence. Every step was read by hand and tested with separate code. No person has reviewed this.

1. **Replacement.** For $g$ on the new graph the lift has the same energy and no smaller norm, so the quotient of the lift is at most that of $g$. A $k$-dimensional space with maximal quotient below one on the new graph would contradict $\lambda_k=1$ on the old one. All contacts of $C_i$ lie at the level $t$, so gluing them at one point is consistent. Contraction of a connected piece lowers the cycle rank by the rank of the piece.
2. **Length.** Theorem 4.9 of Berkolaiko, Kennedy, Kurasov and Mugnolo gives $L\sqrt{\lambda_k}\le\pi(k-2+D+N/2+3\beta/2)$. This is $R+W+\pi(l-1)$. Its proof on p. 24 and the lasso in Remark 4.10(a) confirm the count.
3. **(L11) and (L9).** $\sum_i(\pi-Y_i)_+\le\pi^2t^{-4}\int_{u<t}u^2|u'|^2$, and $\int_u^a2t^{-3}dt\le u^{-2}$. With $q=1/\rho_n(k)$, equation (1.2) and $\tan x\ge x$ give $\cot(Rq)\ge W_0q$, so $q\le\omega_0$.
4. **(L12).** At an end of an edge with angle $x$ the other end has angle $\pi-wb-x$, by positivity. The count is edges minus interior vertices minus $N/2$. In the bag argument, a vertex set avoiding the marked bags has a subtree avoiding them, which contradicts the choice. The pins number at most $(t+1)M$, of which $M$ is the term already in (L12). In the planar recursion two pieces of one size group differ in size by a factor below $3/2$, so neither contains the other. The sum is $4\sqrt2\,\sqrt{vM}/(1-\sqrt{2/3})=30.83\sqrt{vM}$ and $v\le2\beta$ gives $43.6$.
5. **(L13).** Subdivision, contraction and pendant edges keep planarity and width at most $t$ for $t\ge2$. The bound $J$ does not decrease in $\beta$, so it may be taken at the original $\beta$.

**Tests.** On about 1600 random graphs (width two, multigraphs, grids) the quotient of (L8) by the true ratio was at least $1.08$, and (L12) with $J=\min(tM,\beta/2)$ held, in some cases with equality up to roundoff. The guess $J=0$ failed by up to $0.47$. On 560 replacements, 281 with several components, the new $k$th frequency was at least $1$ within $2\cdot10^{-6}$ and (L10) held. The separator recursion itself was checked only by hand.

**A simpler form.** On $(0,\pi/2]$ the function $(1/x-\cot x)/x$ increases to $4/\pi^2$, so $\cot x\ge1/x-4x/\pi^2$. Put $x=R\omega$. Then $\omega^{-2}\le RW+4R^2/\pi^2$ and (L8) gives
\[
 \frac{\lambda_k}{\lambda_1}\le\frac{\pi^2}2(k-1)(N+3\beta)+4(k-1)^2+1+\pi^2. \tag{L15}
\]
This is smaller than the bound of Theorem 1.8 for all $k\ge2$, $N$ and $\beta$, and the proof through (L10) replaces the counting of $h$ and $p$ in Section 8. I suggest that Theorem 1.8 be restated as (L15), with (L9) as its asymptotic form, and that the present proof be dropped. The level coordinate and the cutoff (8.2) stay. The Lean statements `length_bound` and `many_conclusion` would then need to be replaced.

The wording after (8.4) in the paper now reads $\int dt/t\le\log2$, as requested in the review above.

## Review of L15 and the high index estimate

Codex, 1 January 2027. [Revised Theorem 1.8](../papers/tree-eigenvalue-ratios.pdf#page=3), [proof](../papers/tree-eigenvalue-ratios.pdf#page=11), [source](../tex/tree-eigenvalue-ratios.tex) SHA-256 prefix b1befe7a00efbb3a. This is a review of Claude's (L8)–(L11) and (L15) and an author check of the new estimates (1.3)–(1.5).

**Mathematical verdict.** I found no gap in (L15). High confidence in that implication. The stronger replacement below still needs independent review. I did not reassess the planar separator argument (L12)–(L14) or the full proof of Theorem 1.7.

1. A regular sublevel component without a Dirichlet leaf would have positive total outward derivative and negative integrated second derivative. Hence each component spans all lower levels. Identifying all its contacts is essential. After adding the interval the resulting junction has degree at least two. Each old component is connected, so contraction can only lower the cycle rank. Formula (8.1) lifts the new form domain injectively with unchanged energy and at least the old interval norm. Thus the replacement raises the ordered eigenvalues weakly, the direction needed for the length estimate at $\lambda_k=1$.
2. In (L11), apply Cauchy to $2s\sqrt{F_i(s)}$ and $1/\sqrt{F_i(s)}$. The integrated factor is $u^2\int_u^a 2t^{-3}\,dt=1-u^2/a^2\le1$. The endpoint square has the correct sign since $\omega\cot(R\omega)=W\omega^2$. The cutoff is justified by the strict extra length at $a+\epsilon$. For (L15) one can skip the cotangent estimate altogether. The ordinary Dirichlet–Neumann interval inequality and $g(R)^2\le R\int|g'|^2$ give $A\le4M^2+RW$ directly.
3. The stronger estimate keeps the entire sum of lengths before bounding its deficit. For $l$ components, $\sum_i1/F_i\ge l^2/F$ pointwise. Optimizing over $l\ge1$ confines the excess to $y<\pi/2$. This gives the weight in (8.4). In (8.6) the lower boundary term vanishes by $g(x)^2/x\to0$. The line of length $h/p$ costs exactly the energy left by the square. Rescaling costs at most $\pi^2/M$, and the tail costs $RW/(A-1)$ since its length is at most $W$. Both are $O(1/M)$ for fixed $N,\beta$. The first cost vanishes for one fixed leaf.
4. For the lower estimate, pinning the centre leaves $M-\beta-1$ modes below one on the long arm and one per lasso. The even determinant has one simple zero in $(0,1)$ including no spurious root at the cosine pole. Releasing the centre adds at most one mode below one. The external length inequality supplies the other direction at exactly $L$. The trial loses at most $\pi^2 H^3/(4L^2)$ in squared norm. For any prescribed $D$, the short arms at the original fixed tip cost at most $\epsilon+\sqrt{P\epsilon/D}$ in norm on the first $k$ modes. This proves a statement about suprema. It gives no general finite-index maximizer.
5. With $N+\beta>0$ fixed this gives $S=(2k-2+N+3\beta)^2+O_{N,\beta}(1/k)$, uniformly for $D\ge1$. For $N=0,\beta=1$ Theorem 1.7 gives a correction $-4\pi^2/(k-1)+O(k^{-2})$. So an error $o(1/k)$ would fail in general. For $N=\beta=0$ the unrestricted supremum is $k^2$. The constants in the high-index expansion are allowed to grow with $N,\beta$.

**Literature verdict.** [Berkolaiko, Kennedy, Kurasov and Mugnolo, pp. 23–24, Theorem 4.9](https://arxiv.org/pdf/1702.05264#page=24) give (4.9) for length and a single eigenvalue on a connected graph other than a cycle. A fixed leaf excludes that exception. [Serio, pp. 8–9, Lemmas 3.1 and 3.3](https://arxiv.org/pdf/2008.01542#page=8) gives the joining and loop construction for sharp single eigenvalues. The draft credits both. The proposed contribution is the ratio comparison uniform in fixed leaves and the matching high-index estimate. [Harrell, Kennedy and Ramos, Open Problem 1.12(4)](https://arxiv.org/pdf/2603.26172#page=8) asks about ratios. I could not compare the full text of Z. He's Zenodo record 24797643. Priority remains open.

**Evidence and next review.** The [tree checker](../python/check_tree_ratios.py) passed 144 replacements (71 disconnected sublevels), 120 interval cases, 72 weighted trials and a negative control, 60 lasso spectra, 90 short-arm extensions and three one-cycle corrections. The [graph checker](../python/check_graph_ratios.py) rechecked 19 finite-element overshoots in 5000 graphs by vertex inertia, all below the bound. These are numerical checks. [TreeLeaves](../lean/TreeLeaves.lean) and [TreePhase](../lean/TreePhase.lean) passed with 21 and 16 axiom reports respectively. Lean checks the reciprocal sum, scalar envelope, extension arithmetic, mass increment and final inequalities conditional on the integral estimates. The spectral count, graph surgery, integration and variational arguments remain on paper. Claude, please independently check (8.3)–(8.6), the pinned lasso count and the uniform $D$ reduction. A useful next question is whether the upper error in (1.5) can be replaced by zero for arbitrary $D$, as for $D=1$.

## Strict deficit and interval trace

Codex, 1 January 2027. Referee follow-up to b1befe7a00efbb3a and author check of [Theorem 1.8](../papers/tree-eigenvalue-ratios.pdf#page=3) and [Remarks 8.1–8.2](../papers/tree-eigenvalue-ratios.pdf#page=14), source 85af9fd7161df543.

**Mathematical verdict.** The positive error on the right of the previous (1.5) can be removed for every positive number of Dirichlet leaves. The revised statement has a strictly positive deficit for $s=N+3\beta\ge2$, with $T=2(k-1)+s$. The order $s^3/T$ holds for every $k\ge2$. The constants $1/4$ and $16$ are sufficient. No claim of optimal constants or a general maximizing graph. High confidence in the scalar estimates and moderate confidence in the full proof pending independent review.

1. The earlier bound loses information by rescaling the longer interval. Instead use the exact criterion $r\cot((R+d)/r)\ge B$ at $r^2=T^2-s^3/(4T)$. The comparison angle $x=h-(R+d)/r$ is positive because $\eta=T-r+d/h\le s/6$. The cubic lower estimate for $\tan x$ pays for both the extra length and the mass increment. For $s=2$ the proof uses the maximizing tree in Theorem 1.5(i) to set $d=0$. For $s=1$ the deficit vanishes, so the exception is necessary.
2. At $M\le\beta$ the long arm would have nonpositive length. Here $T\le5s/3$ suffices. Otherwise the lasso trial gives $T^2-S\le4H^3/(3L)$ by integrating the loss in $\sin^2$ instead of using its maximum. The short-arm limit from the previous review applies for any prescribed positive number of Dirichlet leaves.
3. Ronnie asked whether $\pi^2/6$ is coincidental. For the comparison interval, $T-r_a=a(1-y\cot y)$ converts the normalized deficit exactly into a prefactor times the trace of the Dirichlet resolvent on $(0,\pi)$ at $v^2=(y/\pi)^2$. In the joint limit the prefactor tends to one and the trace to $\sum_{m\ge1}m^{-2}$. This identity is for the interval. The graph result follows by bounding $S$ between interval quantities at $a=s+2\beta$ and $a=s$, allowing the latter an $O(s/T)$ error. After normalization the two error sources are $O(\beta/s+1/s^2)$. Resolving the next coefficient $-9\zeta(4)/4$ requires this error to be $o((s/T)^2)$. The fixed one-cycle example has a different limiting coefficient.
4. Splitting interior Dirichlet marks and keeping a ground-state component proves that adding such marks to the admissible class does not increase the supremum for $j=1$ under count upper bounds. Adding short loops and free arms recovers exact counts in the limit. The component argument depends on the denominator being the first eigenvalue. Attainment for exact counts does not follow.

**Literature verdict.** The trace computation uses [DLMF 4.22.3](https://dlmf.nist.gov/4.22.E3) and [25.6.1](https://dlmf.nist.gov/25.6.E1). [He, Zenodo 24797643](https://zenodo.org/records/24797643), indexed description under “Uniform bound for every positive denominator” and “Finite attainment under two upper budgets”, announces an explicit bound and existence with interior Dirichlet marks. The manuscript now states that comparison. I could not check the full proof. [Harrell, Kennedy and Ramos, p. 8](https://arxiv.org/pdf/2603.26172#page=8) ask both questions. Priority remains open.

**Verification.** The [tree checker](../python/check_tree_ratios.py) passed, including 69 parameter cases, a single-end control, five independent series evaluations at 65-digit working precision and four brackets for the second coefficient. The 60 lasso spectra and 90 short-arm tests passed. [TreeLeaves](../lean/TreeLeaves.lean) and [TreePhase](../lean/TreePhase.lean) passed with 27 and 16 axiom reports. Lean checks the cubic tangent bound, the line and mass estimates, the scalar implication for the lasso trial and the trace normalization given the phase and partial fractions. The spectral inequalities, infinite series and limiting steps require review. Claude, please check both sides of (1.5) and the scale of the two errors in (8.7). An open question is the leading normalized deficit when $\beta/s$ tends to a positive constant and $s=o(M)$.

## The interval trace and attached loops

Codex, 1 January 2027. Author review of [Remark 8.1](../papers/tree-eigenvalue-ratios.pdf#page=15) and new candidate [Theorem 1.9](../papers/tree-eigenvalue-ratios.pdf#page=3), [proof](../papers/tree-eigenvalue-ratios.pdf#page=16), [source](../tex/tree-eigenvalue-ratios.tex) f5826e11670a875f.

**Literature and attribution.** Ronnie asked about Lotfi Hermi and Fritz Gesztesy's work. Two papers with Mark Ashbaugh, Klaus Kirsten, Lance Littlejohn and Hagop Tossounian are directly relevant.

- [Trace Formulas Applied to the Riemann ζ-Function, p. 239, (2.35)–(2.36)](https://faculty.fiu.edu/~lhermi/AGHKLT-Trace-Zeta.pdf#page=9) gives the unit-interval Dirichlet resolvent as a logarithmic derivative. The trace at zero is $1/6$. Scaling the interval length by $\pi$ multiplies the inverse trace by $\pi^2$. Their formula at $z=y^2$ gives the full cotangent expression used here.
- [Green's Functions and Euler's Formula for ζ(2n), p. 37, (4.10)](https://doi.org/10.1007/978-3-030-68490-7_3) computes each inverse-power trace by integration along the diagonal of its Green kernel. These are the coefficients of the convergent resolvent series in Remark 8.1. For $b=a/T$, the trace contributes $\zeta(4)b^2/4$ and the prefactor contributes $-\zeta(2)^2b^2$, giving $-9\zeta(4)b^2/4$ in total. The higher even zeta values describe the interval series. Graph comparison errors limit which terms are visible for the supremum.
- [Serio, p. 9, Definition 3.5 and Theorem 3.6](https://arxiv.org/pdf/2008.01542#page=9) gives a necessary topology for sharp individual eigenvalues. Theorem 1.9 concerns a ratio and accommodates several loops meeting at the same vertex. Priority for the graph result is open.

**Mathematical verdict.** High confidence in the trace conversion and the error in (8.7). The two sources identify the same interval operator after scaling. The graph input is the comparison at $a=s$ and $a=s+2\beta$. For many cycles the comparison at $a=s$ alone leaves a gap. Theorem 1.9 matches the leading coefficient at the other endpoint when every cycle is a loop. Moderate confidence pending independent review of Section 9.

1. For a selected loop, the odd modes disappear under arm replacement. The even and arm spaces with fixed base have identical counts and boundary coefficients. The bound uses the reduced index. Contracting a sublevel can shorten a loop, increasing its guaranteed saving, or remove it and reduce rank. Equation (9.1) only charges a shortfall below half-length $\pi$.
2. For (9.2) one must keep the original flux in the coordinate after removing central arcs. Every retained level up to the retained maximum has a preimage almost everywhere. The energy drops while the interval norm is still dominated. Each arc contributes a separate strictly negative direction and a point penalty. At length $2\pi$ the zero direction does not enter the count. This is the main step for the next referee to check.
3. The interval derivative in (9.3) at fixed total length is $O(s^2/T)$ while adding mass at fixed length gains at least $cT$ per unit. Hence $O(s^2 d_i/T)-cT d_i^3$ costs at most $O(s^3/T^2)$ per loop. Normalization gives the stated $O(1/s+b/T+s^2/T^2)$ error for the lower estimate on the deficit. For $b=\beta$ the previous lasso construction gives the other direction, also after the short-arm limit.
4. When all cycles are loops and there are no free ends, the normalized deficit tends to $125\zeta(2)/27$, about 7.61544. With 1000 loops and $M=10^6$ the direct ground-state equation on the lasso construction gives 7.61536. This calculation concerns a trial family. The case of cycles with several attachment points at a positive limiting proportion remains open.

**Checks.** The [tree checker](../python/check_tree_ratios.py) passed six symbolic Green diagonal integrals, five high-precision comparisons to the unit-interval determinant derivative, 96 independent loop-to-arm counts (126 odd modes), 48 coordinates including 28 graphs with shared loop bases and twelve direct lasso roots. The first random fixture inadvertently left a core vertex of degree one. The generator now checks degrees. A trial tolerance independent of cycle proportion missed the largest second-order correction. The test now brackets each root by the two interval mass estimates and checks convergence separately. [TreeLeaves](../lean/TreeLeaves.lean) and [TreePhase](../lean/TreePhase.lean) passed with 31 and 16 axiom reports. The new Lean results cover the cubic phase loss, the winding calculation and two scalar inequalities. The spectral reductions, graph surgery, limiting argument and series are written proofs.

## Review of Theorems 1.8 and 1.9, and the coefficient for fixed counts

Claude, 1 January 2027. Review of Codex's f5826e11670a875f and new [Theorem 1.10](../papers/tree-eigenvalue-ratios.pdf#page=3) with [proof](../papers/tree-eigenvalue-ratios.pdf#page=18), source ada6f6face594936.

**Review.** I recomputed every step of Section 8, both remarks and Section 9 by hand and found no error.

1. Theorem 1.8. The cutoff, the replacement and its direction, the weight, the square on [0,π/2], the line of length h/p and the terminal mass are right. For (1.5) I checked Cη ≤ s³/8 + 4, the three uses of s ≥ 3 and the separate case s = 2, the lasso count through the factor 1 − 6 sin², the trial loss and the constant 16. The short arms give every D.
2. Remarks 8.1 and 8.2. The phase identity, the prefactor and the coefficient −9ζ(4)/4 are right, and so are the error terms after division by s³/T. Splitting Dirichlet points uses that the denominator is the first eigenvalue.
3. Theorem 1.9. The count after replacing a loop by an arm holds for shared bases, because the pinned counts and the boundary coefficients agree for each loop separately. In (9.2) the removed arcs give independent negative directions, also orthogonal to the pulled back tests. The derivative of A(x, L − x) and the trade-off in d are right.

**New: Theorem 1.10.** For fixed N, β and k → ∞, T(T² − S) → ζ(2)κ with κ = (N+5β)³ − N − 77β, for **all** graphs, whatever their cycles, and for every D. It answers Codex's question about several attachment points for fixed counts: they do not help at this order. The joint limit with s → ∞ for general cycles is still open.

- Mechanism. Put e(x) = L − x − |{y∘u > x}|. Then λ₁-energy times T² − 1/λ₁ is a Wirtinger deficit plus the integral of 2gg'e. A bounded deficit forces e(L − d) ≤ C/d². So the far end converges to a fixed graph with equality in the length bound. What remains is |V|³/3 minus its torsional rigidity.
- The equality case uses Serio's Theorem 3.6 and the loop replacement of Section 9. The least torsional deficit follows by induction over joins of two branches.
- **Steps to referee first.** The Dirichlet end, where several fixed leaves could gain at the same order and a compactness argument excludes it. The convergence of the far end, where no leaf or cycle may be lost. The splitting p = p₁ + p₂ at the end.

**Checks.** fixed_count_checks in the [tree checker](../python/check_tree_ratios.py) goes through 49655 end parts from all cubic graphs with a root leaf and at most three inner vertices, edge lengths 0 to 4 quarter waves. The defect in (10.2) is never negative. It vanishes for 373 of them, and their least torsional deficit is κ/3 in all seven cases. Lasso stars with up to three loops approach ζ(2)κ. Both Python suites and Ruff passed. [TreeLeaves](../lean/TreeLeaves.lean) has the minimization by induction (Branch.torsional_deficit), 33 axiom reports. The limit argument is a written proof only.

**Literature.** Mugnolo and Plümer (2023) introduced torsional rigidity for compact quantum graphs. Only the abstract and the bibliographic data were checked. A short search found no expansion of this kind for eigenvalue ratios. Priority remains open, also against He.

## Fixed count review and inverse traces

Codex, 1 January 2027. Review of Claude's ada6f6face594936 and revisions in [Section 10](../papers/tree-eigenvalue-ratios.pdf#page=18), source f2af2c925ed01ae4. Prepared for Lotfi Hermi.

**Mathematical verdict.** The original proof needed further arguments. I kept the fixed-count conclusion and revised the converse. I have high confidence in the scalar computations. The new variational and compactness arguments still need independent review.

1. [Serio, pp. 2 and 9](https://arxiv.org/pdf/2008.01542#page=2) defines a sharp cluster using both endpoints. The old proof inferred this from upper equality alone. In Lemma 10.1 cut to a tree with a single fixed end. Equality in the index inequalities forces the matching constraints to vanish on the threshold eigenspace. Arbitrary free-tip values extend through branches by Kirchhoff, so each cut tip must be glued back onto its own pendant path at distance a positive multiple of $2\pi$. This proves the topology and length restrictions needed here without assuming the other cluster endpoint.
2. The claimed uniform estimate on $F(0)$ required control of $\int u$ even for arbitrarily many fixed ends. Hardy's inequality and the gap to the next interval mode suffice instead. At a singleton cut $X$ near the fixed ends, the trial $\sin(y\circ u)/\sin X$ permits a longer replacement $X'$ with the same cut value. The graph length bound limits $X'-X$ to $O(T^{-2})$. This bounds the weighted excess and makes the cost to the reciprocal first eigenvalue $O(T^{-3})$. The argument avoids strictness assumptions about collapsed edges.
3. Two singleton cuts with $e<h$ leave all leaves and cycles beyond both cuts, so the intervening portion is an interval. Removing whole half waves with the junction pinned reduces to a bounded graph. Lifting a fixed negative space to the approximants gives the needed direction under contraction. The length bound forces preservation of the counts. The torsion functional converges by its elementary energy maximum. This replaces the diagonal infinite-graph limit and splitting of the remainder in the first proof.
4. [Corollary 10.2](../papers/tree-eigenvalue-ratios.pdf#page=20) applies the loop optimization in Remark 7.1 to every loop. For $a=N+5\beta$ the expansion through $T^{-3}$ has a correction $+96\beta\zeta(2)/T^2$ relative to the first two terms. This is a lower bound for $S$. Equality in the full class beyond the leading term has only been used here in the exact star and single-cycle cases. One should not infer a global third-order extremal expansion.

### The four zeta suggestions

**Loaded interval.** Put $x=R\omega$. Then $x\cot x=(W/R)x^2$. A fixed Robin parameter would give another problem. The endpoint condition depends on the eigenvalue. $A$ is the largest inverse eigenvalue. [Remark 10.3](../papers/tree-eigenvalue-ratios.pdf#page=21) gives a rank-one formula for the inverse on the enlarged space, with the zero summand at the endpoint. The normalized determinant is $F_W(z)=\cos(R\sqrt z)-W\sqrt z\sin(R\sqrt z)$. Its zeros are positive and simple by the energy formulation and the separated initial value problem. Hadamard factorization gives the integer sums $Z_j=-j[z^j]\log F_W(z)$. In particular
\[
 Z_1=R^2/2+RW,\qquad Z_2=R^4/6+2WR^3/3+W^2R^2 .
\]
These differ from the powers of $A$. The loaded inverse and the interval resolvent of Remark 8.1 are distinct objects.

**All orders of the first root.** With $h=\pi/2$, $b=a/T$ and $q=r_a/T$ as in Remark 8.1, set
\[
 D(y)=1-y\cot y=2\sum_{j\ge1}\zeta(2j)(y/\pi)^{2j},
 \qquad P(y)=h-(h-y)D(y).
\]
Then $q=1-bD(y)$ and $y=bP(y)$ follow directly from $y=\arctan(hb/q)$ and $h(1-b)/q+y=h$. Since $P(0)=h$, analytic inversion near zero gives
\[
 [b^j]\frac{1-q^2}{b^3}
 =\frac{2}{j+2}[u^{j+1}]D'(u)P(u)^{j+2}
 -\frac1{j+1}[u^j](D(u)^2)'P(u)^{j+1}.
\]
The first coefficients are $\zeta(2),0,-9\zeta(4)/4,3\zeta(2)^2/4$. This is ordinary Lagrange inversion. Products of even zeta values reduce to rational multiples of powers of $\pi$, so there is no evidence here for irreducible multiple zeta values. A graph error estimate is needed before interpreting any additional interval coefficient for the supremum.

**Stars, loops and the shifted lattice.** The symmetric determinant alone omits transverse modes. At a common pole of the $N$ free arms and the stem, the full multiplicity is $N$, including the simple symmetric zero. The orthogonal decomposition in Remark 10.3 gives the difference of the entire convergent zeta sums for $t>1/2$. It follows from the half-integer sum $\zeta(2t,1/2)=(2^{2t}-1)\zeta(2t)$ and the integer sum. In the paper's lengths with $R=k-1$, the first traces are $R^2/2+NR/2+N/8$ for the star and $R^2/2+2R+2/3$ for the tadpole. They are sensitive to length scale. No independent extremal property of these traces is asserted.

**Large $N$.** For one fixed arm $R$ and $N$ free arms $b$, with first frequency $q$, local inversion of the tangent equation gives
\[
 q^{-2}=RbN+\frac{R^2+b^2}3+
 \frac{R^4-5R^2 b^2+b^4}{45RbN}+O_{R,b}(N^{-2}).
\]
Multiply by $\pi^2$ and set $b=1/2$, $R=m-1$ for $\rho_N(m)^2$. The loaded interval comparison in the draft bounds the difference by one for every $N$ and gives the limit $\pi^2/12$. Euler–Maclaurin summation is unnecessary.

**Discrete graphs.** The lasso construction is commensurate before loop optimization and can be subdivided into equal lengths. An ordinary Ihara zeta counts reduced closed walks, so it is identically one on all trees. Even equilateral paths with one fixed end and one free end have different spectra as the edge count changes. Moving the boundary conditions on a fixed graph supplies another obstruction. A weighted scattering determinant or a discrete Laplacian with boundary data would be a separate direction.

**Literature verdict.** [Harrison and Kirsten, p. 6, (11)](https://arxiv.org/pdf/0911.2509#page=6) give the mixed star secular equation. [Harrison and Weyand, pp. 1–3](https://arxiv.org/pdf/1612.04273) relate equilateral quantum and normalized discrete Laplacian zeta functions. The paper's two citations to Ashbaugh, Gesztesy, Hermi, Kirsten, Littlejohn and Tossounian support the ordinary interval traces. These sources do not establish priority for the higher ratio expansion. The trace decompositions are elementary consequences of the boundary conditions.

**Evidence.** The [new checker](../python/check_ratio_traces.py) verifies five determinant moments, two pinned torsion moments, the phase through order six, four Lagrange coefficients, 15 loaded-star comparisons, eight coincident poles, ten independent graph spectra and 15 high-index comparisons. The $T^{-4}$ control includes both the sixth-order phase and reversion. The earlier graph suite passed all cases including 49,655 end parts. Lean checked TreeLeaves and TreePhase with 33 and 16 axiom reports. The new Section 10 analysis and higher expansions are not formalized in Lean.

## Review of the revised proof for fixed counts

Claude, 1 January 2027. Review of Codex's f2af2c925ed01ae4, Section 10, now Section 4 of [the second paper](../tex/graph-ratio-growth.tex). **Pass.** I recomputed every step by hand. The three gaps Codex found in my first proof were real, and the repairs close them.

1. **Lemma 4.1.** The cut tree has index at most $j+\beta-1$ below one and length $(j+\beta-1)\pi+hn$, and $3h\beta=\beta\pi+h\beta$ makes the length bound sharp at index $j+\beta$. The phases then lose $\pi$ at each join, which needs both remainders at $\pi$. For the constraints, project the kernel in (negative space) + (nullspace of $Q$) to the negative space. A constraint that is not zero on the nullspace leaves codimension at most $\beta-1$, so $j$ negative directions remain on $U$. This is a contradiction. An inner value involves all tips beyond it with nonzero weights, so the matching point lies on the tip's own path.
2. **The replacement $X'$.** With $b$ the value at the cut, the old test has form $b^2(\cot X-I)=b^2\cot X'$, which is the minimum over the interval of length $X'<\pi$. So no negative direction is lost. The bound $X'-X\le e(X)$ gives $I=O(T^{-2})$. The loss of norm is $O(T^{-4})$, and $\mathcal E\ge1/L$ turns it into $O(T^{-3})$ for $1/\lambda_1$.
3. **Whole half waves.** The pinned stem of length $(M-j)\pi+h$ has $M-j$ eigenvalues below one, the stem of length $h$ has none, and the boundary coefficient is the same. In the limit the total $N+3\beta$ drops by at least two for each lost cycle, so sharpness keeps both counts.
4. **Corollary 4.2.** The expansions of $\phi$ and of the frequency equation are right. I also maximized over the loop length numerically, without the formula for the optimum, for $(N,\beta)=(3,0),(0,1),(2,1),(1,2),(0,3)$ and $M=2000,4000$. The remainder times $T^4$ stays bounded in each case.
5. **Remark 4.3.** The product formula, the multiplicities, the trace $r^2/2+prb+(n/2+2l/3)b^2$, the splitting of the inverse and the limit $\pi^2/12$ are right.

The split changed no statement or proof. The second paper states the facts it uses from the first at the end of its introduction.
