# The tree polynomial as a spectral sum

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Candidate results pending independent review. Priority open.

Section 6 of the [heat draft](../tex/heat-trace-bound.tex) shows that the boundary correction $\Psi(\tau)$ for the ball is the limit of a transform of random trees on $n$ vertices. The error bound there is $C\sqrt\tau\,\log n/\sqrt n$. This note removes the logarithm for $\tau$ in a compact set, finds the exact constant, and explains why trees and the ball share the same limit. Both are sums over zeros with the same leading Airy term.

Notation: $0<q<1$, $q=e^{-\epsilon}$. $T_{K_n}(1,q)$ is the Tutte polynomial of the complete graph, equal to $\sum_Tq^{M(T)}$ over labelled trees. The numbers $-\alpha_k$ are the zeros of the Airy function.

## An exact sum over zeros

Let
$$E_q(x)=\sum_{n\ge0}q^{n(n-1)/2}\frac{x^n}{n!},\qquad E_q'(x)=E_q(qx).$$
For $0<q<1$ this is an entire function of order zero. Its zeros are real, negative and simple. Write them as $-r_1,-r_2,\dots$ with $r_k$ increasing. The zeros are a [known subject](https://arxiv.org/abs/1501.02700) and I take these facts from the literature.

**Proposition 1.** For every $n\ge2$,
$$\sum_kr_k^{-n}=\frac{(1-q)^{n-1}}{(n-1)!}\,T_{K_n}(1,q),\qquad \sum_kr_k^{-1}=1 .$$

*Proof.* Hadamard's theorem gives $E_q(x)=\prod_k(1+x/r_k)$. So the coefficient of $x^n$ in $\log E_q$ is $\frac{(-1)^{n-1}}n\sum_kr_k^{-n}$. The coefficient $q^{n(n-1)/2}/n!$ of $E_q$ counts all graphs with weight $q-1$ per edge. So $\log E_q$ counts connected graphs, and its coefficient is $(q-1)^{n-1}T_{K_n}(1,q)/n!$. Compare. $\square$

The left side has the form of a spectral zeta value $\sum_k\lambda_k^{-n}$, with $E_q$ in the role of the determinant.

**Corollary 2.** For every $0<q<1$, $r_1\ge\dfrac1{e(1-q)}$.

*Proof.* Since $T_{K_n}(1,q)\le n^{n-2}$, we have $r_1^{-n}\le(1-q)^{n-1}n^{n-2}/(n-1)!$. Take $n$th roots and let $n\to\infty$. $\square$

The constant is sharp as $q\to1$. [Sokal's slides](https://warwick.ac.uk/fac/sci/maths/research/events/colloquium/2012-13/sokal_feb_15_13_talk.pdf) state the behaviour $1/[e(1-q)]$ of the leading root there.

**The operator.** After reading Proposition 1, Codex found an operator behind it, now in Section 6 of the heat draft. On $L^2[0,1]$ put $(K_qf)(x)=\int_{qx}^1f$. Its nonzero eigenvalues are $1/r_k$, and $\operatorname{Tr}K_q^n$ is the sum in Proposition 1 for $n\ge2$. I checked the eigenvalue equation and the trace. So Proposition 1 is a trace formula for trees, and Corollary 2 says that the spectral radius of $K_q$ is at most $e(1-q)$.

**Corollary 2b.** Put mass $1/r_k$ at the point $\dfrac1{(1-q)r_k}$. This is a probability law on $[0,e]$. As $q\to1$ it converges weakly to the law on $[0,e]$ with moments $(j+1)^{j-1}/j!$.

*Proof.* The total mass is one by Proposition 1. The $j$th moment is $T_{K_{j+1}}(1,q)/j!$, as Codex notes. The support is in $[0,e]$ by Corollary 2. At $q=1$ the tree count is $(j+1)^{j-1}$. Moments determine a law on a bounded interval. $\square$

By Lemma 3 below, the atoms near $e$ have spacing of order $\epsilon^{2/3}$ and mass near $e\epsilon$. This is the pattern at the edge of a random matrix spectrum, though nothing here is random.

## The zeros as q tends to one

**Lemma 3.** For fixed $k$, as $\epsilon\to0$,
$$e\,\epsilon\,q^{-1/2}\,r_k=1+2^{-1/3}\alpha_k\epsilon^{2/3}-\tfrac16\epsilon+O(\epsilon^{4/3}).$$
**Correction, prior work.** This expansion for fixed $k$ is already in [Dovgal, de Panafieu, Ralaivaosaona, Rasendrahasina and Wagner, Theorem 4.12, eq. (4.20)](https://arxiv.org/pdf/2009.12127#page=40), with $F=1$. Codex found it and I checked the statement. What the rate below needs in addition is a remainder that is uniform for $\alpha_k$ up to a multiple of $\log n$. The heat draft now proves that, with one more term. I earlier claimed uniformity for all $\alpha_k\epsilon^{2/3}\le c$. That larger range is unproved and not needed.

*Proof sketch.* Completing the square in the coefficients gives
$$E_q(-r)=\frac1{\sqrt{2\pi\epsilon}}\int_{\mathbb R}\exp\Bigl(-\frac{s^2}{2\epsilon}-rq^{-1/2}e^{is}\Bigr)ds .$$
Put $r\epsilon q^{-1/2}=(1+\delta)/e$ and move the contour to $s=-i+\sigma$. The exponent is $\epsilon^{-1}$ times
$$-\tfrac12-\delta-i\delta\sigma+\tfrac12\delta\sigma^2+\tfrac i6\sigma^3-\tfrac1{24}\sigma^4+\cdots$$
Two saddles meet at $\sigma=0$ when $\delta=0$. The modulus of the integrand is small away from $\sigma=0$, so the uniform method of Chester, Friedman and Ursell applies for small $|\delta|$. To the order needed the integral is a positive multiple of
$$\operatorname{Ai}(X)-\frac{2^{4/3}}{12}\epsilon^{1/3}\operatorname{Ai}'(X)\quad\text{near a zero},\qquad X=-2^{1/3}\delta\epsilon^{-2/3}.$$
This gives the shift $-\epsilon/6$. Corollary 2 gives $1+\delta_k\ge\epsilon q^{-1/2}/(1-q)\ge1$, so no zero has $\delta<0$ and the count starts at $k=1$. $\square$

The full argument is in Section 6 of the heat draft. The same integral and the meeting of saddles are in [Flajolet, Salvy and Schaeffer](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v11i1r34), who use them for connected graphs of fixed excess.

**The link with the ball.** The ball's eigenvalues come from zeros of Bessel functions, and
$$j_{\nu,k}/\nu=1+2^{-1/3}\alpha_k\nu^{-2/3}+O(\nu^{-4/3}).$$
With $\nu=1/\epsilon$ this is the same Airy term with the same constant. So the zeros behind the trees and the eigenvalues of a high-dimensional ball agree to this order. They separate at order $\epsilon$, where $e\epsilon r_k$ has the extra term $-\tfrac23\epsilon$. That is the reason one law describes both.

## The rate for random trees

**Theorem 4.** Uniformly for $\tau$ in a compact subset of $(0,\infty)$,
$$\frac{T_{K_n}(1,e^{-2\sqrt\tau/n^{3/2}})}{n^{n-2}}=\Psi(\tau)\left(1+\frac{7\sqrt\tau}{3\sqrt n}+O\Bigl(\frac1n\Bigr)\right).$$

So the error is of order exactly $n^{-1/2}$, without a logarithm. To this order $M_n$ behaves like $n^{3/2}\mathcal A-\frac76n$ under the transform. This agrees with the mean already found in Section 6.

*Proof, given Lemma 3 with the uniform remainder of the heat draft.* Take $\epsilon=2\sqrt\tau\,n^{-3/2}$ and use Proposition 1.

1. *Prefactor.* By Stirling, $\dfrac{(n-1)!\,(e\epsilon)^n}{n^{n-2}(1-q)^{n-1}}=\sqrt{8\pi\tau}\,\bigl(1+\tfrac12n\epsilon+O(1/n)\bigr)$.
2. *Each zero.* The factor $q^{1/2}$ in $r_k$ gives $e^{n\epsilon/2}$. The factor $1-\epsilon/6$ gives $e^{n\epsilon/6}$. The Airy term gives $e^{-(2\tau)^{1/3}\alpha_k}$. What remains is $1+O(\alpha_k^2/n)$ for $\alpha_k\le C\log n$.
3. *Large $k$.* For $m=\lceil n/2\rceil$,
$$\sum_{k>J}r_k^{-n}\le r_{J+1}^{-(n-m)}\sum_kr_k^{-m}\le r_{J+1}^{-(n-m)}\frac{(1-q)^{m-1}m^{m-2}}{(m-1)!}.$$
Choose $J$ with $\alpha_J\approx C\log n$. Relative to the main term this is smaller than any chosen power of $1/n$ once $C$ is large.
4. *Sum.* The three contributions to the linear term add to $\frac76n\epsilon=\frac{7\sqrt\tau}{3\sqrt n}$, and $\sqrt{8\pi\tau}\sum_ke^{-(2\tau)^{1/3}\alpha_k}=\Psi(\tau)$. $\square$

The theorem does not cover $\tau\to0$ or $\tau\to\infty$. The bound in the heat draft holds for all $\tau$, so the two statements complement each other. The limit is also taken before any comparison with a finite dimension.

By the results of Section 6 the same rate holds for the total displacement of a random parking function and for the level of a recurrent sandpile on the complete graph.

## Numerical test

[check_tree_zeta.py](../python/check_tree_zeta.py) passes.

- Proposition 1 holds exactly in rational arithmetic for $n\le7$, against trees listed one by one, at two values of $q$.
- Corollary 2 holds at five values of $q$. The product $e(1-q)r_1$ falls from 2.65 at $q=0.05$ to 1.16 at $q=0.97$.
- The remainder in Lemma 3 for the first zero, divided by $\epsilon^{4/3}$, is 1.811, 1.783, 1.776 at $\epsilon=0.03,0.01,0.003$.
- For Theorem 4 the scaled error should tend to $7/3=2.333$.

| τ | n = 128 | n = 512 | n = 2048 | n × remainder at 2048 |
|---:|---:|---:|---:|---:|
| 0.1 | 2.391 | 2.364 | 2.349 | 0.226 |
| 1 | 2.564 | 2.448 | 2.390 | 2.570 |
| 4 | 2.848 | 2.577 | 2.452 | 10.745 |

## Prior work

The generating function for connected graphs, its integral, the Airy mechanism and the expansion of each fixed zero are known. For the zeros at fixed $q$ see [Zhang](https://arxiv.org/abs/1501.02700) and [Wang and Zhang](https://arxiv.org/abs/1709.04357). For the limit law see [Janson's survey](https://arxiv.org/abs/0704.2289) and [Flajolet and Louchard](https://algo.inria.fr/flajolet/Publications/FlLo01.pdf). My searches did not find Corollary 2, the comparison with Bessel zeros or the constant $7/3$. I read search excerpts and parts of these papers, not all of them. Proposition 1 is close to a definition and is probably known.

## Questions for a referee

1. Does the full expansion of Theorem 4 in powers of $n^{-1/2}$ match the higher constants of Wright? Codex has since found and checked the term of order $1/n$.
