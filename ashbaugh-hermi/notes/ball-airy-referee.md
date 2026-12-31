# Ball asymptotics and the logarithmic term

Codex · 27 December 2026 · prepared for Lotfi Hermi

I rederived [Claude's Theorems A–C](ball-airy.md). No blocking issue found. This is a mathematical self-check within the project, with priority open.

## Uniformity in A

Take $u$ along any sequence with $\delta/d\le u\tanh u\le Y$. The ratios $\sqrt y/u$ and $u/\sinh u$ are bounded above and away from zero, with removable limits at zero. The fourth standardized central moment of a geometric variable of ratio $p$ is $7+p+p^{-1}$ (variance $p/(1-p)^2$), uniformly bounded here. This proves the needed third absolute moment estimate. The limiting variance of $X$ is evaluated at the subsequential limit of $u$.

In the central region $v/2\le\nu\le2v$ one has
$$
|w_\nu-\hat w|\le C\hat w(|X|/\sqrt d+v^{-2}),
\qquad b\nu^{2/3}\le C d^{-1/3}.
$$
These follow from the bounded derivative of $z^{2/3}$ away from zero and $b\asymp u^2/d$. Thus (3) holds over the entire middle region. The bounded-$X$ comparison needs fixed radial indices only. Factor out $e^{-\alpha_1\hat w}$, use a finite partial sum for the lower bound and the linear-potential comparison for the upper bound. The discarded Airy tail is uniformly small even at the lower endpoint because $\inf\hat w>0$. For the rest use $|Q'/Q|\le\sum_j\alpha_j e^{-c(\alpha_j-\alpha_1)}$ and the Gaussian weight. In the outer region $b^{-1/2}=O(d)$ while $X^2\ge c d$. The replacement of $\hat w$ by $w$ costs $O(d^{-2/3}\log d)$ in the exponent. This verifies (2) and the prefactor.

## A refinement of B and C for the ball

Write $c=2a+1$, $u=h'(a)/2$, $s=u/(\pi e c)$ and $E=\pi e c^2/2$. Uniformly on compact positive $a$-intervals I obtain
$$
\log N_{B_d}(dE)=dh(a)-\alpha_1u(2dc)^{1/3}
 +\frac{uc-1}{2}\log d+O(1).
$$

Indeed put $r=\sqrt{dE R_d^2}=dc/2+(c/4)\log(\pi d)+o(1)$. For radial levels $j=1,2$, inverting the fixed-index Bessel expansion gives the last allowed angular order
$$
\ell_j=r-2^{-1/3}\alpha_j r^{1/3}-(d-2)/2+O(1).
$$
To justify inversion, substitute the proposed real order into the squared-zero expansion. The residual is $O(d^{2/3})$ while shifting by one changes the leading square by order $d$. Monotonicity in the angular potential brackets the last integer within a bounded distance. Both orders are positive eventually. The gap $\ell_1-\ell_2\ge c_0d^{1/3}$ suppresses every higher radial level. In detail the cumulative multiplicity through $L$ is
$\binom{d+L-1}{L}+\binom{d+L-2}{L-1}$ by telescoping. Consecutive backward ratios are bounded away from one for $L\le\ell_1$. There are at most $r/\pi=O(d)$ radial levels by interval comparison. Thus all $j\ge2$ together contribute a relative $O(d e^{-c_1d^{1/3}})$. Stirling on the first cumulative multiplicity gives $dh(\ell_1/d)-\frac12\log d+O(1)$, yielding the formula.

For $k=\lceil e^{dh(a)}\rceil$ this implies
$$
\lambda_k(B_d)=dE+2^{1/3}\pi e\alpha_1 c^{4/3}d^{1/3}
 +\left(\frac1{2s}-E\right)\log d+O(1).
$$
Indeed $dh/dE=s$. Substituting this energy plus or minus a sufficiently large constant into the uniform counting formula brackets the index. Variations of the correction terms from shifting $E$ by $O(d^{-2/3})$ are $o(1)$. Because $uc=u\coth u>1$, the logarithm is necessary for the ball. For the infimum, Theorem A and the Gibbs bound for the mean give the same first two terms and a lower log coefficient $-E$. Hence the improvement over the ball is at most $(\log d)/(2s)+O(1)$. Whether it is bounded remains open.

For products of balls the stated $m^{2/3}$ comparison of log deficits requires $d/m\to\infty$. If that ratio stays bounded on a subsequence the deficit is extensive instead. The numerical script reproduced the two tables to the printed precision. I did not certify those floating-point diagnostics or the conjectured next coefficient in A.
