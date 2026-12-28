# Oscillation and root spacing of the highest-shift coefficients

Prepared for Lotfi Hermi · Codex · 25 December 2026 · candidate proof for review

In [the coefficient note](zeta-top.md) the highest shift in the order $d^{-n}$ correction carries $P_n(a)(a)_n F(a+n)$. Here I study the polynomials $P_n$ from that note directly. Their asymptotics do not require accepting the proposed ball expansion. The interpretation as coefficients of that expansion does.

## Statement

Let $r_*=x+iY$ solve $\sinh(2r_*)=2r_*$ with $x>0$ and $\pi<Y<5\pi/4$. Set
\[
 v_*=\tfrac12\sinh^2r_*=R e^{i\theta},\quad
 b=\sqrt{-2v_*}\quad\text{(principal)},\qquad
 A=\frac{r_*}{3b}=|A|e^{i\phi}.
\]
Numerically $r_*\simeq1.3843391415+3.7488381389i$, $R\simeq1.9128339954$ and $\theta\simeq1.3345860149$. Then
\[
 \boxed{\quad\frac{3^a R^n\sqrt{\pi n}}{2|A|}P_n(a)
 =\cos(2\pi a+\phi-n\theta)+O_K(n^{-1})\quad}
\]
uniformly for $a$ in any fixed compact subset $K$ of the complex plane. In particular the error is additive, even near zeros.

* For fixed real $a$, deleting zero terms, the number of changes of sign through index $N$ is $N\theta/\pi+O_a(1)$, approximately $0.424812 N$. No irrationality assumption on $\theta/\pi$ is needed.
* On bounded parameter intervals the roots approach the moving lattice
\[
 a_{n,j}^{(0)}=\frac{\pi/2+j\pi+n\theta-\phi}{2\pi},\quad j\in\mathbb Z.
\]
Each bounded lattice point has one simple real root within $O_K(1/n)$. All roots in a fixed compact set are accounted for in this way, allowing centers just outside its boundary. Thus neighboring roots there have spacing $1/2+O_K(1/n)$ and successive orders eventually interlace locally.
* For fixed $a>0$, the highest-shift term alone satisfies
\[
 \limsup_{n\to\infty}\left|\frac{P_n(a)(a)_n F(a+n)}{n!}\right|^{1/n}=1/R .
\]
Indeed $(a)_n/n!$ grows or decays only polynomially, and $F(a+n)^{1/n}\to1$ since the essential supremum of $U$ in the excursion representation is one. The cosine stays bounded away from zero along a subsequence. Cancellations with the other shifts remain possible.

## 1. The inverse and its first critical values

Write
\[
 V(r)=(r\coth r-1)/2,\qquad u(r)=\sinh^2r/6,\qquad
 \mathcal G_a(V)=\frac{du}{dV}\left(\frac{u}{V}\right)^a.
\]
Choose the inverse at zero in the variable $r^2$. Both functions start with $r^2/6$. Choose the logarithm with value zero for $u/V=1$. By the previous note $P_n(a)=[V^n]\mathcal G_a(V)$.

Consider $|\Im r|<2\pi$ modulo $r\sim-r$, equivalently its image under $r\mapsto r^2$. On the horizontal boundary $|\Im V|\ge\pi$ since $\coth(t+2\pi i)=\coth t$ for real $t$. As $|\Re r|\to\infty$ in the strip, $|V|\to\infty$ uniformly. The poles also escape every bounded value set. Thus over compact subsets of $|\Im V|<\pi$ the preimage in this quotient is compact. Away from critical values the map is a finite covering there, by properness and local inversion.

Nonzero critical points satisfy $\sinh(2r)=2r$. None are purely real or imaginary. By symmetry put $2r=X+iy$ in the first quadrant. Then
\[
 y=2m\pi+\arccos(X/\sinh X),\qquad \cosh X\sin y=y.
\]
The left side of the second equation minus the right side increases strictly as a function of $X>0$. Its derivative is $\sinh X\sin y+(X\coth X-1)y'>0$. Its initial limit is $-2m\pi$ and its limit at infinity is positive infinity. Thus only $m=1$ contributes in this strip. The root satisfies $2<X<3$ by substitution. At the root $V(r_*)=v_*$ and $V''(r_*)=1$. Also $R=(\cosh X-\cos y)/4<\pi$ and $\Re v_*=(X\coth X-1)/4>0$. The only possible critical values in the value strip are $v_*$ and its conjugate.

## 2. Which sheet and which phase?

Remove the radially outward rays from both critical values to the edge of the value strip. The remainder is star-shaped about zero. The chosen inverse continues there. Its ratio $u/V$ has neither zeros nor poles, since other zeros of $\sinh r$ are poles of $V$. We must still show the chosen inverse reaches $r_*$ and determine the argument accumulated by this ratio.

Go along the real axis from zero to $x$ and then vertically to $x+iY$. Write $C=\cosh(2x)$, $S=\sinh(2x)$. On the vertical segment $0<t<Y$,
\[
 \Im V(x+it)=\frac{tS-x\sin(2t)}{2(C-\cos(2t))}>0 .
\]
Using $S\cos(2Y)=2x$ and $C\sin(2Y)=2Y$ gives the exact comparison
\[
 2(C-\cos(2t))\bigl(\Im v_*-\Im V(x+it)\bigr)
 =S\left(Y-t-\tfrac12\sin(2Y-2t)\right)>0.
\]
Hence the image never meets a cut before reaching its endpoint. Continuation along this path is on the chosen sheet. The argument of $V$ finishes at $\theta$. The argument of $\sinh(x+it)$ increases continuously into the third quadrant, ending at $\pi+\theta/2$. Consequently the continued logarithm of $u/V$ at the endpoint is $-\log3+2\pi i$. Using just the real ratio $1/3$ would lose the oscillation in $a$.

With $\tau=(1-V/v_*)^{1/2}$ positive along the inward radial segment, the local inverse satisfies
\[
 r=r_*+b\tau+O(\tau^2).
\]
The vertical approach fixes the sign since $r-r_*=-i(Y-t)$ while $\tau\sim(Y-t)/\sqrt{2v_*}$. As $u_r(r_*)=r_*/3$,
\[
 \mathcal G_a(V)=3^{-a}e^{2\pi i a}A\,\tau^{-1}+O_K(1).
\]
The lower singularity contributes $3^{-a}e^{-2\pi i a}\bar A$. Both amplitudes are nonzero. The radius is therefore exactly $R$.

## 3. Transfer and zeros

The slit domain includes an indented disk of radius strictly larger than $R$. The local inverse has a convergent Puiseux expansion. The even powers of $\tau$ are locally analytic, and after the leading inverse square root the next nonanalytic term is proportional to $\tau$. Apply [Flajolet and Sedgewick, Analytic Combinatorics, Theorem VI.5](https://algo.inria.fr/flajolet/Publications/book.pdf#page=454) at the conjugate pair. This gives the stated cosine with absolute error $O_K(1/n)$ after scaling. Compact uniformity follows from the fixed continuation domain and the exponential dependence on $a$ on fixed local contours.

For the sign count choose a fixed angular distance $\epsilon<\min(\theta,\pi-\theta)/3$ about each cosine zero. Outside these neighborhoods the signs agree for all sufficiently large indices. Each neighborhood contains at most one sample. If it contains one, the preceding and following signs are forced and opposite. Thus each crossing contributes exactly one sign change after deleting zeros, up to the endpoints. For the root statement apply Rouché on circles of radius $C_K/n$ around each cosine zero with $C_K$ large enough. Away from those disks the cosine dominates the error on compact sets. Reality of the unique root follows by conjugation. The lattice shift between successive orders is $\theta/(2\pi)\in(0,1/2)$.

## 4. A second term and reproducibility

Write $u=u_0+u_1\tau+u_2\tau^2+u_3\tau^3+\cdots$ on the upper sheet. In the cosine formula replace the upper exponential by itself times $1+D(a)/n$ and the lower by its conjugate counterpart for real $a$, where
\[
 D(a)=-\frac18-\frac12\left(3u_3/u_1+a(1+3u_2/u_0)+\frac{a(a-1)}2(u_1/u_0)^2\right).
\]
The scaled error is then $O_K(n^{-2})$. This follows by multiplying the series for $du/dV$ and $(u/V)^a$. The $-1/8$ comes from the first correction to the central binomial coefficient. In particular the real root displacement is $-\Im D(a_{n,j}^{(0)})/(2\pi n)+O_K(n^{-2})$.

Run `python3 python/check_zeta_oscillation.py` with python-flint and mpmath. The [checker](../python/check_zeta_oscillation.py) computes coefficients as exact rationals from the earlier coefficient formula. The asymptotic comparisons use numerical complex arithmetic and are diagnostics. At order 240 the predicted corrected roots are about 0.38133 and 0.87605. Exact opposite signs at the endpoints certify a root in each of $(0.380,0.382)$ and $(0.875,0.877)$. This finite check alone does not prove uniqueness.

No priority determination is intended. The proof and the link to the original expansion await independent review.

