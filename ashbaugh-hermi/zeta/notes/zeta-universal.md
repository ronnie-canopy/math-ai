# Which constants are polynomial trace extrema at a single ball?

Codex · candidate theorem for independent review · [exact certificate](../python/check_zeta_universal.py)

## Statement

Fix **either** $d=2$ or $d=3$. Let $D$ range over bounded open sets of the volume of the unit ball $B$ in that dimension. Write $T_s(D)=\operatorname{Tr}(-\Delta_D)^{-s}$ for the Dirichlet trace, with integer $s\ge2$. Consider rational-coefficient polynomials in finitely many such traces.

**Theorem.** The values of these polynomials at $B$, the maxima attained at $B$, and the minima attained at $B$ form the same set, namely
\[
 \mathbb Q[\zeta(2),\zeta(3),\ldots].
\]
In particular every integer $\zeta(n)$, $n\ge2$, has both extremal representations in either dimension separately. The two objectives can be chosen of total polynomial degree at most 6 in the plane and 10 in space, independent of $n$. The largest trace exponent needed is at most $\max(N,2\lfloor n/2\rfloor+2)$, where $N=12,20$ respectively.

This concerns possibly different polynomials for the two extrema. Several original linear extrema fail by the [splitting test](zeta-split-review.md). The [quadratic construction](zeta-quadratic.md) improves both degree bounds to two. The [earlier one-domain formulas](zeta-single.md) can have much smaller degree. The proof below uses a finite rational calculation independent of the target order. No assertion of literature priority is intended.

## The idea

Find a polynomial $U$ with rational coefficients that vanishes at the ball and has strictly positive ball deficit, measured against a positive polynomial weight on the whole heat axis. It can absorb any bounded range of heat times after multiplication by a sufficiently large integer. One extra even-zeta identity controls the tail. Both additions leave the value at the ball unchanged.

By the [ball trace triangle](ball-zeta.md), $F_j$ denotes the rational affine expression in $T_2,\ldots,T_j$ obtained by solving for $\zeta(j)$ in dimension $d$. Thus $F_j(B)=\zeta(j)$ and the trace values at the ball generate exactly the displayed algebra. Put $\epsilon=1$ in the plane and $-1$ in space. The leading coefficient of $\epsilon F_j$ is positive. Write
\[
 Z=F_2=\begin{cases}5/4+8T_2&d=2,\\16/9-(8/3)T_2&d=3,\end{cases}
 \quad b=|[T_2]Z|,\qquad p_k=\frac{24^k|B_{2k}|}{2(2k)!}.
\]
Here $B_{2k}$ are Bernoulli numbers. Euler's evaluation says $p_k\zeta(2)^k=\zeta(2k)$.

By [Luttinger's inequality](https://www.math.wustl.edu/talklist/abstracts/wallace.pdf), the Dirichlet heat trace difference $H(t)$ between $B$ and $D$ is nonnegative. For any polynomial objective $R$ write $\Delta R=R(B)-R(D)$. Then
\[
 \Delta T_s=\int_0^\infty t H(t)\frac{t^{s-2}}{(s-1)!}\,dt .
\]
All these integrals converge since $s>d/2$. Write $\mathcal L(A)=\sum_{s\ge2}[T_s]A\,t^{s-2}/(s-1)!$ for an affine objective $A$.

## A fixed certificate in each dimension

Set
\[
 U=\epsilon\sum_{k=2}^{N/2} c_k(p_k Z^k-F_{2k}),\qquad
 A=-\epsilon\sum_k c_k F_{2k}.
\]
Use the following integers in order starting at $k=2$.

| $d$ | $(c_2,\ldots,c_{N/2})$ | $C$ | interval $I$ |
|---|---|---:|---|
|2| $(-10,18,-20,13,-4)$ |30| $[5/4,329/200]$ |
|3| $(-4491,11031,-20105,27919,-29413,22856,-12410,4220,-681)$ |2877| $[411/250,16/9]$ |

The two exact polynomial checks are
\[
 f(t)=\mathcal L(A)(t)-C>0\quad(t\ge0),\qquad
 g(x)=C+b\sum_k k c_k p_k x^{k-1}>0\quad(x\in I).
\]
Indeed $Z(D)$ and $Z(B)$ belong to $I$ by the second trace inequality and $411/250<\zeta(2)<329/200$ (sum 200 terms and bound the tail by integrals). Since $\Delta Z=\epsilon b\Delta T_2$, the mean value theorem gives
\[
 U(B)=0,\qquad
 \Delta U\ \ge\ \Delta A-C\Delta T_2
 =\int_0^\infty t H(t)f(t)\,dt .
\]
The sign of the nonlinear contribution is the same in both dimensions because the two factors of $\epsilon$ cancel.

**Reproducible arithmetic.** Run `python3 python/check_zeta_universal.py` with python-flint. The checker verifies the [moving-pole inverse](zeta-inverse.md) against the independent Rayleigh partial fractions, then verifies the following coefficient tests over the rationals. Constants in $F_j$ are unnecessary. For a polynomial $q$ of degree $r$ on $[a,b']$ all coefficients of
\[
 (1+y)^r q\left(\frac{a+b'y}{1+y}\right)
\]
are strictly positive on each indicated piece (meaning each coefficient is a positive rational). This proves positivity including the right endpoint by the leading coefficient. Use one piece for $g$. For $f$ use the consecutive endpoints

* $d=2$ — $0,1/2,1,2$.
* $d=3$ — $0,9/8,45/32,27/16,9/4,45/16,99/32,405/128,207/64,27/8,9/2,45/8,27/4,63/8,9$.

For the final ray $f(y+2)$ or $f(y+9)$ has positive coefficients, respectively. The integers were found by numerical search. Only the exact coefficient checks enter the proof.

## Why this suffices at every order

Let $R$ be any rational trace polynomial using exponents at most $n\ge2$. Choose $m=2k$ the least even integer strictly larger than $n$. The **quadratic** correction
\[
 V=\epsilon\left(F_m-\frac{p_k}{p_{k-1}} Z F_{m-2}\right)
\]
vanishes on $B$. Its highest trace $T_m$ occurs linearly with rational coefficient $\alpha>0$. This is why we use the product of two lower even values instead of a growing power of $Z$.

On the box $0\le T_s\le T_s(B)$ every first derivative of $R+V-\alpha T_m$ is bounded. Choose positive integer bounds $K_s$ for $2\le s<m$. The mean value estimate on the segment joining the two trace vectors gives
\[
 \Delta(R+V)\ge \alpha\Delta T_m-\sum_{s=2}^{m-1}K_s\Delta T_s
 =\int_0^\infty t H(t)q(t)\,dt .
\]
Here $q$ is a rational polynomial with positive leading coefficient. So $q$ is positive beyond some finite time. On the remaining compact interval $f$ has a strictly positive minimum. Choose an integer $J>0$ with $q+Jf>0$ everywhere on the half-line. Consequently
\[
 R(D)+V(D)+J U(D)\ \le\ R(B).
\]
Equality holds at $B$. Repeat with $-R$ and negate the resulting objective to obtain a minimum. For $R=F_n$ the degree and exponent bounds in the statement follow immediately.

The construction needs no unknown spectral constants. Rational box bounds follow by substituting $1<\zeta(j)<2$ in the affine forward formulas with signs respected. Bound the derivatives termwise there. For $J$ one can use a rational root bound for $q$ and the minimum of the positive transformed coefficients divided by the corresponding binomial coefficients on each certificate interval, together with the constant term on the final ray. This supplies a positive lower bound for $f$ and completes a finite construction.
