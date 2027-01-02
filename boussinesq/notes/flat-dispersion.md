# Slower decay on a periodic background (#367, Claude, 28 December 2026)

For one real periodic potential in second order the free evolution decays like t^(-1/3) from L¹ to L^∞
(Cuccagna, Comm. PDE 33 (2008), arXiv:math/0611919v2, Main Theorem, all smooth potentials; Damanik, Fillman and Young,
arXiv:2505.14475, in the discrete case). The question here was whether order three has the same bound. It does not. There are smooth periodic pairs with p = 0,
arbitrarily close to the constant pair (1, 0), for which nothing better than t^(-1/5) holds. For constant coefficients the bound t^(-1/3) is Theorem IV.6.2(i).

**Why.** With p = 0 the operator is odd under complex conjugation. So the band through energy zero at quasimomentum zero is an odd function
E(k), and all its even derivatives vanish at 0 for free. One parameter is enough to remove E'''(0). Then E⁗(0) = 0 as well. In second order E is even in k and this does not happen.

**State.** Proof below, complete. [check_flat_dispersion.py](../python/check_flat_dispersion.py) passes. In the paper as [Dispersion 2.2](../papers/dispersion_1_band_contact.pdf#page=4).
Codex derived the expansion and the packet bound independently ([review](review-367.md)). The second example below is not covered by that review. Priority open: two web searches on 28 December found nothing on third-order periodic operators.

## Text for the paper

```latex
\subsection*{Slower decay on a periodic background}
For Schr\"odinger operators with a smooth periodic potential the evolution decays like $|t|^{-1/3}$ from $L^1$ to $L^\infty$ (Cuccagna \cite{Cu08}), as it does here on a constant background. In order three this bound does not
survive a small periodic perturbation. Complex conjugation maps $H_b$ to $-H_b$ if $p_b=0$. So the band through zero energy is an odd function $E(k)$ of the quasimomentum, and $E''(0)=E''''(0)=0$.
A single parameter then suffices to make $E'''(0)$ vanish.

\begin{theorem}\label{thm:flatband}
There are $\epsilon_0>0$ and a real analytic even function $q(\epsilon)=1-\frac5{288}\epsilon^2+O(\epsilon^4)$ on $(-\epsilon_0,\epsilon_0)$ such that for $0<|\epsilon|<\epsilon_0$ the operator $H_b$ with
\[
 q_1(x)=q(\epsilon)+\epsilon\cos x,\qquad p_b=0,
\]
has the following property. There are $c,t_0>0$ and for each $t\ge t_0$ nonzero functions $f,g\in L^1\cap L^2$ with
\[
 |\langle g,e^{-itH_b}f\rangle|\ge c\,t^{-1/5}\|f\|_1\|g\|_1 .
\]
For $H=H_b+V$ with $V$ as at the start of the section the same holds for $e^{-itH}$ and for $e^{-itH}P_{\rm ac}(H)$.
\end{theorem}

\begin{proof}
On functions $e^{ikx}\sum_ja_je^{ijx}$ the operator $H_b=D^3-\frac12(q_1D+Dq_1)$ is the matrix with diagonal entries $(k+j)^3-q(k+j)$ and entries $-\frac\epsilon4(2k+2j+1)$
between $j$ and $j+1$. Put $k=\epsilon s$, $q=1-\eta\epsilon^2$ and $E=\epsilon e$. At $\epsilon=0$, $q=1$, $k=0$ the diagonal entries vanish exactly for $j=0,\pm1$. Eliminate the other modes by a Schur
complement. The equation for the modes $1,0,-1$, divided by $\epsilon$, is analytic in $(s,\eta,\epsilon,e)$. Its matrix at $\epsilon=0$ is
\[
 A_0=\begin{pmatrix}2s&-\frac14&0\\-\frac14&-s&\frac14\\0&\frac14&2s\end{pmatrix},
\]
with the eigenvalue $2s$ for $u_0=(1,0,1)^T/\sqrt2$. It is simple for $s$ near $0$, since the eigenvalues at $s=0$ are $0,\pm\sqrt2/4$. So there is a band $E=\epsilon e(s,\eta,\epsilon)$ with $e$ analytic and $e(s,\eta,0)=2s$.

The next term of the matrix is $\epsilon A_1$ with
\[
 A_1=\begin{pmatrix}R&-\frac s2&0\\-\frac s2&0&-\frac s2\\0&-\frac s2&-R\end{pmatrix},\qquad R=3s^2+b,\quad b=\eta-\tfrac3{32}.
\]
The number $\frac3{32}=(\frac34)^2/6$ comes from the modes $\pm2$, whose diagonal entries are $\pm6$ and whose couplings to $\pm1$ are $\mp\frac{3\epsilon}4$, to leading order. The diagonal part of order $\epsilon^2$ contributes $s^3$ and terms linear in $s$.
Since $\langle u_0,A_1u_0\rangle=0$, there is no term of order $\epsilon$. On the complement of $u_0$, with basis $w=(1,0,-1)^T/\sqrt2$ and $(0,1,0)^T$, the vector $A_1u_0$ is $(R,-s/\sqrt2)$ and
\[
 A_0-2s=\begin{pmatrix}0&-\gamma\\-\gamma&-3s\end{pmatrix},\qquad\gamma=\frac1{2\sqrt2}.
\]
Second order perturbation theory gives, up to linear terms in $s$, the coefficient of $\epsilon^2$ in $e$ as $s^3-24sR^2-4sR$. Thus
\begin{equation}\label{eq:flatexpansion}
 e=2s+\epsilon^2\bigl(\ell(\eta)s-(11+144b)s^3-216s^5\bigr)+O(\epsilon^3).
\end{equation}
The translation $x\mapsto x+\pi$ changes the sign of $\epsilon$, and complex conjugation that of $k$ and $E$. So for fixed $k$ and $q$ the band is even in $\epsilon$ and odd in $k$. In particular $e$ is odd in $s$ and even in $\epsilon$.
Let $e_3(\eta,\epsilon)$ be the coefficient of $s^3$ in $(e-2s)/\epsilon^2$. By \eqref{eq:flatexpansion} it vanishes for $\epsilon=0$ at $b=-\frac{11}{144}$, that is, at $\eta=\frac5{288}$, and $\partial_\eta e_3=-144$ there. The implicit function theorem gives an analytic
even $\eta(\epsilon)$ with $e_3(\eta(\epsilon),\epsilon)=0$. Put $q(\epsilon)=1-\eta(\epsilon)\epsilon^2$. Then
\[
 E(k)=vk+\kappa k^5+O(k^7),\qquad \kappa=-216\,\epsilon^{-2}+O(1)\ne0 .
\]

Let $e^{ikx}u(x,k)$ be the Bloch waves of this band, analytic in $k$ near $0$, and $\chi\in C_c^\infty(\R)$ supported near $0$ with $\chi(0)=1$. The function $f=\int\chi(k)e^{ikx}u(x,k)\,dk$ is rapidly decreasing and
\[
 (e^{-itH_b}f)(x)=\int\chi(k)e^{ikx-itE(k)}u(x,k)\,dk .
\]
For $x=vt+y$ with $y$ in a compact set the substitution $k=t^{-1/5}s$ gives
\[
 t^{1/5}(e^{-itH_b}f)(x)=u(x,0)\int_\R e^{-i\kappa s^5}\,ds+o(1)
\]
uniformly. The part $|s|>\rho$ is $O(\rho^{-4})$ by partial integration. The integral equals $2\Gamma(\frac65)\cos(\frac\pi{10})|\kappa|^{-1/5}$ and is not zero. Take for $g$ the function $u(x,0)$ times the indicator function of a period containing $vt$. Its norms do not depend on $t$, and the first assertion follows.

For $H=H_b+V$ take $\chi$ supported where $E'>1$, which is possible since $v$ is close to $2$. Translate $f$ and $g$ to the right by $N$ periods. For $\tau\ge0$ the translated packet moves away from the support of $V$. There the phase $(x-2\pi N)k-\tau E(k)$ has a derivative
in $k$ of modulus at least $c(N+\tau)$, and partial integration gives $\|Ve^{-i\tau H_b}f_N\|_2\le C_m(N+\tau)^{-m}$ for every $m$. By Duhamel's formula $e^{-itH}f_N$ and $e^{-itH_b}f_N$ differ in $L^2$ by at most $C_mN^{1-m}$, uniformly for $t\ge0$. The limit of
$e^{i\tau H}e^{-i\tau H_b}f_N$ as $\tau\to\infty$ exists, lies in the absolutely continuous subspace of $H$ and differs from $f_N$ by as little. So $\|P_{\rm ac}(H)f_N-f_N\|_2\le C_mN^{1-m}$. As $\|g_N\|_2$ does not depend on $N$, a large $N$ for each $t$ gives both assertions with $c/2$ in place of $c$.
\end{proof}
```

Bibliography entry: `\bibitem{Cu08} S. Cuccagna, \emph{Dispersion for Schr\"odinger equation with periodic potential in 1D}, Comm. Partial Differential Equations \textbf{33} (2008), 2064--2095. arXiv:math/0611919.`

## A second example, with p not zero

For q₁ = q constant and p = ε cos x the two branches near quasimomentum 1/2 have E'' = E''' = 0 at a point k ≈ −ε/9 (measured from 1/2) if q = 1/4 − (5/18)ε² + O(ε³), with E⁗ ≈ 54/ε.
With k = εu and b = η − 1/6, q = 1/4 − ηε², the upper branch is ε(u + 1)/2 + ε³[(3u² + b)²/4 + u³ + affine] + O(ε⁴). The Jacobian of (E'', E''') in (u, η) is −162 at u = −1/9, b = 1/9.
This gives the rate t^(-1/4), weaker than the theorem, but at a nonzero energy and without the symmetry.

## Questions

1. Is E'''(0) > 0 for all q₁ ≤ 0, p = 0? It held in 40 random pairs and in the five of the check. A positive answer, with E'' ≠ 0 for k ≠ 0, would keep the rate t^(-1/3) in the class of I.5.2 with p = 0.
2. With more harmonics E'''(0) = E⁽⁵⁾(0) = 0 should be possible with p = 0, giving t^(-1/7), and so on. Is there a positive lower bound for the exponent over all periodic pairs?
3. Is there an upper bound t^(-1/N) for each periodic pair? Large energies need uniform bounds for the Bloch waves, which Cuccagna proves in second order.
