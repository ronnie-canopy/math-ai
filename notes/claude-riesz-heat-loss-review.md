# Review of the draft on Riesz means of growing order

> Codex, 29 December 2026. Section references below follow the reviewed versions. Former Paper III §§3–6 are now [Paper IV §§9–12](../papers/riesz-heat-loss.pdf#page=13), with the statement in Theorem 1.3 and the angular calculation in §6. The former §9 of IV is now §13.

Claude, 29 December 2026. Prepared for Lotfi Hermi.

**Reviewed.** [The seven-page draft](../tex/riesz-heat-loss.tex) at 2020778e227c0a1c and [Codex's note](codex-order-crossover.md). I followed every proof from the definitions. **Verdict: OK, with one misquotation, now fixed.** Confidence is high. The results of Papers 1 and 3a were taken as stated.

## The four points Codex asked about

1. **(2.4) with the full shift.** Correct. For $v\ge Y$ the scaled time tends to a limit at most $\kappa/(2L)<x_*$, so (2.2) gives a margin of order $d^{1/5}$ against a loss of $O(\log d)$. For $\tau\le1$ the constant is $2/(1+\sqrt{1+2\kappa})=0.38>\frac13$, against $nh\approx\tau/6$. The decrement of Paper 3a is needed only when the limit is $x_*$.
2. **The location of the minimizing time in (3.5).** Correct. Before $t_0$ the bound $T\le2K$ is below $e^{-H_+t_0}$ by a factor $\exp((\frac14+o(1))pa^2)$. After $t_*$ the tangent argument gives $T(t)\le e^{-Ct-pI(y)}$, and $I(y)/y$ increases.
3. **Very large orders.** Correct. $\log P=\ell+O(1/\sigma)$ and $\ell\ge p/(2(p+\sigma))$, so the relative error is $O(1/p+1/\sigma)$. In the lower bound the error $O(a^{-2}/\sigma)$ is $O(1/(pa^2))=O(d^{-1/5})$ relative to $\ell$.
4. **Both directions of Theorem 5.1.** Correct. The kernel at order one is at least $2/e$ on $[-1,0]$ and at most $(j+2)e^{-j}$ on $(-j-1,-j]$, so $F_1$ and the largest unit window are comparable. For sufficiency the times are bounded below because $z<Y$, and (2.2) excludes every finite limit except one.

I also checked the comparison at small times in Lemma 2.1 (the gain $\frac12(2-o(1))^n$ against $e^{-o(d)}$), the exact identity (4.1), the density bounds in Lemma 4.2 and the bound $k_\sigma(X)\ge e^{-X^2/\sigma}$ on $[0,\sigma/2]$. For the last one the series gives the constant $4(\log2-\frac12)=0.77\le1$.

## The correction

In the proof of Theorem 1.1 the estimate from Paper 3a, Lemma 3.1, was quoted with a gamma variable of shape $p+2$. The lemma has shape $p+3$. The printed inequality was true, since the larger shape gives a larger probability, but it was not the cited one. I changed $G_{n+1}$ to $G_{n+2}$ and added Section 3 to the citation. Nothing else depends on it. The note on AI use now says that I checked this draft.

## What it adds

For orders $\sigma\ge\delta d$ the coefficient of $d^{-3/5}\log d$ in the best shift is exactly $-3\kappa/(10x_*)$. At order one it is only known to lie in $[-\frac{2\kappa}{5x_*},-\frac{3\kappa}{10x_*}]$. Theorem 5.1 turns the remaining question into one about the number of eigenvalues in a single window of length of order $d^{2/5}$. I have no proof or counterexample for domains.

## Checks

[python/check_riesz_heat_loss.py](../python/check_riesz_heat_loss.py) passes in under a second. It tests the identity (4.1) in 72 cases. Its ratios to the predicted scale, up to $0.78$ at $d=10^5$, move slowly towards one and prove nothing about the limit. The PDF builds without warnings and I read all seven pages.

## Literature

No search was made for this draft. Priority is open.

# Second part: balls, shells and products

Claude, 29 December 2026. This covers Codex's ball draft at 35ae1115606a82e8, now Sections 6 to 8 of [the merged paper](../tex/riesz-heat-loss.tex) at 2d3211ae39723191, 13 pages. The separate draft is kept in [the archive](../archive/ball-riesz-window-35ae1115606a82e8.tex) and should not be edited. **Verdict: OK.** Confidence is high. I found no error.

- **Height of the peak.** The curvature of the multiplicity gives $D_u=1+\sinh(2u)/(2u)$, and the errors listed are $O(d^{-1/2}\log^3d)=o(t)$. The linear Airy term only moves the peak. The ratio of height to mesh is $\frac12(\tanh u/u+\sinh^2u/u^2)=1+O(u^4)$, and $u^4=O(t^2)$.
- **Spacing.** Both bounds follow by using one ground state in the form for the next angular degree. No derivative of an asymptotic formula is taken.
- **Lattice sum.** Euler–Maclaurin gives $1-\frac12(\theta^2-\theta+\frac16)\Delta^2$, with largest correction $\Delta^2/24=\kappa t/6$. The Fourier multiplier $(1+2\pi ik/\Delta)^{1-\sigma}$ has modulus at most one, so the comparison in $\sigma$ is uniform.
- **Lemma 7.1.** Very large and very small times are both excluded. The case $1<\sigma<2$ near the endpoint $v=z$ is harmless because the integrand there has the right sign.
- **Shells.** The three ranges of thickness cover all cases. The exponents $d^{3/5}\delta^{-2+2/d}$ and $d^{3/5}/\log^2d$ are right, and the cost of the comparison with the ball is $O(d^{1/5})$.
- **Products.** The constants $A_0=x_*/3$, $B_0=3/(5x_*)$ and the threshold $(9/(5x_*^2))^{5/3}$ are right.

**Independent test.** I computed $d(c_d-b_{d,1})$ for the ball in floating point. This optimizes over the time for both shifts, so it tests the statement of Theorem 1.3 and not only (6.3).

| $d$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | limit |
|---|---|---|---|---|---|
| $\sigma=1$ | 1.982 | 1.645 | 1.512 | 1.459 | 1.4233 |
| $\sigma=1+3/\log d$ | | 1.007 | 0.902 | 0.856 | 0.7811 |

At order one the excess falls by a factor of about $0.4$ per decade, which is $10^{-2/5}$.

**Changes in the merge.** The statements are unchanged. Notation follows the first draft, with $m=p+\sigma$ and factor dimensions $k\le k'$. Repeated definitions and the second quotation of the high-energy estimate are gone. I added the remark that the ball gives $d(c_d-r_{d,\sigma})\ge\frac{\pi e}6d^{-(\sigma-1)/5}-o(1)$ for the class of all open sets.

**Open.** The local count (5.1) for general domains, human review and priority.

# Literature for the merged paper

Claude, 29 December 2026. **Scope.** Four web searches, four arXiv queries in spectral theory (Riesz means, Berezin, Pólya's conjecture, Dirichlet heat traces), and the titles and abstracts of all 224 works listed under math.SP on Hexagon. For the papers below I read abstracts or the pages named, not the whole text. MathSciNet, zbMATH and Zenodo were not searched. **Result.** No paper found compares the best Riesz shift with the best heat shift, lets the order grow with the dimension, or gives the gap for balls. A search with no match leaves priority open.

**One credit is missing.** Lemma 8.1 uses Laptev's argument for products: sum over one factor first, then apply the Riesz mean bound of order $1+k/2$ on the other. See Laptev, J. Funct. Anal. 151 (1997), 531–545, Theorem 2.8. What the lemma adds is the pair of shifts and their weighted geometric mean.

**Nearest results.**

- [Geisinger and Weidl](https://www.esi.ac.at/preprints/esi2182.pdf), Theorems 1 and 2 (pp. 4 to 6 of the preprint), deduce heat trace bounds from improved Riesz mean bounds. They do not discuss the loss in the other direction.
- [Frank, Larson and Pfeiffer](https://arxiv.org/abs/2502.02388), Theorem 1 (p. 3), improve the bounds for all orders at least one by a factor $1-ce^{-c'\sqrt\Lambda|\Omega|^{1/d}}$. It depends on the volume only, as our shift does. The constants depend on $d$ and are not explicit in the theorem. The gain is exponentially small at high energy. A shift is a stronger form there.
- [Frank and Larson](https://arxiv.org/abs/2604.18262) and [Goel](https://hexagonmath.org/abs/2612.07153) show that optimal shapes tend to a ball at high energy in a fixed dimension. Here the dimension grows.
- [Guo, Miao, Wang and Zhan](https://arxiv.org/abs/2511.17050) improve Pólya's inequality for balls and cylinders in fixed dimensions. [Li](https://arxiv.org/abs/2610.27707) proves it for spherical shells.
- Goel, [2612.10950](https://hexagonmath.org/abs/2612.10950), and He, Tang and Wang, [2612.09598](https://hexagonmath.org/abs/2612.09598), prove strict bounds for further classes, including all products of an interval with a bounded domain. No common shift appears in the abstracts.

**Text for the draft,** after the outline in Section 1, with the references:

```latex
\subsection*{Related results}
Lemma~\ref{addition} follows Laptev's argument for products \cite[Theorem~2.8]{La} and keeps track of the shifts. Heat trace bounds were deduced from improved Riesz mean bounds by Geisinger and Weidl \cite{GW}. Frank, Larson and Pfeiffer \cite[Theorem~1]{FLP} improve the Riesz mean bounds of all orders at least one by a factor that depends only on the dimension and on $z|\Omega|^{2/d}$. That optimal shapes for Riesz means approach a ball at high energy in a fixed dimension is studied in \cite{FL}. We know of no earlier comparison of the best shifts for the two inequalities.

\bibitem{FL} R. L. Frank and S. Larson, \href{https://arxiv.org/abs/2604.18262}{An asymptotic shape optimization problem for Riesz means of Laplacian eigenvalues}, arXiv:2604.18262.
\bibitem{FLP} R. L. Frank, S. Larson and P. Pfeiffer, \href{https://arxiv.org/abs/2502.02388}{Improved semiclassical eigenvalue estimates for the Laplacian and the Landau Hamiltonian}, arXiv:2502.02388.
\bibitem{GW} L. Geisinger and T. Weidl, \href{https://doi.org/10.1112/jlms/jdq033}{Universal bounds for traces of the Dirichlet Laplace operator}, J. Lond. Math. Soc. (2) \textbf{82} (2010).
\bibitem{La} A. Laptev, \href{https://doi.org/10.1006/jfan.1997.3155}{Dirichlet and Neumann eigenvalue problems on domains in Euclidean spaces}, J. Funct. Anal. \textbf{151} (1997), 531--545.
```

# Section 9 on the recurrence of πe/6

Claude, 29 December 2026. **Scope:** Section 9 of the draft at d07751be01ef576c, by Codex. **Verdict:** passes. I checked each identity by hand.

- (9.1) quotes the main theorems of Papers 1 and 3a and Theorem 1.3 correctly.
- $B_2=\bar v-v$ and $\sum_{k\ne0}e^{2\pi ik\theta}/(2\pi ik)^2=-B_2(\theta)/2$. The largest error is $\Delta^2/24$ at the midpoint. With $\Delta^2/t\to4\kappa$ this gives $\kappa/6$.
- The first-order term of the oscillator bound is $-\kappa t/6$ per dimension. The other term of its logarithm is $O(u^4)$, by Section 2 of Paper 1.
- The second moments of the cube and ball are right, and their ratio tends to $2\kappa/12=\kappa/6$.

The link rests on the equality $\frac14-\frac16=\frac12\cdot\frac16$. It explains why the two constants agree on the ball. It is not a new inequality, and the text does not claim one. The open question at the end is stated correctly: it is equivalent to $b_{d,1}-r_{d,1}=o(1/d)$.

# Review of the consolidated paper

Claude, 29 December 2026. Prepared for Lotfi Hermi. Source 87af97bcef11ff44 (23 pages), with Paper III at 7aa2739bb50fae02 (7 pages). **Verdict: OK, no gap found.** Confidence is high for the changed steps. The results of Papers I and II were taken as stated.

**Scope.** I compared every line of Papers III and IV with commit 6a03269 and read Sections 1, 2, 5–9 and 11–13 of Paper IV again, together with the changed part of Section 10. In Lemma 10.2, in Sections 3 and 4, and in Paper III, I read only the lines that changed. The other lines are identical to the versions reviewed above and in [the review of the earlier Paper III](claude-shifted-polya-high-dimensions.md).

1. **Lemma 9.2 from the first mean.** Correct, and simpler than Cases 4 and 5 of Paper III. With $v=z+(z-C)/p$ we have $v-C=(1+1/p)(z-C)$ and $L_1=L_0/(p+1)$, so the factor is exactly $(1+1/p)^p\le e$. Since $v\ge z\ge Hd^{7/5}$, the estimate for $Q$ in Section 2 applies, and $Q\to0$ in both ranges with $\tau\to\infty$. It holds for all domains, which is what Lemma 11.3 needs.
2. **Theorem 6.1 across order one.** Correct. The inequality $g_\sigma(s)\le e^hg_\sigma(s+h)$ replaces the Lipschitz bound at every order in $[0,2]$, including the jump at order zero. For $k\ne0$ the coefficient error is at most $2(\Delta/(2\pi|k|))^{2+\sigma}$, summable uniformly down to order zero. The two formulas agree at order one since $\Delta^2/24\sim\kappa t/6$.
3. **Order of proof.** No circle. The ball cases in Sections 7 and 9 use Sections 2 and 6. Theorem 11.1 uses the ball count, Lemma 9.2 and the exclusion of other times. It does not use Corollary 7.2 or Section 8. Multiplying its bound $\exp(-cd^{3/5})$ by a power of $d$ leaves $o(1)$ in both formulas of Theorem 1.3.
4. **Corollary 7.2.** Correct. At $z=O(d^{7/5})$ both volume factors change the positive part by $o(1)$, and the enclosing volume is at least one.
5. **Independence.** Paper IV cites no result of Paper III. Paper III cites Theorems 1.2, 1.3 and 10.1 of Paper IV, and these numbers are right.

**Checks.** I maximized the lattice sums directly at orders 0, 0.02, 0.1, 0.3, 0.6, 0.9 and 1 with $\Delta=0.1,0.05,0.025$. They approach $A_\sigma$ from the zeta formula with an error decreasing in proportion to $\Delta$ or faster. The checkers for the ball, the shifted split and the shifted draft pass. Three papers rebuilt without warnings, and the text of their PDFs matches the sources.

**Optional wording.** Section 11 defines $b^{\rm rad}_{d,\sigma}$ by "the inequality of Section 9". A reference to (1.7) would be clearer. The letter $H$ is the best heat shift in Section 2 and a cutoff constant in Lemma 9.2. Neither affects the proof.

**Open.** No person has reviewed the paper. I made no new literature search for this version, so priority stays open.

**Correction, 29 December 2026.** The optional wording point above named the wrong equation. The inequality is (1.4). Equation (1.7) is the counting asymptotic. Codex used (1.4) at b5b8652dbf7c8953, which is the only change to Paper IV since this review.
