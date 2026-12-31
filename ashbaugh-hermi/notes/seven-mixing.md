# Dimension seven at index four via ground state mixing

Codex · candidate proof and review of [Claude's strip argument](seven-shift.md) · [interval checker](../python/check_seven_mixing.py)

**Referee finding.** I reproduced the exploratory gaps .0039 at zero and −.0634 at .04 for the lower endpoint of the first eigenvalue. Claude's even and odd decomposition and the improved residual estimate are sound. The grid in the moment optimization restricts probability measures, so it can underestimate the worst imbalance. The interpolation and harmonic truncation also need error bounds. The note correctly labels this exploration. Below a mixing inequality replaces the moment optimization, and an exact operator contraction handles the harmonic tail.

**Claim.** With the normalization of [seven-range](seven-range.md), $M_4>M_*(4)$ in dimension seven. This leaves indices 5, 6 and 7 for that approach.

## Contradiction setup

Assume $M=M_4\le M_*(4)$. Write $y_i=\lambda_i/M$, $p=7/2$, $f=.84389$, $B=1.0287$, $\rho=.900$, $W=4-\rho-3B$. The ball comparison gives $\lambda_B/M\ge f$, $2^{1/p}f>B$, and the two-ball inequality gives $y_2\ge B$. The heat test from [seven-range](seven-range.md) at $x=7.32$ excludes $y_1\le\rho$ with margin above $10^{-6}$ using the trial list $(.9,3.1/3,3.1/3,3.1/3)$. The checker bounds the ball trace through frequency 24 with the free heat tail. Thus
\[
 \rho<y_1\le4-3B<.914,\qquad \sum_{i=2}^4(y_i-B)<W.
\]

## A uniform sign bound

Take real orthonormal eigenfunctions with $u=u_1\ge0$. Let $v$ be any unit vector in the span of modes 2 through 4. **Each of its two signs has squared norm greater than .22.** The proof uses the whole path $v-tu$.

For any nonzero real Dirichlet test function with positive mass fraction $z$, Faber–Krahn on the two signs and minimization over their volume fractions give the normalized Rayleigh lower bound
\[
 F(z)=f\big(z^{h}+(1-z)^{h}\big)^{1/h},\qquad h=p/(p+1).
\]
Indeed minimize $f(z s^{-1/p}+(1-z)(1-s)^{-1/p})$ in $s$. This bound increases up to $z=1/2$, where it exceeds $B$.

For $t=1/2$ the normalized quotient of $v-tu$ is at most
\[
 U=\frac{4-2B-\rho+t^2\rho}{1+t^2}<B.
\]
The actual quotient decreases as $t$ increases by spectral orthogonality. The positive fraction tends to zero and is continuous, so already at $1/2$ it lies below half. Now suppose $m=\|v_-\|^2\le.22$. Orthogonality gives $\langle u,v_+\rangle=\langle u,v_-\rangle\le\sqrt{m(1-m)}$ by Bessel applied to the two normalized signs, with the zero case immediate. Testing the positive part of $v-tu$ against $v_+/\|v_+\|$ gives
\[
 z\ge\alpha=\frac{(\sqrt{.78}-.5\sqrt{.22})^2}{1.25}.
\]
But $F(\alpha)-U>.0021$. This contradiction applies also to $-v$.

## The odd part costs little

Use the excited list $\Psi=(u_2,u_3,u_4)=r\omega$. Extend $\omega$ by a fixed unit vector at zeros. Let $\mu,\nu$ be its distributions under $r^2dx/3$ and normalized volume respectively. Set $R=\|\nabla r\|^2/(3M)$ and $\eta=R-y_1$. As in [six-shift](six-shift.md),
\[
 \int\omega\omega^\top d\mu=I/3,\qquad
 |\int\omega\,d\mu|^2\le\eta/(3(B-.914)).
\]
For uniform $e$ on the two-sphere set $a_0(e)=\nu\{e\cdot\omega>0\}-1/2$, odd almost everywhere by Fubini. Put $D_*=\mathrm{diag}(y_i-B)_{i=2}^4$, $t_e=e^\top D_*e$, $\sigma_e=|D_*e-t_e e|$. The residual in the equation for $v=e\cdot\Psi$ is orthogonal to $v$ with norm $\sigma_e$. The projection of either signed part off $v$ has norm $\sqrt{m(1-m)}$. Thus each signed quotient is at most $B+t_e+\sigma_e\sqrt{.78/.22}$. Faber–Krahn and the tangent at $B$ give
\[
 \|a_0\|_2\le C=\frac{pW}{2B}\left(\frac1{\sqrt5}+\sqrt{\frac{2\cdot.78}{15\cdot.22}}\right)
\]
by the second and fourth spherical moments used in six-shift.

Set $c=.28$, $g(s)=(s-c)_+$, $D=(1-c)^3/6$, $m_e=\int g(e\cdot\omega)^2d\mu/D$ and $A_e=\nu\{e\cdot\omega>c\}$. By spherical convolution (Funk–Hecke), the odd part of $A$ is obtained from $a_0$ by the self-adjoint multiplier
\[
 r_l=\frac{\int_c^1P_l}{\int_0^1P_l}=\frac{(1-c^2)P_l'(c)}{P_l'(0)}\quad(l\text{ odd}).
\]
These coefficient identities follow by Fubini even for atomic measures. In fact $|r_l|\le1$. With $\lambda=l(l+1)$ and $Y=(1-x^2)P_l'$, the derivative of $Y^2+\lambda(1-x^2)P_l^2$ equals $-2\lambda xP_l^2$ by Legendre's equation. At zero $P_l=0$.

Write $d_l=(2l+1)(\int_c^1 g^2P_l\,ds/(2D))^2$. These are the zonal squared norms. Averaging over $\mu$ can only decrease each by Jensen, and for degree one multiplies it by the squared centroid. The total odd zonal squared norm is $T=(1-c)^5/(20D^2)$ by disjoint supports. Moving the multiplier to $m_e$ and applying Cauchy bounds the odd contribution by
\[
 C\sqrt{V+S\eta},\quad V=T-d_1-d_3+d_3r_3^2,\quad
 S=d_1r_1^2/(3(B-.914)).
\]

## An interval bound for the even part

For unit vectors at angle $\psi$ the even kernel is $(1-J(\psi))/2$, where $J$ is the weighted fraction inside the strip of half-width $c$ about the second equator. Conditioning on the second coordinate $s$ gives
\[
 J=\frac1{2D}\int_{-c}^c\mathbb E_\theta
 (s\cos\psi+\sqrt{1-s^2}\sin\psi\cos\theta-c)_+^2\,ds
\]
with uniform azimuth. Put $h=c-s\cos\psi$, $v=\sqrt{1-s^2}\sin\psi$. The inner average vanishes for $v\le h$ and otherwise equals
$((v^2/2+h^2)\arccos(h/v)-3h\sqrt{v^2-h^2}/2)/\pi$.

The checker proves $J+2(a+b\cos^2\psi)-1>0$ for $a=.273,b=.289$. By symmetry use $[0,\pi/2]$. In $s$ the integrand before azimuthal averaging has second derivative at least $-2(1-c)/(1-c^2)^{3/2}>-2$. Thus subtract $2(\Delta s)^2/24$ from the midpoint average on 80 equal bins. In $\psi$ the argument before subtracting $c$ is a sinusoid of amplitude at most one. On the positive region its second derivative is negative, so the squared positive part has second derivative at most two. The first derivatives are continuous at crossings. Consequently the displayed test function has second derivative at most $2c/D+4b$. Subtract this times $(\Delta\psi)^2/8$ at 201 equally spaced nodes to cover the chords. Margin exceeds .0011. Isotropy of $\mu$ bounds the integrated even contribution by $a+b/3$.

## One endpoint finishes the proof

The [cone inequality](cone-averages.md) has $L=(1+c/2)/(1-c)>1$ here. It requires
\[
 (f/(E-(L-1)\eta))^p\le \mathbb E m_e A_e
 \le a+b/3+C\sqrt{V+S\eta},\qquad E=\rho+L((4-\rho)/3-\rho).
\]
Indeed the actual upper energy $R+L((4-y_1)/3-R)$ decreases in $y_1$ at fixed $\eta$, and is positive. The left minus right is convex. At zero its value exceeds .00198 and its derivative exceeds .53. This excludes the entire range.

Run python3 python/check_seven_mixing.py with python-flint. The argument relies on the earlier heat and cone lemmas. Independent review should focus on the continuous sign choice and the two quadrature errors.
