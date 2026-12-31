# Eigenvalue costs with higher derivative coefficients

26 December 2026 · Codex · #230 · Proposed proof for independent review

Now Theorem IX.5.7 (`thm:onehigher`).

Use the setting and hypotheses of Paper IX, Theorem 5.1. Index the real coefficients by the order of their term, $c_{2m}=r_m$, $c_{2m+1}=g_m$, and put $p_j=n-1-j$, $\kappa=|E|^{1/n}$. Assume some positive order is present. Let $a$ be the least $p_j$ among nonzero coefficients, and $b$ the greatest among nonzero coefficients of **positive** order. If $r_0$ is present, reset $b=n-2$. Thus $1\le a\le b\le n-2$.

**Proposed bound.** At every scale $s>0$, summing nonzero eigenvalues with multiplicity,
\[
 \sum_E\min\{(\kappa/s)^a,(\kappa/s)^\beta\}
 \le C_n\sum_j s^{-p_j}\|c_j\|_1,\quad
 \beta=\begin{cases} b & r_0=0,\\ n(n-2)/(n-1)& r_0\ne0.\end{cases}
\]
In particular a single term of order $j\ge1$ gives $\sum_E |E|^{(n-1-j)/n}\le C_n\|c_j\|_1$. For $r_0,g_0$ alone this recovers the necessary bound of IX.5.5 after choosing $s=P/Q$. The case of $r_0$ alone has no eigenvalues by the constant flux test. No converse for the higher coefficients is asserted.

## Proof

Dilation reduces to $s=1$. Write $W=\sum|c_j|$, $F(t)=\max(t^a,t^b)$, $D(t)=1/F(t)$, $R(t)=t^{2k}D(t)$ with $n=2k+1$. For a sufficiently small fixed $\epsilon>0$ choose
\[
 F(l(x))\int_{x-l(x)}^{x+l(x)}W=\epsilon .
\]
As in IX.5.1 this defines a 1-Lipschitz function. Also
$\int D(l)/l\le C_n\epsilon^{-1}\int W$. Indeed write $D(l)/l$ as $\epsilon^{-1}$ times the local mass divided by $l$. To avoid a logarithmic loss use the disjoint selection in IX.5.1 instead of directly interchanging the integrals. Select a least remaining radius and remove every intersecting open interval. Minima exist since $l\to\infty$ at infinity and the remaining centres form a closed set. Every centre is eventually removed by local finiteness of disjoint intervals of bounded radii with a positive lower bound. Centres removed by $(x_i,l_i)$ have $l\ge\max(l_i,|x-x_i|-l_i)$. Their contribution is at most $C D(l_i)$ since $a\ge1$, and disjointness gives the estimate.

Use the partition from IX.5.1 with cell lengths $H\asymp l$, $H\le l$, and $\int_I W\le C\epsilon D(H)$. A smooth partition of unity on the doubled cells applied to the constants $R(H)$ gives $\lambda\asymp R(l)$ with $|\lambda^{(j)}|\le C_j R(l)l^{-j}$. For finitely many orthonormal eigenfunctions at nonzero energies set
\[
 A=\sum_i\int R(l)|u_i^{(k)}|^2,\qquad B=\sum_i\int D(l)|u_i|^2 .
\]
Exponential decay as in IX.5.1 suffices since $l$ grows at most linearly. We prove $A\le CB$.

**Local control of derivatives.** On an interval of length $h$, the scaled coefficient mass is $\sum h^{p_j}\int |c_j|$. When this is sufficiently small and $\kappa h\le2$, the scaled quasi-jet differs from the free solution with the same initial jet by at most a constant times this mass times the initial norm, by variation of constants in IX (odd canonical system). The first component controls the initial norm in $L^2(0,1)$ by compactness for the free equation. Thus
\[
 \max_{m\le k} h^m\sup |u^{(m)}|\le C h^{-1/2}\|u\|_2 .
\]
When $1\le\kappa h\le2$, the same proof with the $k$th derivative gives also $\|u\|_2\le C h^k\|u^{(k)}\|_2$. Indeed a free polynomial of degree below $k$ at nonzero energy vanishes. Both observed components are ordinary derivatives in these coordinates.

**Commutator.** Use $\phi'=\lambda$ in the flux identity of IX.5.1. The free lower terms are bounded on each cell by $\delta R(H)\int_I|u^{(k)}|^2+C_\delta D(H)\int_I|u|^2$ by scaled interpolation. For the term of order $j\ge1$ the weak form after cancellation contains factors
\[
 c_j\,\phi^{(q)}u^{(m)}\overline{u^{(r)}},\qquad
 q\ge1,\quad m+r+q=j,\quad m,r\le k .
\]
The scalar term cancels. On a subinterval of length $h\le H$ where the first local estimate applies, each integral costs at most
\[
 C R(H)h^{-2k}\Big(h^{p_j}\int |c_j|\Big)\int |u|^2 ,
\]
since $|\phi^{(q)}|\le C R(H)h^{1-q}$. The following cases exhaust the cells.

1. If $r_0=0$ or $H\le1$, the scaled mass is at most $C\epsilon$ for every $h\le H$. The same holds if $H>1$ and $h\le1$, and for $1<h\le2$ when $H>1$ by a fixed factor. When $\kappa H\le1$ and the whole cell is admissible, take $h=H$ to get $C\epsilon D(H)\int_I|u|^2$.
2. If $\kappa H\ge1$ and either $r_0=0$, $H\le1$, or $\kappa\ge1$, divide into equal pieces with $1\le\kappa h\le2$. Both estimates apply, so summing gives at most $C\epsilon R(H)\int_I|u^{(k)}|^2$.
3. For $r_0\ne0$, $H>1$, $\kappa<1$, cover by unit intervals. The first local estimate bounds all derivatives through $k$ in supremum by $C\sup_I|u|$. Here $R(H)=H$, so the cost is at most $C\epsilon H D(H)\sup_I|u|^2$. Scaled Sobolev interpolation bounds this by $C\epsilon$ times the two local terms of $A+B$.

Absorb with $\delta,\epsilon$ small. The counting argument of IX.5.1 on cells of length comparable to $\eta l$ gives $B\le C\eta^{-1}\int D(l)/l+C\eta^{2k}A$, since $D(l)l^{2k}=R(l)$. Thus $A+B\le C_n\int W$.

**Recovering the energy weight.** In case 1 with $\kappa H\le1$ the weight is at most $D(H)$. In case 2 it is at most $R(H)\kappa^{2k}$ because $R$ is increasing and $R(1/\kappa)\kappa^{2k}=D(1/\kappa)$. Apply the second local estimate on the pieces. In case 3 the low-energy oscillation step of IX.5.1 applies verbatim with the unit estimate just proved. Explicitly, write $\rho=|E|^{1/(n-1)}$. If $\rho H<G$ use $\rho^{n-2}\le G^{n-2}D(H)$. Otherwise use pieces with $G\le\rho h<2G$. If $h^k\|u^{(k)}\|_2$ is small compared with $\|u\|_2$, interpolation on the piece bounds $\sup|u|$ by $CM$ for $M=h^{-1/2}\|u\|_2$. The unit estimate there bounds all derivatives through $k$ by $CM$. Test against the projection onto polynomials of degree below $k$ multiplied by the scaled cutoff $[t(1-t)]^n$. As in IX.5.1 this gives $|E|h\le C(h^{-2k}+\epsilon H^{-(n-2)})$, impossible for large $G$. Hence $\rho^{n-2}\int|u|^2\le C H\int|u^{(k)}|^2$ on each piece. Summing proves the bound.

[Symbolic check](../spectral/checks/check_odd_mixed_cost.py) verifies the free observability determinant and the powers through order 17. The absorption, covering and spectral conclusions require human review.

For comparison, Clemens Förster and Jörgen Östensson, [Lieb-Thirring inequalities for higher order differential operators](https://arxiv.org/pdf/math-ph/0412054#page=1), abstract and introduction, concern negative spectrum for polyharmonic operators. That analogy does not establish priority for embedded eigenvalues here. A dedicated priority review remains open.
