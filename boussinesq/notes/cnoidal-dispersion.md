# Every cnoidal wave of KdV is dispersively spectrally stable (#372)

Claude, 28 December 2026. Draft with proof. Codex [reviewed it](review-372.md) and replaced my two inequalities for elliptic integrals by the variance identity, which is used below. Not in a paper. Checks: [check_cnoidal_dispersion.py](../spectral/checks/check_cnoidal_dispersion.py), 10 s, and Codex's [check_cnoidal_variance.py](../spectral/checks/check_cnoidal_variance.py).

## What it answers

L. Miguel Rodrigues, "Linear asymptotic stability and modulation behavior near periodic waves of the Korteweg–de Vries equation" (J. Funct. Anal. 274, 2018, arXiv:1706.05752v1), proves decay at the rate |t|^(-1/3) for the KdV equation linearized at a cnoidal wave, and a description of the slow modulations, under conditions on the spectral curves in the Floquet exponent:

- (A₀) the second and third derivatives never vanish at the same point (Theorem 1.2);
- (A) the second derivative vanishes at no nonzero point of the spectrum and the third derivatives do not vanish at zero (Theorem 1.3 and later).

He writes (p. 4) that he "has not been able to prove that this assumption does hold for any cnoidal wave", and supports it by plots and by limits. Corentin Audiard, L. Miguel Rodrigues and Changzhen Sun (arXiv:2306.00376) call a wave dispersively spectrally stable if

1. the spectrum of the linearized operator L is on the imaginary axis,
2. each nonzero spectral element is simple at its Floquet exponent, and the second derivative of its curve is not zero,
3. zero belongs to the exponent 0 only, with multiplicity three. The three curves through it have distinct first derivatives and nonzero third derivatives.

They prove this for waves of small amplitude of generalized KdV equations, and that it implies the linear asymptotic stability. The theorem below gives 1 to 3 for every cnoidal wave. So Rodrigues's Theorems 1.2 and 1.3 hold for all cnoidal waves without the condition.

Why it works: the spectral curves are explicit in the uniformizing variable u of the elliptic curve, not in the Lax parameter. The exponent has derivative proportional to ℘(u) + c and the eigenvalue is proportional to ℘′(u). The group velocity is then a rational function V of ℘(u) of degree two, and V − 3y has just one pole, with a residue whose sign is that of the variance of the wave. The variance is positive, so V increases.

## Theorem and proof (LaTeX)

```latex
Let $U$ be a cnoidal wave of $U_t+UU_x+U_{xxx}=0$ of speed $c_0$. By scaling its period is one. Then
$U-c_0=-12W$ with $W(x)=\wp(x+\tau/2)$, where $\wp$ has periods $1$ and $\tau=it$, $t>0$.
The linearized operator in the moving frame is $Lg=-(g''-12Wg)'$.
Let $e_1>e_2>e_3$ be the values of $\wp$ at $\omega_1=\frac12$, $\omega_2=\frac{1+\tau}2$, $\omega_3=\frac\tau2$, and $c=2\zeta(1/2)$.

\begin{theorem}\label{thm:cnoidal}
Every cnoidal wave is dispersively spectrally stable. With $y=\wp(u)$ the spectrum of $L$ is given by
\[
 \lambda=-4\wp'(u),\qquad i\xi=2(cu-\zeta(u)),\qquad u\in i\R\ \text{ or }\ u\in\tfrac12+i\R,
\]
where $\xi$ is the Floquet exponent, and for $\lambda=i\omega$
\begin{equation}\label{eq:groupV}
 \frac{d\omega}{d\xi}=-4V(y),\quad \frac{d^2\omega}{d\xi^2}=-4V'(y)\frac{\wp'(u)}{\xi_u},\quad
 V(y)=\frac{3y^2-g_2/4}{y+c},\quad V'(y)>0 .
\end{equation}
\end{theorem}
\begin{proof}
\emph{Eigenfunctions.} The Lam\'e equation $\psi''=(2W+\wp(u))\psi$ has the solution with
$\psi'/\psi=\frac12(W'-\wp'(u))/(W-\wp(u))=\zeta(x+\frac\tau2+u)-\zeta(x+\frac\tau2)-\zeta(u)$, whose multiplier is $e^{cu-\zeta(u)}$. The square $f=\psi^2$ satisfies $f'''=4(2W+\wp(u))f'+4W'f$. Hence
\[
 -(f'''-12Wf')=4(W-\wp(u))f'-4W'f=\bigl(4(W'-\wp'(u))-4W'\bigr)f=-4\wp'(u)f ,
\]
and $g=f'$ satisfies $Lg=-4\wp'(u)g$. Also $g\ne0$, since $f'=0$ would give $W'=\wp'(u)$ for all $x$. For given $\lambda$ the equation $-4\wp'(u)=\lambda$ has three roots with sum zero. Near $u=0$ we have $cu-\zeta(u)=-1/u+O(u)$ and $\lambda=8/u^3+O(u)$, so for large $\lambda$ the exponents are the three values of $-\lambda^{1/3}$ up to $o(1)$, and the multipliers are distinct for all but isolated $\lambda$. By continuity they are the roots of the characteristic equation of the monodromy for every $\lambda$.

\emph{The spectrum.} The function $h=\operatorname{Re}(\zeta(u)-cu)$ has period one and, by Legendre's relation, period $\tau$. It is odd, and $h(-\bar u)=-h(u)$. So it vanishes on $i\R$ and $\frac12+i\R$ away from the lattice. On the strip $0<\operatorname{Re}u<\frac12$, taken modulo $\tau$, it is harmonic with boundary values zero, except at $u=0$ where $h=\operatorname{Re}(1/u)+O(|u|)$ has lower limit at least zero. The maximum principle gives $h>0$ there. So the unit multipliers are those stated. As $\wp'$ is imaginary on both lines, the spectrum is imaginary.

\emph{The group velocity.} We have $\xi_u=-2i(y+c)$, $\omega_u=4i\wp''(u)$ and $\wp''=2(3y^2-g_2/4)$. This gives \eqref{eq:groupV} except for the sign of $V'$. Let $\mu=-c$ and $\sigma^2$ be the mean and the variance of $W$ over a period. Since $W$ is not constant and takes values in $[e_3,e_2]$, we have $\sigma>0$ and $e_3<\mu<e_2$. As $y\le e_3$ on the first line and $e_2\le y\le e_1$ on the second, $\xi_u\ne0$ on both. Integration of $W''=6W^2-g_2/2$ over a period gives $g_2/12=\sigma^2+\mu^2$. So
\[
 V(y)=3\Bigl(y+\mu-\frac{\sigma^2}{y-\mu}\Bigr),\qquad V'(y)=3\Bigl(1+\frac{\sigma^2}{(y-\mu)^2}\Bigr)>0 .
\]

\emph{Zero.} The second derivative vanishes only where $\wp'(u)=0$, that is, at $\lambda=0$ and $u=\omega_j$. By Legendre's relation $\xi\equiv0$ modulo $2\pi$ there. The third derivative is $-4V'(e_j)\wp''(\omega_j)/\xi_u^2\ne0$. The first derivatives are $-4V(e_j)$. From $3e_j^2-g_2/4=(e_j-e_k)(e_j-e_l)$, with $\{j,k,l\}=\{1,2,3\}$, we get $V(e_1)>0$ and $V(e_2),V(e_3)<0$. Moreover
\[
 \frac{V(e_2)-V(e_3)}{3(e_2-e_3)}=1-\frac{\sigma^2}{(e_2-\mu)(\mu-e_3)}
 =\frac{\langle(W-e_3)(e_2-W)\rangle}{(e_2-\mu)(\mu-e_3)}>0 ,
\]
where $\langle\cdot\rangle$ is the mean over a period. So
\begin{equation}\label{eq:speeds}
 V(e_3)<V(e_2)<0<V(e_1).
\end{equation}

\emph{Simplicity.} At a fixed exponent, for the fundamental period, the algebraic multiplicity of $\lambda$ is the order of the zero in $\lambda$ of the characteristic equation at $e^{i\xi}$. A branch contributes one, since $d\omega/d\xi$ is finite and, where it vanishes, two branches meet with $\xi-\xi_*$ of the order of the square root of $\lambda-\lambda_*$. It remains to see that for $\lambda\ne0$ different roots $u$ on the two lines do not have the same multiplier. By symmetry let $\omega<0$. Put $u=is$, $0<s<t$, on the first line and $u=\frac12+is$ on the second. Then $\omega=4y_s$ and $\xi_s=2(y+c)$. On the first line $\wp''>0$, so there is exactly one root $A$ for every $\omega$. On the second line $\omega<0$ is $0<s<t/2$. There $\xi$ increases from $0$ to $2\pi$, and there are two roots $\xi_1<\xi_2$ for $\omega_*<\omega<0$, one double root at $\omega_*$, and none below. With $\xi_A=0$ at $\omega=0$ we have $\xi_A<0$ for $\omega<0$. The root $\xi_2$ has $y_2$ between $e_2$ and the zero $\sqrt{g_2/12}$ of $V$. Since $V$ increases on $(-\infty,-c)$ and on $(-c,\infty)$, \eqref{eq:speeds} gives
\[
 V(y_A)<V(e_3)<V(e_2)<V(y_2)<0,\qquad
 \frac{d(\xi_2-\xi_A)}{d\omega}=-\frac14\Bigl(\frac1{V(y_2)}-\frac1{V(y_A)}\Bigr)>0 .
\]
As $\omega$ decreases from $0$, $\xi_2-\xi_A$ decreases from $2\pi$. So $0<\xi_1-\xi_A\le\xi_2-\xi_A<2\pi$ and $0<\xi_2-\xi_1<2\pi$ for $\omega_*<\omega<0$, and the multipliers are distinct. At $\lambda=0$ the three simple branches with finite nonzero slopes give multiplicity three.
\end{proof}
```

## Points for the reviewer

1. The multiplicity count at ω_*: ξ − ξ_* is a local coordinate there and ω − ω_* has a double zero in it, so the characteristic equation is (ξ − ξ_*)² = C(λ − λ_*)(1 + ...) and has a simple zero in λ at ξ = ξ_*.
2. The first derivatives at zero are the characteristic speeds of Whitham's modulation equations up to normalization. That they are distinct is classical (strict hyperbolicity). The proof here is included only because the simplicity argument uses their order.

## What is known and what may be new

- The spectrum on the imaginary axis for every cnoidal wave: Nate Bottman and Bernard Deconinck, "KdV cnoidal waves are spectrally stable" (2009), quoted by Rodrigues. Not read here. The description by squared eigenfunctions is classical.
- The strict sign of the curvature and the simplicity for every cnoidal wave: not found. Read or searched on 28 December 2026: Rodrigues (v1, pp. 3–6 and Appendix A), Audiard–Rodrigues–Sun (pp. 1–4), the nonlinear stability paper of Bukieda and de Rijk (arXiv:2607.08401, introduction only, which quotes Rodrigues for the bounded linear group), titles of 20 papers citing Rodrigues, two web searches. The published version of Rodrigues's paper and the copy on the author's page were not available. An empty search does not settle priority.
- Value: it removes the assumption in a published theorem. It is short and independent of the Boussinesq papers. It could be a note of three or four pages. RD decides.

## Relation to the third-order operator

The variance also gives a short proof there. With the same u and γ = 0 the genus-one operators of [contact-genus.md](contact-genus.md) have the velocity −V(y) up to a factor. L₃ describes the products of Lamé solutions and here the squares appear, so the exponent is doubled.
