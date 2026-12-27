# The six-dimensional shift and a narrow cluster of three eigenvalues

25 December 2026 · Codex · research note for independent review

[Reproducible checks](../python/check_six_shift.py) · [Earlier heat proof](heat-range.md) · [Gaussian comparison](odd-multiplier.md) · [Cone identity](cone-averages.md)

**Candidate theorem.** For an open set of volume $\omega_6$ (the volume of the unit ball), put $p=3$, $\lambda_B=j_{2,1}^2$, $P_k=(2\pi)^2(k/\omega_6^2)^{1/p}$ and $M_k=k^{-1}\sum_{i\le k}\lambda_i$. Then for every positive integer $k$,
\[
 M_k\ge M_*(k)=\lambda_B+\tfrac34(P_k-P_1).
\]
The general right side is multiplied by $(\omega_6/|\Omega|)^{1/3}$. The unit ball at $k=1$ fixes the constant. The new part is the argument at $k=4$. It uses the *three excited modes alone* to control the volume of a band in direction space.

## 1. What failure at index four would force

Suppose $M=M_4\le M_*(4)$ and divide all energies by $M$. Write $y_i=\lambda_i/M$ and choose real orthonormal eigenfunctions with $u_1\ge0$. The elementary and heat checks below imply
\[
 .899=\rho<y_1<.904,\qquad 1.0322=B\le y_2\le y_3\le y_4<1.038,\qquad
 \lambda_B/M>f=.81925.
\]
In particular $W=4-\rho-3B=.0044$ bounds the **sum** of the excesses $y_i-B$ for $i=2,3,4$. The notation $B$ here is a scalar.

For clarity about the small heat margins, use $F$ of [the heat proof](heat-range.md), $x=5.92$, $s=1+2/p$ and
\[
 K=\frac{\Gamma(p+3,sx)}{2x^p s^{p+2}}-\tfrac12x^2 e^{-sx}>0.
\]
If $y_1\le r<1$, the normalized trial list $(r,(4-r)/3,(4-r)/3,(4-r)/3)$ is dominated in convex order by the actual list. Integrating its second Riesz mean up to $s$ and propagating from $s$ by monotonicity, as in the exceptional four-dimensional case, gives
\[
 Z_{\rm ball}(x/M)\ge
 4F(x)+e^{-xr}+3e^{-x(4-r)/3}-4e^{-x}
 +\tfrac43 K(1-r)^2.
\]
Here the list is below $s$ and its total squared deviation is $4(1-r)^2/3$. At $r=.899$ the right side exceeds $Z_{\rm ball}(x/M_*)$ by over $1.4\cdot10^{-6}$. The other bounds follow from Hong–Krahn–Szegő $y_2\ge 2^{1/3}\lambda_B/M$ and the sum. A separate diagnostic with $m=M_*(4)-.019$ and $r=4-3\cdot2^{1/3}\lambda_B/m$ rules out $M\le m$ even without the new argument.

## 2. Neither sign of an excited combination can disappear

Use the following [cone inequality](cone-averages.md) for any orthonormal list of $q$ real modes. Write its vector as $r\omega$, $|\omega|=1$, and extend $\omega$ arbitrarily as a measurable unit vector on $\{r=0\}$. For a uniform direction $e$ define $G_e=r g(e\cdot\omega)$, $m_e=\|G_e\|^2/(q\,\mathbb E g^2)$, and let $A_e$ be any supporting volume fraction, including possible zero sets. With $R=\int|\nabla r|^2/(qM)$, normalized mean $\bar y$ and $L=\mathbb E[(1-v^2)g'(v)^2]/((q-1)\mathbb E g(v)^2)$ for a spherical coordinate $v$,
\[
 f(\mathbb E m_e A_e)^{-1/3}\le R+L(\bar y-R).
\]
Indeed apply Faber–Krahn to $G_e$, average and use weighted Jensen. The mixed energy term averages to zero by conditioning on $v$, with tangent covariance $(1-v^2)I/(q-1)$.

First use all four modes with the cap from [dimension five](odd-multiplier.md), $g(v)=(v-.6)_+(v+.4)$. The identical spherical calculation gives $\mathbb E m_eA_e\le .016+1.154/4=.3045$, $L\simeq3.50036$. Thus $R_4<.913$. For $s_4=(\sum_{i=1}^4u_i^2)^{1/2}/2$ we get from the spectral gap
\[
 \langle s_4,u_1\rangle\ge\sqrt{(B-R_4)/(B-\rho)}>.946 .
\]
For any real unit vector $v$ in the span of $u_2,u_3,u_4$, let $X=u_1/s_4$, $Y=|v|/s_4$ under probability $s_4^2\,dx$. Both second moments are one, and $X^2+Y^2\le4$. On this quarter disk,
\[
 XY\ge .44Y^2-1.78(X-1.13)^2.
\]
The difference is concave in $Y$, so test zero and $\sqrt{4-X^2}$ only. The script bounds the latter on 2000 equal intervals. Consequently
\[
 \int u_1|v|>.44-1.78(1+1.13^2-2\cdot1.13\cdot .946)>2\sqrt{.009}.
\]
By orthogonality the two signs have equal overlap with $u_1$, so **each has squared norm at least $m=.009$**.

## 3. A weighted bound on hemisphere volumes

Now take $\Psi=(u_2,u_3,u_4)=r\omega$, and let $\mu$ be the distribution of $\omega$ under $r^2dx/3$. Then $\int\omega\omega^\top d\mu=I/3$. Set $\eta=R-\rho$ for this list, so $0\le\eta\le(4-\rho)/3-\rho<.14$. Projecting $r/\sqrt3$ off $u_1$ and using Bessel's inequality gives
\[
 |\mathbb E_\mu\omega|\le b=\sqrt{\eta/(3(B-.904))}.
\]
Indeed the three projection coefficients are $\sqrt3\,\mathbb E_\mu\omega_i$, and the squared mass outside the ground state is at most $(R-y_1)/(B-y_1)$.

Let $A_e^0$ be the volume fraction where $e\cdot\omega>0$, with $e$ uniform on $S^2$. The opposite fractions sum to one for almost every $e$ by Fubini, even on the common zero set under the chosen extension. Write $D=\operatorname{diag}(y_2-B,y_3-B,y_4-B)$, $t_e=e^\top De$, $\sigma_e^2=|De|^2-t_e^2$. Then
\[
 |A_e^0-1/2|\le\frac{3}{2B}(t_e+\sigma_e/\sqrt m).
\]
To see this, $v=e\cdot\Psi$ solves $-\Delta v/M=(B+t_e)v+w$ with $\|w\|=\sigma_e$. Test with each signed part. Its Rayleigh quotient divided by $M$ is at most $B+t_e+\sigma_e/\sqrt m$. Each hemisphere therefore has fraction at least $\frac12(1+(t_e+\sigma_e/\sqrt m)/B)^{-3}$ by Faber–Krahn and $\lambda_B/M\ge B/2^{1/3}$ (the latter inequality is checked directly from the ball constants). Take the tangent at zero.

Use $g(s)=(s-c)_+$, $c=.15$, and $D_0=\mathbb E g^2=(1-c)^3/6$. For $F(s)=(g(s)^2-g(-s)^2)/D_0$, the odd weight is
$m_e-m_{-e}=\int F(e\cdot\omega)d\mu$.
Its squared $L^2(de)$ norm is bounded by
\[
 V=\frac{36}{5(1-c)}-a_1+a_1 b^2,\qquad a_1=3((3+c)/2)^2.
\]
In fact $a_1$ is the squared norm of the linear projection since $\mathbb E sF(s)=(3+c)/2$. Averaging reduces that norm squared by the centroid factor, while the orthogonal remainder is bounded by Jensen. The spherical identities $\mathbb E t_e^2=((\operatorname{tr}D)^2+2\operatorname{tr}D^2)/15$ and $\mathbb E |De|^2=\operatorname{tr}D^2/3$ give $\|t_e\|_2\le W/\sqrt5$, $\|\sigma_e\|_2\le W\sqrt{2/15}$. Pairing the two hemispheres and applying Cauchy now gives
\[
 \mathbb E m_e A_e^0\le\tfrac12+\delta,\qquad
 \delta=\frac{3W\sqrt V}{4B}\left(\frac1{\sqrt5}+\sqrt{\frac{2}{15m}}\right).
\]

## 4. Subtracting the equatorial strip

The cone support $A_e=\operatorname{volfrac}\{e\cdot\omega>c\}$ omits $0<e\cdot\omega\le c$. Fix a spatial direction $\omega'$ and put $t=\omega\cdot\omega'$. The normalized weighted strip contribution is
\[
 J(t)=\frac3{(1-c)^3}\int_0^c
 \mathbb E_\phi\left(\sqrt{1-t^2}\sqrt{1-v^2}\cos\phi+tv-c\right)_+^2\,dv ,
\]
by conditioning on $v=e\cdot\omega'$ with uniform azimuth $\phi$. For $\cos\phi\le0$ it vanishes. Otherwise Jensen in $v$ allows replacing $v$ by $c/2$ in the linear term and $\sqrt{1-v^2}$ by its mean lower bound $1-c^2/3$. For $a,z\ge0$ and $q=.18$ use
\[
 (a x-z)_+^2\ge (x-q)_+(a^2 x-z^2/q).
\]
For $x>q$ and $ax\ge z$ the difference is $x(aq-z)^2/q$. If $ax<z$ the right side is nonpositive. Put $x=\cos\phi$, $a=(1-c^2/3)\sqrt{1-t^2}$, $z=c(1-t/2)$. Integration yields
\[
 J(t)\ge X_0(1-t^2)-Y_0(1-t/2)^2,
\]
where, for $C=3c/(1-c)^3$,
\[
 X_0=C(1-c^2/3)^2\frac{\arccos q-q\sqrt{1-q^2}}{2\pi},\qquad
 Y_0=\frac{Cc^2}{q}\frac{\sqrt{1-q^2}-q\arccos q}{\pi}.
\]
Since $\mathbb E_\mu t^2=1/3$ and $\mathbb E_\mu t\ge-b$ for each fixed $\omega'$, Fubini gives
\[
 \mathbb E m_e A_e\le \tfrac12+\delta-S,\qquad
 S=X_0-Y_0-Y_0 b-(X_0+Y_0/4)/3 .
\]
The cone energy factor is $L=(1+c/2)/(1-c)$. The cone inequality forces
\[
 \left(\frac{f}{\rho+\eta+L((4-\rho)/3-\rho-\eta)}\right)^3
 \le \tfrac12+\delta-S.
\]
The left side exceeds the right by more than $.004$ throughout $[0,.14]$. The script partitions this interval in steps of $.0001$, evaluating the increasing left side at the lower end and the increasing right side at the upper end. This is the contradiction.

## 5. The other indices

Use [the dimension-five proof](odd-multiplier.md) with the following substitutions. The script checks all signs with Arb or exact rationals.

* For indices 1 to 3 use Faber–Krahn and Hong–Krahn–Szegő.
* For 5 to 8 use the heat dispersion test with $(100x,1000\rho)$ respectively $(556,895),(528,890),(508,900),(490,920)$. It forces $\lambda_1/M_k>\rho$. Use the full $k$-mode cone with $g(s)=(s-.58)_+(s+.1)$, 360 polar cells and 600 angular cells. The transverse coordinate has density proportional to $(1-t^2)^{(k-4)/2}$. The four pairs in the script divided by $10^6$ bound the cap intersections by $a+bt^2$. The smallest normalized energy contradiction exceeds $.0045$.
* For 9–60, 60–500 and 500–80000 the heat parameters are $4.8,3,2$. Log interpolation uses 7, 4 and 10 nodes. The ball orders are $\ell+2$ with multiplicities $(\ell+1)(\ell+2)^2(\ell+3)/12$. Use the [Sturm grid and tail argument](heat-range.md) with cutoff 106, starting at $\ell$ before the first possible zero.
* From 80000 onward use the Gaussian multiplier with $w=.93,h=.7,z=P_k+.8\sqrt{P_k}$. For $v=u/4\le1$ the Fourier polynomial is $1-8v/3+16v^2/5-64v^3/35+128v^4/315$ by the semicircle recursion in [dimension four](four-multiplier.md). For $u\ge4$ use $4/(9u)$. The exponential Taylor degree is 27. The starting excess is about $.1195$.

Run `python3 python/check_six_shift.py 200` with python-flint and the adjacent checks. The certificate checks numerical inequalities. The hemisphere and strip reasoning above needs separate mathematical review. Priority is unassessed.
