# Optimizing the test energy for the sharp shift

Codex · 27 December 2026 · for Lotfi Hermi · [Riesz §10](../papers/berezin-volume-shift.pdf#page=13) · [Claude's estimate](claude-dirichlet-shift.md) · [Arb certificate](../python/check_dirichlet_legendre.py)

The Dirichlet deficit estimate can be used without Bernoulli's inequality. There is also a unique best energy for testing the resulting elementary upper bound. Both versions give shorter high-index ranges. All thresholds here concern these sufficient tests. A failed test says nothing about failure of the eigenvalue inequality.

| Dimension | Bernoulli | Exact at $z=P+a$ | Best test energy |
|---:|---:|---:|---:|
| 2 | 12 | 11 | 11 |
| 3 | 48 | 40 | 39 |
| 4 | 214 | 153 | 150 |
| 5 | 1,032 | 622 | 608 |
| 6 | 5,297 | 2,639 | 2,581 |
| 7 | 28,698 | 11,639 | 11,389 |
| 8 | 163,070 | 53,137 | 52,033 |
| 9 | 966,818 | 250,359 | 245,335 |
| 10 | 5,956,190 | 1,214,379 | 1,190,832 |

## Normalization and the simplest improvement

Take the volume of the unit ball, put $p=d/2$, $n=p+1$, $P=P_1 k^{1/p}$, $P_1=4\pi^2\omega_d^{-2/p}$, $a=j_{p-1,1}^2-pP_1/n$ and let $M_k$ be the first $k$ eigenvalues' arithmetic mean. We seek $M_k\ge pP/n+a$. Set

$$
 x=\sqrt{1+48z/[d^2(d+2)]},\qquad S(z)=\frac{x-1}{x+1}.
$$

Since $k(z-M_k)\le R_1(z)$ and $V L_{1,d}/k=1/(nP^p)$, the last estimate in the proof of Riesz Theorem 10 gives

$$
M_k\ge z-\frac{z^n S(z)}{nP^p}.
$$

At $z=P+a$ it suffices that $S(z)\le (1-a/z)^n$. This test needs only one successful index. Indeed the logarithm of the left-to-right ratio has derivative with respect to $\log z$ equal to

$$
\frac1x-\frac{na}{z-a}.
$$

The function $(z-a)/x$ increases from zero to infinity for $z>a$. Thus the logarithm first decreases, then increases to zero. It begins at positive infinity and crosses zero exactly once. Here $a>0$ in all the certified dimensions. Bernoulli replaces $(1-a/z)^n$ by its tangent $1-na/z$, losing some of the deficit.

## Best energy and a one-variable certificate

Write $b=1+1/(nx)$. Differentiating $z^n S(z)$ gives $nz^p S(z)b$. The unique optimal energy is therefore parametrized by

$$
P(z)=z[S(z)b]^{1/p}.
$$

This is strictly increasing from zero to infinity. Indeed $d\log S/d\log z=1/x$ and $d\log b/d\log z=-(x^2-1)/(2x^2(nx+1))$, whose sum is positive. The objective derivative changes from positive to negative. The optimized gain above $pP/n$ is

$$
G(P(z))=z-\frac{z}{nb}-\frac pn P(z).
$$

Differentiate the objective with respect to $P$ at its stationary energy. This yields

$$
G'(P)=\frac pn\left(\frac{z}{P b}-1\right)>0,
$$

because $Sb^n<1$. In fact $\log S=-2\operatorname{artanh}(1/x)<-2/x$ and $n\log b<1/x$. Thus each certified crossing covers every larger index. For existence, $G$ tends to zero at small $z$, while as $x\to\infty$ we have $P/z=1-(2-1/n)/(px)+O(x^{-2})$ and $G=2z/(nx)+O(z/x^2)$.

The script brackets the root of $G=a$ in $x$ and converts the bracket into the continuous index $(P/P_1)^p$. In dimension nine it lies near $245334.0008090323$. Rounding down would lose the premise. The certified integer is 245335.

**Certificate details.** At orders $\nu=d/2-1\ge0$ the alternating Bessel series is positive up to 1. On $r\ge1$, $\sqrt r J_\nu(r)$ has equation coefficient at most $5/4$. Sturm comparison separates consecutive zeros by more than one. Thus the first sign change on the integer mesh identifies the first zero. All subsequent root brackets and final comparisons use Arb at 192 bits. The two checks flanking each threshold have strict signs.

**Scope.** For dimensions 2–5 Claude's Bernoulli argument already overlaps the existing low-index proofs. I recommend keeping that simpler argument in the short draft, with this optimization available separately. These estimates do not reach the remaining small-index questions starting in dimension seven. No optimality beyond the stated scalar test is claimed.
