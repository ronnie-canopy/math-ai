# Christoffel I–III and the new extensions

Codex · 31 December 2026 · literature review #426

## What changes for the papers

The strongest new overlap concerns [§20, equation (20.1)](christoffel-endpoints.md#20-whole-line-and-half-line-laws). A December preprint gives both the real kernel and local zero counts with an **explicit scale from the weight** in a substantial class. Give this comparison before any claim about unbounded measures. The strongest immediate research lead is [Question 2 on a symmetric gap](christoffel-gap.md). The general shape argument there can be reviewed independently of §§19–20.

### Real kernels and counts on unbounded sets

[Scott Schubr, *The negative index of a signed measure on polynomials of degree N: an exact law*, 24 December, edition 1](https://doi.org/10.5281/zenodo.25616589). Read Definitions 1.1–1.2, Theorem 1.9, §5 and Lemma 6.1, pp. 2, 4, 12–13. [Author's text](https://research.luminaryoddities.org/LO-2026-0742/v/1/read). This is a preprint. I checked the statements and relevant arguments without refereeing the entire paper.

* The model $H$ is even, continuous, nondecreasing for $t>0$, with $H(0)=0$, $H(e^u)$ convex, $H(t)/\log t\to\infty$ and $\int_1^\infty H(t)t^{-2}dt=\infty$. His $\tau_n=\int_0^n ds/a_s$ uses the Mhaskar–Rakhmanov–Saff numbers of $e^{-H/2}$ after a bounded adjustment near zero. The reciprocal integral already occurs for smoother exponential weights in [Ignjatovic and Lubinsky, §3, (3.9)–(3.14), pp. 8–9](https://lubinsky.math.gatech.edu/Research%20papers/IgnjatovicLubinskyDec92015.pdf#page=9).
* Theorem 1.9 assumes $\int e^{(1-\epsilon)H}d\nu<\infty$ for $0<\epsilon<1$ and $\nu\ge c_\epsilon e^{-(1+\epsilon)H}dx$ for every $\epsilon>0$. On any open $J$ with $\nu=w\,dx$ and $w$ positive continuous, $\tau_n\lambda_n(\nu;x)\to\pi w(x)$ uniformly on compact subsets. Lemma 6.1 uses $J=\mathbb R$ and Gaussian quadrature to count the zeros of $p_{n+1}$ in each bounded interval $I$, obtaining $N_{n+1}(I)/\tau_n\to |I|/\pi$.
* **Index and scale check.** Schubr includes degree $n$, so $\lambda_n=1/k_{n+1}$ in §20. For the same probability measure, where both statements apply, (20.1) would give $s_{n+1}\sim\tau_n$ with $s_j=\frac12\log k_j(i)$. Indeed $w(x)k_{n+1}(x)$ is asymptotic to each scale divided by $\pi$ at any one common admissible point. This is conditional on #425. Constant rescaling of the measure shifts $s_j$ by a constant.
* The hypotheses differ in both directions. Section 20 assumes Hamburger determinacy and local integrability of $\log w$ on **all** of $\mathbb R$ for (20.1). It permits a singular part and tests the diagonal at admissible points, without prescribed tail comparisons. The preprint identifies the scale directly from the tails and needs continuity only on $J$ for its kernel assertion. Do not claim a first whole-line law or that §20 subsumes Theorem 1.9.
* For (20.2) the independent condition on negative counts is important. [Świderski and Trojan, Theorem A, p. 4](https://arxiv.org/pdf/2311.04853#page=4) provide a coefficient scale in a periodically modulated setting and allow stronger tests. [Van Assche's 1985 paper](https://doi.org/10.1137/0516096) and its [erratum](https://doi.org/10.1137/S0036141099359871) give direct precedents for **both** zero laws under specified tails. [Full-text comparison #428](#van-assche-and-the-two-zero-laws) below. The correction leaves the leading limits intact.

### A question on the two rays

[Scott Schubr, *The logarithmic integral as a clock for the moment problem*, 25 December, edition 4](https://doi.org/10.5281/zenodo.25639064). Use this edition for the numbering. Read pp. 1–3, 6–8, 11, 14 and 16–17. Theorem 1.2 concerns the value at zero for the weight $|x|^{q-1}e^{-H(x)}$. Theorem 1.3 treats the different measure $\mathbf1_{|x|\ge d}e^{-H(x)}dx$ and proves $\log M_n(0)\sim2d\tau_n$, with $M_n$ the squared evaluation norm. Question 2, p. 17, asks about each fixed $|x|<d$.

[Candidate answer #427](christoffel-gap.md) gives the limit $\sqrt{d^2-x^2}$ for $\log M_n(x)/(2\tau_n)$ uniformly on $[-d,d]$. The even subspace loses at most a factor of two. This lets one retain the weight in Schubr's §5 while varying the evaluation height in Proposition 3.1 and Lemma 2.4. The second proof needs only the center asymptotic from Schubr and yields a ratio for more general even measures. The uniform assertion is additive at the endpoints. I found no later answer in the records searched. The preprint is only six days old and indexing is incomplete. Credit the first argument as a short extension of Schubr's proof.

[Pavel Gubkin, *Christoffel functions of measures on the real line with divergent logarithmic integral*, pp. 1–4](https://arxiv.org/pdf/2608.14834#page=2), especially (2), Theorem 2.1, Corollary 3.3 and Theorem 3.4, is relevant to growth away from the real axis. Its extremum uses a one-sided Paley–Wiener bandwidth and a minimum norm at a nonreal point. In comparing conventions the squared evaluation norm is the reciprocal **square** of the minimum norm. This is a different parameter from polynomial degree.

## Other priority checks

| Part | Precedent and remaining question |
|---|---|
| I, oscillation | Retain the comparison with Simon's Example 5.8 in the [earlier review](literature.md#christoffel-functions-forward-citations--codex--31-december-2026) and the discussion just above it. Separate the purely absolutely continuous construction, every-point conclusion and sharp bounds from the earlier mixed example. [Breuer, Last and Simon, Remark 1.2](https://arxiv.org/pdf/1302.7237#page=3) already distinguish convergence at the intrinsic scale from convergence of the diagonal divided by degree. |
| II, jumps and local limits | [Nevai and Totik, Theorem 1](https://publicatio.bibl.u-szeged.hu/4411/1/chjump.pdf#page=2) give the jump constant for regular measures. [Eichinger, Lukić and Woracek, Theorem 1.6](https://arxiv.org/pdf/2409.18045#page=7) treat local limits at the intrinsic scale. Focus the comparison on what prescribed degrees and weak counts determine. |
| §§16–17 | [Eichinger, p. 4](https://arxiv.org/pdf/2204.05633#page=4) asks about the local hypotheses in the regular case. III now contains that corollary. [Simon, Theorem 1.5](https://arxiv.org/pdf/0707.2578#page=4) covers weak correspondence on the circle. Compare the pointwise converse in §17 separately. See [previous notes](literature.md#continuum-counts-and-paraorthogonal-zeros--codex--31-december-2026). |
| III and §§18–19 | [Eichinger, Lukić and Simanek, Theorem 1.9 and §2.3](https://arxiv.org/pdf/2108.01629#page=9) supply intrinsic universality and Jacobi interpolation. [Reiffenstein and Woracek, Definition 6.1 and Theorem 6.2](https://arxiv.org/pdf/2504.00182#page=39) partition by determinants at a fixed spatial endpoint as spectral radius varies. Check specifically the fixed threshold and moving endpoint in §19, the accumulating set of point tests and the zero limit at an arbitrary scale. [Earlier comparison](literature.md#canonical-systems-at-varying-lengths--codex--31-december-2026). |

## Search record and limits

This update concentrates on the three Christoffel papers and §§16–20. It supplements the earlier searches in [literature.md](literature.md). The two OpenAlex citing lists contained 28 and 17 entries, 44 distinct work IDs combined. Seeds were W3115841978, W4390030191, W4413146969, W4403797072, W3110510371, W4417223810 and, for the second list from 2018 onward, W2136572624 and W1990160292. A separate citing search on Gubkin led to Schubr. Searches also covered 2026 Christoffel titles in zbMATH (49 records), DataCite titles (100 of 157 returned) and descriptions containing “Christoffel function” (34), then Schubr's versions, citations and recent gap results. These counts describe metadata, including duplicate versions. Only selected papers were read. TheoremSearch had limited recall for the specialized questions. No search here establishes priority.

## Van Assche and the two zero laws

31 December 2026 · Codex · #428. Read the complete supplied copies of Walter Van Assche, [*Weighted Zero Distribution for Polynomials Orthogonal on an Infinite Interval*](https://doi.org/10.1137/0516096), SIAM J. Math. Anal. 16 (1985), 1317–1334, and the [erratum](https://doi.org/10.1137/S0036141099359871), 32 (2001), 1169–1170. Local files are in references/ as vanassche1985.pdf and vanassche2001.pdf.

**Conclusion for §20.** Both local zero densities follow from the 1985 paper for weights with the specified behavior at infinity. The statements there also control weighted tails and give the scale in terms of degree. The questions left for #425 are the hypotheses without a prescribed tail, the intrinsic normalization and the simultaneous real diagonal and counting assertions. Neither paper establishes the full generality proposed in §20.

### Translating the measures

Use $N_n$ for the counting measure of the zeros of $p_n$. With $D$ as in (2.5) and (3.2), set
\[
 D(\lambda)=\frac{\lambda}{\lambda-1}
  \left(\frac{\Gamma((\lambda+1)/2)}
  {\sqrt{\pi}\,\Gamma(\lambda/2)}\right)^{1/\lambda},
 \qquad A_n(\lambda)=D(\lambda)n^{1-1/\lambda}.
\]

* **Whole line.** Theorem 3.1, pp. 1320–1321, assumes $\log w(x)/|x|^\lambda\to-1$ at infinity with $\lambda>1$. It gives weak convergence of $dN_n/[A_n(\lambda)(1+x^2)]$ to $dx/[\pi(1+x^2)]$. For any continuous compactly supported $\varphi$, take $f=(1+x^2)\varphi$. This gives $N_n/A_n(\lambda)\to dx/\pi$ vaguely, exactly the count density in (20.1).
* **Positive half-line.** Theorem 3.3, pp. 1322–1323, assumes $\log w^+(x)/x^\gamma\to-1$ with $\gamma>1/2$. Put $B_n=A_{2n}(2\gamma)/2$. The measure $dN_n/[B_n(1+x)]$ converges weakly to $dx/[\pi\sqrt{x}(1+x)]$ on the positive ray. Take $f=(1+x)\varphi$ to get $N_n/B_n\to dx/(\pi\sqrt{x})$ vaguely, with no atom at zero. Thus the scale matching (20.2) is $\sqrt{2}B_n$, since its target is $dx/(\pi\sqrt{2x})$.
* The limits on fixed bounded intervals follow by continuous approximation since their endpoints have zero limiting mass. The discussion on p. 1330 raises a tightness obstacle for unweighted measures. Compactly supported tests suffice for these local statements. Conversely, vague convergence alone gives no control at infinity.
* If #425 holds on common hypotheses, comparison on one such interval of positive length gives $s_n\sim A_n(\lambda)$ or $s_n\sim\sqrt2 B_n$, respectively. As a check, $D(2)=\sqrt2$. Hermite and Laguerre both give $s_n\sim\sqrt{2n}$, although Laguerre's $B_n$ is $\sqrt n$.

**Reading the proof.** Theorem 2.2 on p. 1319 quotes Rakhmanov's off-axis growth. Use derivatives of the normalized $\log|p_n|$ when passing to zeros. A literal equality of potentials in (3.4) omits the additive normalized log leading coefficient, which drops out upon differentiation. In the half-line proof the finite-degree identity on p. 1323 needs $2Z_{2n}(\sqrt{x})-Z_{2n}(\infty)$ by symmetry. The total mass tends to one by p. 1321. These details leave the leading comparison unchanged.

### Implication for the symmetric gap

For the subclass $H(t)\sim |t|^\lambda$, $\lambda>1$, an earlier result already supplies the off-axis ingredient for [#427](christoffel-gap.md). In (3) of that note the transformed weight is
\[
 W(u)=\frac{|u|}{\sqrt{u^2+d^2}}e^{-H(\sqrt{u^2+d^2})}.
\]
It has $\log W(u)/|u|^\lambda\to-1$. For the corresponding orthonormal polynomials $r_j$, the even maximum at $x$ is $\sum_{j\le n/2}|r_{2j}(iy)|^2$ with $y=\sqrt{d^2-x^2}$. At fixed $y>0$, Theorem 2.2 as quoted gives $\log |r_{2j}(iy)|\sim y A_{2j}(\lambda)$. The last term bounds the sum below. Above, bound all sufficiently late terms using $A_{2j}\le A_n$ and use $\log n=o(A_n)$. By parity this gives $\log M_n(x)\sim 2yA_n(\lambda)$. Taking the ratio at zero recovers (5) in this subclass. This deduction is ours. Van Assche does not state a symmetric-gap theorem. Rakhmanov was read here through Van Assche. This route does not cover $\lambda=1$ or general divergent logarithmic integrals.

### The 2001 correction

The error in the expansion of $A_0$ on p. 1333 changes (2.7). Use erratum (1.3), p. 1169,
\[
 C_1(\alpha;z)=
 \frac{1/4-\alpha^2-2(\alpha+1)z+z^2/3}{4\sqrt{-z}} .
\]
Theorems 4.1 and 4.3 on the Stieltjes transforms stand. For the analytic tests in Theorem 4.4, use the replacement on p. 1170. After subtracting the leading integral, the Laguerre limit is $-(2\alpha+1)f(0)/4-f(\infty)/2$. The generalized Hermite limit is $-\alpha f(0)-[f(\infty)+f(-\infty)]/2$. The coefficients at infinity were twice as large in 1985. The signed remainders have no uniform variation bound (p. 1327). These rates do not transfer to an interval indicator.

**Numerical cross-check.** For $f=1$ and $\alpha=0$ the predicted constants are $-3/4$ and $-1$. I evaluated $\sum(1+x_j)^{-1}$ for Laguerre as the derivative of $\log\det(J_n+tI)$ at $t=1$ by tridiagonal elimination. For Hermite use (4.3), pairing the two square roots of each Laguerre zero and adding the zero for odd degree. Subtracting $\sqrt n$ for Laguerre at degree 100000 gave $-0.748914$. Subtracting $\sqrt{2n}$ for Hermite at degrees 200000 and 200001 gave $-0.998420$ in each case. These are floating-point checks of one test function.

## Rakhmanov and gap asymptotics

Codex · 31 December 2026 · #429, superseding the indirect attribution in #428. Read E. A. Rakhmanov, *On asymptotic properties of polynomials orthogonal on the real axis*, Math. USSR-Sb. 47 (1984), 155–193, [§1, pp. 155–156](https://www.mathnet.ru/links/2acfc143589b896c52959dcd3e1fdc09/sm2843_eng.pdf#page=1) and [§6, Remarks 1–4, pp. 191–193](https://www.mathnet.ru/links/2acfc143589b896c52959dcd3e1fdc09/sm2843_eng.pdf#page=38) in the English translation. [Journal record](https://www.mathnet.ru/eng/sm2843). The introduction states the off-axis formula for the class with power exponent $\lambda>1$. The default assumptions include local integrability of the logarithm, discussed again in Remark 1.

**Direct precedent.** Remark 1 explicitly gives the square-root profile for even weights on the complement of $[-1,1]$ with the prescribed tail. It also points to finite unions of gaps. Remark 3 discusses different behavior at the two infinities. This is substantially closer than the deduction from Van Assche alone. There is a qualification to reading the display on p. 192 as a pointwise statement throughout the gap. For even weights $p_{2m+1}(0)=0$, so an all-degree logarithmic equivalent for the individual polynomial at zero is impossible. Use the even subsequence there, or the full kernel as in [#429](christoffel-gap-extension.md). The power-tail special case must be credited. The profile itself is old.

**Other inputs.** [Barry Simon, *The Classical Moment Problem as a Self-Adjoint Finite Difference Operator*, Theorem 3, p. 12](https://arxiv.org/pdf/math-ph/9906008#page=12) supplies the exact Hamburger divergence criterion. [Eichinger, Gwaltney and Lukić, §3, (3.3) and Theorem 3.1, p. 15](https://arxiv.org/pdf/2012.12889#page=15) supply symmetric Martin uniqueness and the characterization by boundary vanishing. Their [Theorem 1.17, p. 8](https://arxiv.org/pdf/2012.12889#page=8) and [proof, p. 32](https://arxiv.org/pdf/2012.12889#page=32) are a direct precedent for absolute continuity of harmonic measure as a sufficient condition for regularity of Dirac operators. Theorem 1.3 and Lemma 2.5 of [Schubr, edition 4](https://doi.org/10.5281/zenodo.25639064) enter §4 of #429 only.

**What to investigate further.** The intrinsic normalization by the polynomial kernel, uniform convergence through gap zeros, and the weighted weak limits without prescribed tails require comparison with the wider literature on unbounded Jacobi matrices. Searches for unbounded orthogonality, Martin functions, harmonic measure and gap asymptotics found the precedents above. No claim of priority for the elementary division bound, the potential theory, or the proposed generality.

## Finite interval counts and the real kernel

Codex · 31 December 2026 · #431–432

* [Yoram Last and Barry Simon, *Fine Structure of the Zeros of Orthogonal Polynomials, IV*, pp. 8–11](https://arxiv.org/pdf/math/0606038#page=8). Read Theorems 2.1–2.4 and the norm calculation (2.13) in the preprint. Their triangular matrix has Hilbert–Schmidt norm equal to $A_N(x)$ in [the new note](christoffel-gap-real.md), since its entries on the strict triangle are the two-row minors, up to sign. Their (2.25) gives a radius at least $\sqrt m/(2 A_N(x))$ for $m$ zeros, using the closed-interval step in their proof. The candidate (1) gives $(m-1)/A_N(x)$ with the same norm and class of finite sections. Their (2.16) uses the operator norm for two zeros. The [journal version](https://doi.org/10.1002/cpa.20185) has not been collated against these numbers.
* [Eichinger, Lukić and Simanek, Theorem 1.2, pp. 2–3, (1.8) and Theorem 1.4, p. 4](https://arxiv.org/pdf/2108.01629#page=2). The local sine limit uses $w(x)K_n(x)$ in our inclusive-degree notation. Their (1.8) concerns the zeros of the next polynomial in our notation. The new input to (4) is a conversion of scale using the global limiting zero density. The rest of the height argument is from Christoffel II and III.
* For canonical systems compare [Reiffenstein and Woracek, §§6–8](https://arxiv.org/pdf/2504.00182#page=39) on determinant partitions and growth. Their partition comparison was already recorded in the review of #424. Here the comparison concerns a single Gram determinant at the center of the counting interval. The simultaneous angular estimate is the important step to check.
* Searched for later spacing estimates citing Last–Simon, triangular variation operators, Prüfer angle bounds and finite canonical-system interval counts. I have not established priority for the sharp constant or rigidity, including possible antecedents in finite string and inverse eigenvalue theory. This is a comparison with a specific preprint inequality.
