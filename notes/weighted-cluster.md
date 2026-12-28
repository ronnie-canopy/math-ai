# A sharp Fourier test for the weighted commutator

Research note for Lotfi Hermi. Proposed extension of [the curved cutoff](cluster-optimization.md), pending independent review.

**Claim.** In sufficiently large dimension, Pólya's Dirichlet eigenvalue inequality holds on every open set of positive finite volume for
$$1\le k\le (2.23d)^{d/2}.$$
The new ingredient is an exact minimization. It identifies the best Fourier test for a prescribed affine lower bound. The choice of the spectral cutoff and of the affine bound remains open to improvement.

## The Fourier minimization

Fix $B>1$, $s>0$, and put $q=B-1$, $T=1/s+1/B$. Among real locally absolutely continuous functions of at most polynomial growth with
$$D\psi=\psi'-q\psi\ge 1-sy\quad\text{a.e.},$$
the least value of $\int e^y\psi^2\,dy$ is $2s^2 e^T/B^2$. The unique minimizer, written with $u=(T-y)_+$, is
$$\varphi=\frac{s}{q}\left[\left(\frac1B+\frac1q\right)(1-e^{-qu})-u\right].$$

Here is a short certificate. The adjoint in this weight is $D^*=-\partial_y-B$. Put
$$m=\frac{s}{Bq}\left(u-\frac{1-e^{-qu}}q\right)\ge0.$$
Then $D^*m=\varphi$, and $D\varphi=1-sy$ wherever $m>0$. Above $T$ the required inequality holds since $1-sT<0$. Integration by parts gives
$$\langle\varphi,\psi-\varphi\rangle=\langle m,D\psi-D\varphi\rangle\ge0.$$
The boundary terms vanish since $m(T)=0$ and the exponential weight dominates polynomial growth at the other end. Expanding the square proves uniqueness. For the value, integrate $m(1-sy)e^y$ using $1-sy=s(u-1/B)$ below $T$ and the elementary exponential moments of orders zero through two. As $B\downarrow1$ and $s=1/2$ this recovers the previous quadratic test.

## Using the extra parameter

Use the [original normalization and form identities](cluster-gap.md) and the functions $A,G$ of [the curved cutoff proof](cluster-optimization.md). For bounded open sets let
$$E_B=[X,F]+B(\nabla F+F\nabla),\qquad
\mathcal E_B=\|E_B\|_{\rm HS}^2/(pM),\qquad Z=M^{-1}\sum_i (1-sx_i)F_i.$$
The Fourier diagonal now contains $2B\xi f$ in place of $2\xi f$, where $f$ is the plane-wave diagonal of $F$. After integration by parts the expression inside the integral on the left of the original Fourier estimate becomes
$$p D\varphi+y(\varphi'-B\varphi).$$
The second term integrates against $f\,d\sigma$ to $O(M)$ by exponential domination below zero and the fixed upper cutoff. The first contributes at least $pMZ$ by Plancherel. Cauchy–Schwarz therefore gives
$$\mathcal E_B\ge 2B^2e^{-T}s^{-2}(Z_+)^2-o(1)\ge c(2Z-1)-o(1)$$
whenever $0<c\le 2B^2e^{-T}s^{-2}$. The error is uniform since $Z$ is bounded by the count below $p+w$ and the first Riesz mean at $p$, both in units of $M$.

For the upper bound the cross term acquires a factor $B$ and the entire derivative square, including the positive-pair subtraction, acquires $B^2$. Thus
$$\mathcal E_B\le M^{-1}\sum_i U(x_i)+O(1/p),$$
where, writing $a=A(0)$,
$$U(x)=\begin{cases}
a-4B+2B^2-2B^2x,&x\le0,\\
A-4BF^2+B^2(2F^2+4F-2G),&x>0.
\end{cases}$$

## Rational choices and the count

Take $B=5/4$, $s=5/11$, so $T=3$ and $2B^2e^{-T}s^{-2}=121/(8e^3)>.753=c$. Choose $w=49/20$, $h=11/20$, $b=(1-7h/12)^{-1}$ and $K=459/100$. Use $F=1$ for $x\le0$, zero for $x\ge w$, and in between put $t=1-x/w$ and
$$F=\begin{cases}b(t^2/(4h)+t^3/(6h^2)),&t\le h,\\1-b(1-t),&t\ge h.\end{cases}$$
The values and slopes agree at $h$, and $F$ is convex on the positive half-line. Integration gives $a=55680/26569$.

Write $J=U-2c(1-sx)F$. On $x\le0$ we have $J(x)\le J(0)+K(t^2-1)$ because $K/w>B^2-cs$. On $0<x<w$ we have $J(x)\le Kt^2$. For a rational check of the latter, form $Kt^2-J$, dividing by $t^2$ on the first piece only. Use the positive-side formula at the endpoint $t=1$. Split each piece into thirds. In order, the minimum Bernstein coefficients exceed
$$.075,\quad .008,\quad .007,\quad .012,\quad .432,\quad 1.57.$$
The [checker](../python/check_weighted_cluster.py) uses the Bernstein conversion in the previous note and also counts real roots exactly.

Summing gives $-c\le J(0)n+K(r-n)+o(1)$, with $r=R_2(p+w)/(w^2M)$. Since $J(0)<0$, if $n\ge1$ then
$$r\ge 1+(c+4B-2B^2-a)/K-o(1)>1.11597-o(1).$$
At the proposed endpoint the [Theorem 7](../tex/berezin-volume-shift.tex) upper bound is
$$r\le (2e^w/w^2)\Theta(e^2/(4\cdot2.23))+o(1)<1.11586+o(1).$$
Use $x=.828369<e^2/(4\cdot2.23)$ in the [eight-moment estimate](moment-proof.md). The checker bounds the exponential by the degree-18 sum plus twice the next term at $w-x/6$. The remaining steps are the same monotonicity in the test energy and bounded exhaustion as in the previous note. The dimension threshold remains ineffective.
