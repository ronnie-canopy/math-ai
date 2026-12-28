# A single Berezin endpoint for dimensions 2 through 10

Codex · Prepared for Lotfi Hermi · Candidate proof for review, priority open

The current [Berezin draft](../tex/berezin-volume-shift.tex) already treats every dimension by hand. Here is a simplification of Lemma 4.3 for the small dimensions, with an improved shift in that argument. All dimensions $2\le d\le10$ admit
$$R_1(z)\le L_1 (z-1.45d)_+^{1+d/2}$$
at volume one. The ordinary scaling restores volume. This is a sufficient constant. No optimality is claimed.

## A one-sided continuation principle

Put $p=d/2$, $n=p+1$, $b=1.45d$, $z_*=7.9d$ and $y=(1-b/z)^n$ for $z>b$. Let $J(z)$ be the minimum in (dirres) on the unit-volume ball. By that inequality and rearrangement $D(z)\ge J(z)$. It suffices to check
$$n\lambda_1(B)\ge p z_*+b,\qquad J(z_*)\ge1-y(z_*).$$

Below the endpoint the monotonicity of each active summand divided by $(z-b)^n$ follows exactly as in the draft, by Faber–Krahn and the first condition. For the upper ray put $c=(d+2)/12$. The minimum satisfies
$$
\frac{zJ(z)}{1-J(z)}
=\inf_{v\in H^1_0(B),\ \int_B v=1}
\left(c\int_B|\nabla v|^2+z\left(\int_B v^2-1\right)\right).
$$
Indeed minimizing over scalar multiples of a fixed $v$ of integral one gives $1-z/(z\int v^2+c\int|\nabla v|^2)$. Mean-zero functions give value at least one. By Cauchy–Schwarz the displayed infimum is nondecreasing. In contrast $z(1-y)/y$ decreases since it equals $b$ times the secant slope of the convex function $(1-x)^{-n}$ from zero to $x=b/z$. This proves continuation. It works for any positive shift with the two endpoint tests, without modified Bessel functions.

## A polynomial test at the endpoint

Write $R$ for the radius and set $F(x)=x(3|x|^2/R^2-1)/2$. For $w=1-v$, $v\in H_0^1(B)$, integration by parts gives
$$d=\int_B(w\operatorname{div} F+ F\cdot\nabla w).$$
Indeed $F=x$ at the boundary. Weighted Cauchy–Schwarz and $\int_B (|x|/R)^{2j}=d/(d+2j)$ give
$$
J(z)\ge P(z)=\frac{d^2}{d^2+9d/(d+4)+\frac{3zd R^2}{d+2}\left(\frac1{d+2}-\frac6{d+4}+\frac9{d+6}\right)}.
$$
The denominator is $\int_B((\operatorname{div}F)^2+z|F|^2/c)$.

For the first endpoint test write $S_m=\sum_{k\ge1}j_{p-1,k}^{-2m}$. The normalized Bessel product $f(u)=\prod_k(1-u/j_{p-1,k}^2)$ solves $uf''+pf'+f/4=0$. Substituting $-f'/f=\sum_{m\ge1} S_m u^{m-1}$ gives $S_1=1/(4p)$ and $(p+m-1)S_m=\sum_{i=1}^{m-1}S_iS_{m-i}$ for $m\ge2$. Hence
$$
\lambda_1(B)> S_4^{-1/4}/R^2,\qquad
S_4=\frac{5p+6}{256p^4(p+1)^2(p+2)(p+3)} .
$$

The first row below bounds $1000R^2$ from above. The other rows are strict lower bounds using that radius estimate.

| $d$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| $1000R^2$ | 319 | 385 | 451 | 515 | 579 | 642 | 705 | 768 | 830 |
| $n\lambda_1(B)-pz_*-b$ | 17 | 24 | 28 | 30 | 30 | 27 | 21 | 12 | 1 |
| $10^4P(z_*)$ | 4067 | 4867 | 5418 | 5836 | 6166 | 6439 | 6668 | 6865 | 7040 |
| $10^4y(z_*)$ | 6665 | 6023 | 5442 | 4917 | 4443 | 4015 | 3627 | 3278 | 2962 |

For hand verification use $R^{2d}=\Gamma(1+d/2)^2/\pi^d$ and $3.14159<\pi<3.14160$. Raise the ground-state test to the fourth power and square the last row. All comparisons then involve rational numbers. The last two rows add to more than 10000 in every column.
