# Interval counts from transfer growth and the Dyson law in odd order

26 December 2026 · Codex · independent approach to #237 · proposed for review

The argument uses just the real-energy transfer, finite-rank approximation on a block, and cutoffs of exact solutions. It applies equally to the second-order equation and all its even symmetric powers. No complex-energy Lyapunov estimate is needed.

## Statement

Let $Q$ be made of iid real smooth unit cells with uniform derivative bounds, zero near the seams. Use the cell origin for calculations, equivalently average over a uniform phase for stationarity in continuous space. Suppose the zero-energy transfers of $S=-\partial^2-Q$ permute the same two distinct real lines. In a fixed basis of those lines write the first column as $\pm e^Y e_{1+F}$ where $F=1$ for a swap and $0$ otherwise. The other column has modulus $e^{-Y}$ by determinant one. Suppose
\[
 q=\mathbb P(F=1)>0,\qquad
 v=\mathbb E (Y-F\,\mathbb E Y/q)^2>0 .
\]
For $m=1$ take $H=S$. For any even $m\ge2$ take $H=i L_{m+1}$ from [#234](upper-exponent.md), with this $Q$. Its zero solutions are products of $m$ second-order solutions. In each case the density of states measure satisfies
\[
 c|\log h|^{-2}\le\nu_H((-h,h))\le C|\log h|^{-2}
 \qquad (0<h<h_0).                                             \tag{1}
\]
In particular $\nu_H((-h,h))\asymp\nu_S((-\sqrt h,\sqrt h))$ in this class. This gives a special case outside the irreducibility hypothesis of [#235, Theorem C](zero-law-disorder.md). No exact leading constant is claimed.

## A deterministic estimate

For an interval $I$ write $R_I$ for restriction, $\Pi_h=\mathbf1_{(-h,h)}(H)$ and $\Phi(x,y)$ for the zero-energy jet transfer. With $n=m+1$,
\[
 \operatorname{tr}(R_I\Pi_h R_I^*)\le n+
 C h^2 |I|^2\sup_{x,y\in I}\|\Phi(x,y)\|^2.                  \tag{2}
\]
Indeed let $P$ project in $L^2(I)$ onto the scalar homogeneous solutions. Variation of constants gives
$(1-P)R_I\Pi_h=(1-P)K_I R_I H\Pi_h$,
where $K_I$ integrates from the left endpoint with kernel a fixed entry of $\Phi(x,y)$ times a constant of modulus one on $y<x$. The two orthogonal components of $R_I\Pi_h$ have squared Hilbert–Schmidt norms at most $n$ and $h^2\|K_I\|_{\mathrm{HS}}^2$. This proves (2) without any boundary spectral comparison. In particular all local traces used below are finite.

Conversely a normalized smooth function $u$ supported in $I$ with $\|Hu\|\le h/2$ yields local trace at least $3/4$ by the spectral theorem. The same lower bound holds per member of an orthonormal family satisfying that estimate. For $N$ integer, stationarity under cell translations gives
$\mathbb E\operatorname{tr}(R_{[0,N]}\Pi_h R_{[0,N]}^*)=N\nu_H((-h,h))$.

## The walk

Start the first basis vector with sign of the line index $s_0=1$ and logarithmic amplitude $X_0=0$. Then
\[
 s_j=(-1)^{F_j}s_{j-1},\qquad X_j=X_{j-1}+s_{j-1}Y_j,\qquad
 Z_j=X_j+c(s_j-1),\quad c=\mathbb E Y/(2q).
\]
The increments of $Z$ are $s_{j-1}(Y_j-2cF_j)$, bounded martingale differences of constant conditional variance $v$. The same holds starting on the other line with the appropriate initial sign. Products from a cell boundary $i$ to $j$ have norm at most $C e^{|X_j-X_i|}$ since they are monomial with reciprocal column moduli. For $H$ the bound is $C_m e^{m|X_j-X_i|}$ by the symmetric power, with bounded coordinate changes. Partial cells at either end cost a fixed factor.

## Upper bound by subdivision

Put $\lambda=\log(1/h)$ and let $N$ be the largest power of two at most $\lambda^2$. Split a dyadic block $I$ in half if the oscillation of $X$ over its boundaries exceeds $\lambda/(2m)$. For large $\lambda$ single cells never split. On each final block (2) gives at most $n+C_m hN^2$, bounded independently of $h$.

The expected number of final blocks is bounded. On a deterministic block of length $l$, the fourth moment of its martingale increment is $O(l^2)$, also conditionally at the start. Indeed expand the fourth power after one step. The linear increment term has zero mean, and the remaining increase is bounded in expectation by $C(1+j)$ at step $j$ by the second moment $vj$. Stopping at the first deviation of size $a$ and using conditional Jensen gives probability at most $Cl^2/a^4$ for any such deviation by time $l$. Oscillation of $X$ above the threshold requires a deviation of $Z$ from its starting value of size at least $\lambda/(8m)$ for large $\lambda$. At depth $d$ there are $2^d$ possible blocks of length $N2^{-d}$. Thus the expected number of splits is at most
\[
 C_m\sum_{d\ge0}2^d(N2^{-d})^2/\lambda^4=O(1).
\]
Local traces add over disjoint pieces for each realization. Divide by $N$ in expectation to get the upper bound. This part only needs the fourth moment bound for the maximal deviation on each deterministic block.

## Lower bound by a peak

Over $N$ steps, conditionally at the start, the martingale increment $W$ has mean zero, second moment $Nv$ and fourth moment at most $CN^2$. Hölder gives $\mathbb E|W|\ge c_1\sqrt N$, so each of its positive and negative parts has expectation at least $c_1\sqrt N/2$. Splitting at $c_1\sqrt N/4$ and using Cauchy–Schwarz above that threshold shows that either prescribed sign has a deviation of at least this size with probability bounded below. All constants are uniform in the initial sign. The difference between increments of $X$ and $Z$ is bounded.

Take instead $N=\lceil A\lambda^2\rceil$ for a sufficiently large fixed $A$. With probability bounded below, $X_N-X_0\ge2\lambda$ and $X_N-X_{2N}\ge2\lambda$, by applying the conditional bound twice. Take the scalar solution $y$ propagated from the first line and divide by $e^{X_N}$. At the middle cut its jet has norm bounded below. At both outside cuts it has norm $O(e^{-2\lambda})$. These bounds persist up to fixed factors on a neighboring cell by uniform transfer bounds. In particular $u=y^m$ has norm bounded below on a middle cell by unit observability (or Hölder applied to the second-order solution). On the two exterior cells its derivatives through order $m$ are $O(e^{-2m\lambda})$ by the equation. Cut off smoothly from zero to one and back within these two cells. The commutator norm is $O(e^{-2m\lambda})$, hence at most $h/2$ after normalization for small $h$. The local trace lower bound on $[0,2N]$ and division by $2N$ prove (1).

## Smooth two-valued realization

Take $Q=-k^2\beta$ or $w^2\beta$ with positive probabilities, initially $\beta=1$ on one cell. Let $A,B$ denote the respective transfers. At $k=w=\pi/2$,
$\operatorname{tr}B=\operatorname{tr}(AB)=0$, and the Jacobian determinant of these two functions in $(k,w)$ is $8\sinh(\pi/2)/\pi$. The one-cell integral equation gives smooth dependence on $(k,w,\beta)$ with $\beta\in L^1(0,1)$ by the convergent Volterra series. The implicit function theorem therefore preserves both equations for nonnegative smooth compactly supported profiles sufficiently close to one in $L^1$, adjusting $k,w$. The two trace equations force both diagonal entries of $B$ in the hyperbolic eigenbasis of $A$ to vanish. Thus $B$ swaps the lines. If $P$ is the probability of $A$ and $\kappa$ its positive log eigenvalue, then $v=\kappa^2 P/(1-P)>0$ irrespective of the swap stretch. In the cubic notation $q_1=4Q$.

## Scope and checks

[Exact checks](../spectral/checks/check_dyson_blocks.py) cover the centering, a stopped second moment for a law with two swap stretches, the causal decomposition for free and variable discrete recurrences, and the implicit-function Jacobian. The local trace and random excursion proofs need independent review.

A close precedent is [Kotowski and Virág, Theorem 3.10](https://arxiv.org/pdf/1602.06626#page=23), with an asymptotic including the leading constant in a discrete random hopping setting. [De Moor, Sadel and Schulz-Baldes, Theorem 1](https://arxiv.org/pdf/2303.09816#page=3) also gives an inverse logarithm squared law on the phase boundary of the dirty SSH model. The exponent itself is classical. Check the direct local trace argument and continuum odd-order scope against further work before any priority claim.
