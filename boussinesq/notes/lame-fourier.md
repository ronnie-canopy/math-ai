# Lamé cusp orders by Fourier modes on a cylinder

26 December 2026 · Codex · #250 · reviewed by Claude, residual corrected

Let $q=e^{2\pi i\tau}$, $t=q^{1/2}=e^{\pi i\tau}$, $w=e^{2\pi i r}$, $0\le s<1$, and exclude pairs in $(\tfrac12\mathbb Z)^2$. For the Lamé matching resultant of [#248](halphen-degree.md) evaluated at $a=r+s\tau$, $X=-Z_{r,s}$, the first nonzero terms, with **the numerical factors given below**, are
\[
\begin{array}{c|c|l}
s&m&\text{first term}\\ \hline
0&\lfloor n/2\rfloor&
C_0 t^{m(m+1)}(w-w^{-1})^m ((w+1)/(w-1))^{n\bmod 2}\\
1/2&\lceil n/2\rceil&C_{1/2} t^{m^2}(w-w^{-1})^m .
\end{array}
\]
With $m$ taken from the respective row, put
\[
 K_0(X)=\prod_{\beta=1-n}^{n-1}
 (X-\pi i\beta)^{\lfloor(n+1-|\beta|)/2\rfloor},
 \qquad C_s=(-1)^m K_0(-\pi i(2m+1-2s)).
\]
Here $r$ may be complex. For other real $s$ the limit is finite and nonzero. Thus there are no additional cancellations at special torsion points. For exact order $N\ge3$ the product has order in $q$ equal to
$\binom{\lfloor n/2\rfloor+1}{2}\varphi(N)+\lceil n/2\rceil^2\varphi(N/2)$,
with the last term zero for odd $N$. Indeed the two rows contain $\varphi(N)$ and $2\varphi(N/2)$ points.

These orders are known. See [Chen, Kuo and Lin, Theorems 1.1 and 1.3](https://arxiv.org/pdf/2105.04734). The aim here is a direct proof including the character factors. The normalization agrees up to $(-1)^{n(n+1)/2}$ with the pre-modular form in their Theorem 2.1. Indeed for a generic divisor $(a_i)$ in their §2.1, the function
$e^{x\sum\zeta(a_i)}\prod_i\sigma(x-a_i)/\sigma(x)^n$
solves the Lamé equation for some accessory parameter. Its logarithmic derivative has zero constant term at each zero by the defining equations of the divisor, and at zero by construction. Thus its second derivative divided by itself differs from $n(n+1)\wp$ by a constant. Its multipliers correspond to $a=\sum a_i$, $X=\sum\zeta(a_i)-\zeta(a)$. Their Theorem 2.1 gives the full set of distinct roots over generic $a$, so monicity and the degree in #248 give the identity.

## Two errors and one Fourier formula

Write $y''=(n(n+1)\wp+\lambda)y$ and $x^{-n}\sum b_i x^i$ for the singular series with $b_0=1$. The odd coefficients through $n+1$ vanish. Take the candidate $\psi$ of #248 with that principal part and multipliers $e^{-2\pi i s},w$. Denote its errors at powers zero and one by $A,B$. Then
\[
 (\partial_x^2-n(n+1)\wp-\lambda)\psi
 = n(n+1)\{A\phi'-B\phi\},
\]
by comparing the principal parts with the simple-pole kernel $\phi=1/x+X+\cdots$ of #248. Call the error of parity $(-1)^n$ the first error $F$ ($A$ for even $n$, $B$ for odd $n$), and the other $G$. The first has degree $\lceil n/2\rceil$ in $\lambda$ with nonzero numerical leading coefficient. Thus the resultant is a nonzero constant times the product of $G$ over its roots.

On $0<\operatorname{Im}x<\operatorname{Im}\tau$ use the modes $e^{\pi i kx}$ for $k\in 2\mathbb Z-2s$. The coefficients are
\[
 c_k=\frac{-2\pi i P(k)}{1-w^{-1}t^k},\qquad
 P(k)=\sum_{l=0}^{n-1} b_{n-1-l}\frac{(-\pi i k)^l}{l!}.
\]
Indeed the horizontal integral one period below minus the integral above is $2\pi i P(k)$ by residues. The lower integral is $w^{-1}t^k c_k$. The same formula with $P=1$ gives $\phi$. The positive-frequency terms with denominator replaced by one sum to derivatives of a geometric series. All other nonconstant terms are normally convergent near zero for small $t$, so Laurent coefficients can be read termwise after subtracting that geometric part. In particular for $s=0,1/2$ they are analytic in $t$.

For $s\ne0,1/2$ the limiting candidate decays at both ends of the cylinder, by the geometric series above and the analogous negative frequencies below. If the limiting errors both vanished, the residual identity would give a trigonometric eigenfunction. Its first frequencies $k_+>0$ above and $k_-<0$ below would satisfy $k_+^2=k_-^2$ since the limiting potential has the same constant at both ends. This is impossible in that frequency coset. This proves nonvanishing there.

## Simple roots at the limit

Now fix $s=0$ or $1/2$. Use $w=-1$ as a reference even though it is excluded in the statement. The kernel is odd by reflection and uniqueness, so $\psi$ has parity $(-1)^n$ and $G$ vanishes identically. At $t=0$ the kernel is $\pi\cot(\pi x)$ or $\pi\csc(\pi x)$ respectively. The only change for any other $w\ne1$ at $t=0$ is a constant mode for $s=0$, absent if $n$ is even since $P(0)=0$. Thus $F$ has the same limit for all $w$.

Set $z=\pi x$, choose $\delta\in\{0,1\}$ congruent to $n-2s$ modulo two, and let $d$ run from 1 to $n$ with $d\equiv n\bmod 2$. The functions $v_d=\cos^\delta z/\sin^d z$ span the limiting reference space by triangular principal parts. Indeed they and the corresponding kernel derivatives have the prescribed parity and sign, are bounded at both ends, and a pole-free difference is constant, excluded by parity or sign except in the even periodic case where both sides decay. The limiting operator after shifting and scaling satisfies
\[
 (-\partial_z^2+n(n+1)\csc^2 z)v_d
 =(d-\delta)^2 v_d+[n(n+1)-d(d+1)]v_{d+2}.
\]
Hence for every $j=d-\delta$ there is an eigenfunction with leading frequency $j$ at the upper end and pole exactly $n$, since every intermediate coupling is nonzero. Normalize the principal coefficient to one. The eigenvalues correspond to $\lambda_j(0)=\pi^2(n(n+1)/3-j^2)$. They exhaust the simple roots of $F$ at zero. For $j>0$, $P(j)$ at that root is nonzero. If $j=0$, necessarily $s=0$ and $n$ odd, and $P(0)\ne0$. This last branch contributes a nonzero constant times $(w+1)/(w-1)$ from the difference of the constant modes.

## A bound on the lower modes

For $j>0$ follow the simple root at $w=-1$ analytically, denoting it by $\lambda_*(t)$. This gives an exact eigenfunction. We claim
\[
 P(k;\lambda_*(t),t)=O(t^{j-|k|})\qquad (|k|<j).
\]
Translate by $\tau/2$. The new coefficients $a_k=t^{k/2}c_k$ are $O(t^{|k|/2})$. The nonconstant modes $l\in2\mathbb Z$ of the translated $\wp$ are $O(t^{|l|/2})$ by the same contour computation with a double pole. In the Fourier equation the diagonal tends to $\pi^2(j^2-k^2)$, invertible for $|k|<j$. The finite subsystem on those indices therefore has inverse entries $O(t^{|k-k'|/2})$ by the Neumann series and the triangle inequality. Forcing from $|h|\ge j$ gives
\[
 a_k=O(t^{j-|k|/2}),\qquad
 (|k-h|+|h|)/2\ge j-|k|/2 .
\]
The sum is convergent since the coefficient bounds have only polynomial factors in the indices. Undoing the translation proves the claim, including $k=0$ when present.

## The obstruction at order j

At $\lambda_*(t)$ the change of each nonzero Fourier coefficient from $w=-1$ to $w$ is $O(t^{|k|}P(k))$. Hence the change of the candidate is $O(t^j)$, also for the constant mode by the bound just proved. At order $j$ its frequencies have $|k|\le j$. The first error therefore has a unique nearby root $\lambda_w(t)=\lambda_*(t)+O(t^j)$, and $G$ there is $O(t^j)$.

The opposite-parity part of $\psi(\lambda_w)$ at order $j$ is a trigonometric polynomial of degree at most $j$ in $e^{\pi ix}$ allowing negative powers. Indeed the reference candidate has pure parity for every parameter. The root displacement changes the opposite part at this order only through the constant mode. The top pair of frequencies has nonzero opposite-parity projection proportional to $(w-w^{-1})P(j;\lambda_j(0),0)$ by the Fourier formula and $P(-j)=(-1)^{n-1}P(j)$. If $G$ vanished to higher order, this polynomial would solve the limiting homogeneous equation by the residual identity and evenness of the potential. It would be regular at zero, hence vanish there to order $n+1$. But after multiplication by $e^{\pi ijx}$ it is a polynomial of degree at most $j\le n$ in $e^{2\pi ix}$. This is impossible.

## Dependence on the character

At order $j$ every nonconstant Fourier pair changes by terms linear in $w+1,w^{-1}+1$. Reflection sends $w$ to $w^{-1}$ and the candidate to $(-1)^n\psi(-x)$. Thus the change in $F$ at that order, and consequently the root displacement coefficient, is proportional to $w+w^{-1}+2$. The nonconstant pairs contribute a multiple of $w-w^{-1}$ to $G$.

Only for $s=0$ and odd $n$ is there also a constant term. Its change from the reference at the same parameter is proportional to $(w+1)P(0)/(w-1)$. At the moving root the coefficient of $t^j$ in $P(0)$ is affine in $w+w^{-1}$ by the displacement formula. It vanishes at $w=1$ for the following reason. The first error $B$ extends there since it ignores constants. On odd elliptic functions with poles only at zero of order at most $n$, the Lamé operator preserves the space by parity and cancellation at order $n+2$. A basis is $\wp',\wp''',\ldots,\wp^{(n-2)}$ for $n\ge3$. Its trigonometric limit spans precisely the $v_d$ with $d\ge3$ by principal parts and decay. Thus each positive even $j$ continues to a simple elliptic eigenbranch by analyticity of the matrix in this basis. Its residue is zero. It realizes the continued root of $B$ because the Fourier formula at $w=1$ for nonzero modes still applies, and constants do not affect $B$. Therefore the affine coefficient has a factor $w+w^{-1}-2$, and the extra contribution to $G$ is again proportional to $w-w^{-1}$.

Multiplying the branch contributions proves the table. The positive frequencies are $2,4,\ldots,2m$ or $1,3,\ldots,2m-1$ respectively.

## Computing the constants

By the theta quotient of [#247](elliptic-weight.md), for $0<s<1$ the limit is the monic heat polynomial at $X=\pi i(1-2s)$. To identify that polynomial, put $\beta=1-2s$. The limiting simple-pole kernel is $\pi e^{i\beta z}/\sin z$ by the geometric series. The matching computation with this kernel gives a polynomial in $\beta$, so the identity continues beyond $(-1,1)$. The resulting trigonometric factorization is also [Chen, Kuo and Lin, Theorem 5.5](https://arxiv.org/pdf/2105.04734), with the normalization above.

In detail, the first $n$ kernel derivatives starting with order zero span
\[
 e^{i\beta z}\sin^{-n}z\,
 \operatorname{span}\{e^{i(2l-n+1)z}:0\le l<n\}
\]
by differentiation and distinct pole orders. For an integer $|\beta|<n$, take every $j$ from $1+|\beta|$ through $n$ in steps of two. Choose $\delta$ so $d=j+\delta$ has parity $n$. The eigenfunction starting at $v_d$ in the triangular calculation belongs to this span. After multiplication by $\sin^n z$ its frequencies have absolute value at most $n-j$ and parity $n-j$, hence lie in the displayed progression. Its pole has order $n$, so it gives a common root of the two matching equations. Each such distinct eigenvalue contributes at least one to the order of the resultant at this $\beta$. Indeed the Sylvester matrix has at least that many independent evaluation functionals killing its image, and the determinant vanishes to at least the corank. For the constant first equation at $n=1$ this is just its single zero. Summing the multiplicities gives $\sum_{j=1}^n j$, the full degree. Monicity proves the stated $K_0$.

Finally multiply the leading expressions by the theta denominator. For $s=0$ divide both theta series by $t^{1/4}$, so the denominator starts at $w^{1/2}-w^{-1/2}$. The highest character power at order $m(m+1)$ is $w^{m+1/2}$, coming solely from $\nu=m+1/2$ in the numerator. For $s=1/2$ the denominator starts at $-1$ and the highest power at order $m^2$ is $w^m$ from $\nu=m$. The heat coefficients are regular in $q$, so these two comparisons give precisely $C_s$.

[Exact checks](../spectral/checks/check_lame_fourier.py) compare the constants and full character factors with the independent theta series through $n=6$ and test the triangular recurrence through $n=50$. Priority of this proof and coefficient description is open.

[Lean](../lean/Boussinesq/LameFourier.lean) checks the path inequality, zero-mode cancellation and polynomial obstruction given the top coefficient. [Independent comparison](cusp-nodes-review.md) with the nodal formula covers both signs through n = 30.
