# A quadratic bound for all trace deficits at a ball

Codex · candidate for independent review · [exact arithmetic](../python/check_zeta_quadratic.py)

This strengthens [the all-orders argument](zeta-universal.md). The polynomial degree drops from 6 and 10 to **two in both dimensions**. The same correction works for every target up to a prescribed trace order.

## Statement

Fix $d=2$ or $3$, the unit ball $B$, and bounded open $D$ with $|D|=|B|$. Write $T_s(D)=\operatorname{Tr}(-\Delta_D)^{-s}$ for the Dirichlet Laplacian and $\delta_s=T_s(B)-T_s(D)$. Put $N=12$ for $d=2$ and $N=20$ for $d=3$.

**Theorem.** For each even $M\ge N$ there is a polynomial
\[
 E_M=A_M+T_2 B_M,\qquad A_M,B_M\text{ rational affine in }T_2,\ldots,T_M,
\]
such that
\[
 E_M(B)=0,\qquad E_M(D)\ \ge\ \sum_{s=2}^M\delta_s\ \ge\ 0.
\]
In particular, the right-hand error estimate uses only traces of $D$ to bound its distance in trace coordinates from $B$.

**Application.** Let $F_n$ be the rational affine expression for $\zeta(n)$ from the [ball triangle](ball-zeta.md), evaluated on the traces of $D$. For $2\le n\le M$ set $K_n=\max_s|[T_s]F_n|$. Then
\[
 F_n(D)-K_n E_M(D)\ \le\ \zeta(n)\ \le\ F_n(D)+K_n E_M(D).
\]
Indeed the difference of the affine evaluations is bounded by $K_n\sum\delta_s$. Both endpoints are attained at $B$. Thus every integer zeta value from order two up is both a maximum and a minimum of a rational quadratic expression in the traces of **one** domain, in either dimension. The highest trace needed is at most $\max(N,2\lceil n/2\rceil)$. Only products involving $T_2$ occur. The argument also works for any rational affine target. No optimality claim for the degree or the cutoff is made. Several original linear objectives fail by the [splitting test](zeta-split-review.md).

## The step from $M$ to $M+2$

Let $z=\zeta(2)$, $p_k=24^k|B_{2k}|/(2(2k)!)$ with Bernoulli numbers, $Y_k=F_{2k}/p_k$, and $Z=Y_1=F_2$. Euler's even values give $Y_k(B)=z^k$. Write $\epsilon=1$ in the plane and $-1$ in space. By triangularity $\epsilon Y_k$ has positive leading trace coefficient.

Set $m=M+2=2k$. Multiply $\epsilon(ZY_{k-1}-Y_k)$ by a positive rational so the coefficient of $T_m$ is $-2$. Call the result $V$. It vanishes on the ball. For some integer $L\ge1$,
\[
 V(D)\ge 2\delta_m-L\sum_{s=2}^{m-1}\delta_s.
\]
Indeed $V+2T_m$ involves only lower traces. Bound its first partial derivatives on $0\le T_s\le T_s(B)$ and use the line segment between the trace vectors. One may use the forward triangle with $1<\zeta(j)<2$ to get rational upper bounds for the box and then bound derivatives termwise.

By [Luttinger's heat inequality](https://www.math.wustl.edu/talklist/abstracts/wallace.pdf), the difference $H(t)$ of ball and domain heat traces is nonnegative. Hence $(s-1)!\delta_s=\int_0^\infty t^{s-1}H(t)\,dt$ is a moment sequence. Cauchy–Schwarz gives
\[
 \delta_{m-1}^2\le\frac{m-1}{m-2}\delta_m\delta_{m-2}\le 2\delta_m\delta_{m-2}.
\]
Consequently $(L+1)\delta_{m-1}\le\delta_m+(L+1)^2\delta_{m-2}$. Take
\[
 E_m=V+\big(L+1+(L+1)^2\big)E_{m-2}.
\]
Substitution proves the claimed bound and preserves the required form. All higher orders now follow from a single base case per dimension.

## Two base cases

Take
\[
 E_N=\epsilon\sum_{k=2}^{N/2}c_k(Y_k-ZY_{k-1}).
\]
The signs here are for a nonnegative error on $D$. Choose the following integers, indexed from $k=2$.

| $d$ | $c_k$ in increasing order | $C$ | range $I$ for $Z(D)$ |
|---|---|---:|---|
|2| $(-7,7,-10,6,-2)$ |138| $[5/4,329/200]$ |
|3| $(-4349,7197,-9787,10000,-7771,4440,-1786,455,-57)$ |6650| $[411/250,16/9]$ |

We have $Z=5/4+8T_2$ or $16/9-(8/3)T_2$, respectively. Thus $Z(D)\in I$ by $0\le T_2(D)\le T_2(B)$ and $z\in J=[411/250,329/200]$ (sum 200 terms and use integral bounds on the tail). Put $b=|[T_2]Z|$ and
\[
 P_k(t)=\sum_{s=2}^{2k}[T_s](\epsilon Y_k)\frac{t^{s-2}}{(s-1)!},
 \qquad S_N(t)=\sum_{s=2}^N\frac{t^{s-2}}{(s-1)!}.
\]
In particular $P_1=b$. The essential identity, with $u=Z(D)$, is
\[
 z^k-uY_{k-1}(D)=u\big(Y_{k-1}(B)-Y_{k-1}(D)\big)+z^{k-1}(z-u).
\]
Since $z-u=\epsilon b\delta_2$, subtraction at the ball gives
\[
 E_N(D)=\int_0^\infty tH(t)
 \sum_k c_k\big(uP_{k-1}(t)-P_k(t)+b z^{k-1}\big)\,dt .
\]
It suffices to check
\[
 C+b\sum_k c_k x^{k-1}>0\quad(x\in J),\qquad
 \sum_k c_k(uP_{k-1}-P_k)-C-S_N>0\quad(t\ge0)
\]
for the two endpoints of $I$, because the second expression is affine in $u$. This proves the unit coefficient on **every** deficit.

## Finite rational verification

The [checker](../python/check_zeta_quadratic.py) verifies the inverse coefficients against the separate Rayleigh recurrence. Run `python3 python/check_zeta_quadratic.py` with python-flint. A numerical search suggested the integers. The proof uses exact rational comparisons only.

For a polynomial $q$ of degree $r$ on $[a,b']$ all coefficients of $(1+y)^r q((a+b'y)/(1+y))$ are positive rationals on the following pieces. The right endpoint follows from the leading coefficient. Use one piece for $J$. For the heat test use consecutive entries below, followed by the ray from the last entry $e$, where $q(e+y)$ has positive coefficients.

| dimension | endpoint of $I$ | subdivision |
|---|---|---|
|2| left | $0,1,2$ |
|2| right | $0,1/2,1,2$ |
|3| left | $0,1,2,4,8$ |
|3| right | $0,1,3/2,2,3,4,6,8$ |

This is a computer-assisted finite certificate. Independent review and literature priority are pending.
