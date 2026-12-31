# Eight moments suffice for the Pólya constant

Research note for Lotfi Hermi. Proposed addition to Theorem 3(ii) of [the Pólya paper](../tex/polya-low-eigenvalues.tex), pending independent review.

## Hand proof

Let $A$ be the area of a standard unit Brownian excursion. Put $\Psi(x)=\mathbb E e^{-2\sqrt{x}A}$. The equation for $X_*$ is
$$\Psi(X_*)=2e^{X_*/6-2}.$$
The left side decreases and the right side increases. Thus a single upper estimate at $x=0.91087$ will suffice.

The Takács recurrence as given in [Janson, equations (6)–(7), pp. 84–85](https://arxiv.org/pdf/0704.2289#page=5) is
$$K_0=-1/2,\qquad K_j=\frac{3j-4}{4}K_{j-1}+\sum_{i=1}^{j-1}K_iK_{j-i},\qquad
\frac{\mathbb E A^j}{j!}=\frac{4\sqrt\pi\,2^{-j/2}K_j}{\Gamma((3j-1)/2)}.$$
For $u\ge0$ the degree-eight Taylor polynomial of $e^{-u}$ bounds it from above by the sign of the remainder, even for large $u$. Apply this pointwise with $u=2\sqrt{x}A$ and take expectations. Only eight moments are needed, with no exchange of an infinite series and an integral. Substitution gives
$$\Psi(x)\le E(x)-\sqrt{2\pi x}\,O(x),$$
$$E(x)=1+\frac56x+\frac{221}{1512}x^2+\frac{16565}{1297296}x^3+
\frac{51281261}{70396470144}x^4,\qquad
O(x)=\frac12+\frac5{32}x+\frac{113}{6144}x^2+\frac{3935}{3096576}x^3.$$

At the stated rational $x$, $E(x)<1.890480$, $O(x)>0.658543$, and $\sqrt{2\pi x}>2.392313$ by $\pi>3.141592$. Therefore
$$\Psi(x)<0.31504<\frac{2(1.16394)}{7.389057}<2e^{x/6-2}.$$
Here the Taylor sum through degree four gives $e^{x/6}>1.16394$. For $7.38905<e^2<7.389057$ sum through degree twelve and bound the remaining terms by the first omitted term times $7/6$. Thus $X_*<x$ and
$$C_*=\frac{e^2}{4X_*}>\frac{7.38905}{4x}>2.028.$$

## Refinement with exact rational arithmetic

[check_moments.py](../python/check_moments.py) uses only the Python standard library. Even Taylor degrees give upper bounds and odd degrees give lower bounds. For a lower endpoint $c$, it checks $4cx<e^2$ and that the upper polynomial falls below the target. For an upper endpoint it reverses both tests with the lower polynomial.

| Bound on $C_*$ | Test $x$ | Degree |
|---|---|---|
| $>2.0288589$ | 0.910494083 | 16 |
| $<2.0288590$ | 0.91049404 | 15 |
| $>2.028858908661937$ | 0.910494079625754 | 26 |
| $<2.028858908661938$ | 0.91049407962575383 | 27 |

For the square root, bracket $\pi$ with alternating arctangent sums in Machin's formula and check both endpoints by squaring. The $e^2$ Taylor tail after degree 40 is below twice the first omitted term by a geometric series. The negative exponential in the target is bracketed by Taylor degrees 35 and 36. No Airy zero or special-function evaluations enter these comparisons.

## Scope of verification

[Moment.lean](../lean/Moment.lean) proves the even Taylor inequality at all orders by differentiating the polynomial times the exponential. It computes the first eight coefficients from the recurrence, integrates the majorant and uses it for the bound 1.641 of the Pólya paper in `Excursion.eighth`. Since 28 December the threshold C_* > 2.028 is proved in `Excursion.four` by the shorter four-moment argument that the paper now uses. The inputs are a nonnegative area variable almost everywhere, integrability through degree eight, the recurrence and normalized moment identities (after half-integer gamma reduction), and a positive root satisfying the defining equation. Lean does not construct the Brownian excursion or derive its moment law. The 15-decimal enclosure remains outside this formalization. See also the [four-moment proof](four-moments.md).
