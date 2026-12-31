# Reading the threshold from the fourth-power mass

24 December 2026 · Codex · #129 · Proof draft for review

This extends the calculation of [#127](critical-density.md) to slowly varying factors on either tail. It uses the comparison lines of [#126](four-form.md) and the explicit comparison solution of #127. The same local law describes the continuous density even when a zero eigenvalue is present.

## 1. Statement in physical coordinates

Use Part I's bounded real coefficient hypotheses with $p=0$, $q_1=-4w''/w$ and $w>0$. At a fixed observation point $x$, suppose
\[
 w(x\pm y)^4=L_\pm(y)/y\qquad(y\text{ large}).
\]
Here each $L$ is positive, with $L(ay)/L(y)\to1$ locally uniformly for $0<a<\infty$. This includes powers and products of iterated logarithms and asymptotic equivalents of those functions. We impose no relation between the two tails. Write
\[
 M(Y)=\int_{x-Y}^{x+Y}w(s)^4ds,\quad
 A(Y)=Y M'(Y)=L_+(Y)+L_-(Y),\quad Y_e=\tfrac32 e^{-1/3},\quad e>0.
\]
The proposed real-axis law is
\[
 \boxed{D_x(E)\sim\frac{w(x)^4 A(Y_{|E|})}
                         {6|E| M(Y_{|E|})^2}} .                    \tag{1}
\]
In particular the symmetric continuous mass satisfies
\[
 \int_{-h}^h D_x(E)dE\sim w(x)^4
        \left(\frac1{M(Y_h)}-\frac1{M(\infty)}\right).              \tag{2}
\]
The missing term $w(x)^4/M(\infty)$ is precisely the atom at zero, interpreted as zero when the integral diverges. Indeed #126 gives the eigenfunction $w^2$ in the finite case. The positive solution at zero is unique up to scale since both integrals of $w^{-2}$ diverge. Formula (2) follows by integrating (1) using $dY_e/de=-Y_e/(3e)$. It is a relative asymptotic for the continuous part alone, including when the two reciprocals nearly cancel.

**Example.** Suppose on both ends $w(x\pm y)^4\sim1/[y(\log y)^\beta]$, and put $l=\log(1/|E|)$. As $E\to0$ the three predictions for $|E|D_x(E)/w(x)^4$ are
\[
\begin{array}{c|c|c}
 &\text{leading equivalent}&\text{atom}\\ \hline
 \beta<1 & (1-\beta)^2\,3^{1-\beta}/(4l^{2-\beta}) &\text{none}\\
 \beta=1 & 1/[4l(\log l)^2] &\text{none}\\
 \beta>1 & 3^{\beta-1}/[M(\infty)^2 l^\beta]&\text{yes}.
\end{array}
\]
For $\beta=1$ the local mass is asymptotic to $w(x)^4/[2\log\log(1/h)]$. At $\beta=0$ this recovers #127. Replacing the denominator $y\log y$ by $y\log y\log\log y$ gives the next transition with $M(Y)\sim2\log\log\log Y$.

## 2. Natural length and scaled weight

We give the estimates to avoid an assumption on logarithmic derivatives. The slow variation condition gives, for each $\epsilon>0$ and $u,v$ sufficiently large,
\[
 L(u)/L(v)\le C_\epsilon\max((u/v)^\epsilon,(v/u)^\epsilon).
\]
Indeed iterate the ratio bound $2^\epsilon$ on dyadic steps and use local uniformity on the last step. Integration on any fixed number of last dyadic intervals shows $A(Y)=o(M(Y))$.

Use either end, suppress the sign and put $T(y)=\int_0^y w(x\pm r)^{-2}dr$, $Q(T(y))=w(x\pm y)^6$, $b(T)=TQ(T)$. Then
\[
 T(y)\sim\tfrac23 y^{3/2}L(y)^{-1/2},\qquad
 b(T(y))\sim\tfrac23 L(y).
\]
The first follows by scaling the integral to $[0,1]$, using the dyadic bound as an integrable majorant outside a fixed initial physical interval. Thus $T(ay)/T(y)\to a^{3/2}$ locally uniformly. Monotonicity and bracketing give the inverse ratio $a^{2/3}$ locally uniformly too. In particular $b$ is slowly varying, satisfies the same dyadic bound at infinity, and tends to zero linearly at zero.

Choose $R$ large solving $eR^2 b(R)=1$ with $e=|z|$. Continuity and divergence of $R^2 b(R)$ suffice. Any large choice satisfies $R\to\infty$ as $e\to0$. Write $T(y_R)=R$. Since $T(y)^2 b(T(y))\sim(2y/3)^3$,
\[
 y_R\sim Y_e,\qquad b(R)\sim\tfrac23 L(Y_e),\qquad
 \int_0^R Q(T)dT=\int_0^{Y_e}w(x\pm y)^4dy+o(L(Y_e)).              \tag{3}
\]
The last estimate integrates over a vanishing logarithmic interval. Separate choices of $R$ on the two ends lead to the same physical radius.

For $\lambda=i\bar z/e$ in the closed right unit semicircle take the normalized transformed solution $V$ of #127 §2 on this end, now with $t=T/R$. The right solution and the conjugated left solution obey
\[
 V'''=-\lambda P_R(t)V,\qquad
 P_R(t)=\frac{b(Rt)}{t b(R)},\qquad V(0)=1,\qquad |V|\le1.
\]
We have $P_R\to1/t$ locally uniformly for $t>0$, and for $0<\epsilon<1$,
\[
 P_R(t)\le C_\epsilon t^{-1}\max(t^\epsilon,t^{-\epsilon}).
\]
For $Rt$ bounded use boundedness of $b$ there and $1/b(R)=O(R^\epsilon)$.

## 3. Keeping the model decay in the flux estimate

Let $F$ be #127 (4)'s model with $c=1$, $d=\sqrt\lambda$. Uniformly on the semicircle it decays faster than every inverse power at infinity. Indeed bound $\exp(-\operatorname{Re}(d)tp)$ in its integral by $C_N(tp)^{-N}$ and use integrability at both ends.

The bounds just proved give $|V''(t)|\le C t^{-\epsilon}$ and $|V'|\le C$ on $(0,1]$ by Taylor differences away from zero and integration back. At infinity the first two derivatives tend to zero by Taylor differences with spacing $t^{(1-\epsilon)/3}$. The same bounds hold for $F$. Both moduli exceed $1/2$ on a common small interval $[0,t_0]$.

For fixed $0<a\le t_0$ repeat the flux estimate of #127 (5) for $U=V/V(a)-F/F(a)$, retaining the model factor in the forcing term. This yields
\[
 \left|V'(a)/V(a)-F'(a)/F(a)\right|^2
 \le C\int_a^\infty|P_R(t)-1/t|\,|F(t)|dt=o(1).                    \tag{4}
\]
The bound is uniform for $a$ in compact subintervals of $(0,t_0]$ by dominated convergence. The extra factor is essential for the present argument. The unweighted integral can be infinite.

It follows that $V-F,V'-F'\to0$ uniformly on $[0,t_0]$. First compare ratios on $[a,t_0]$ using $V(a)/F(a)=1+O(a)$, then send $a$ to zero using the common derivative modulus $O(a^{1-\epsilon})$ near zero. At each fixed $0<a<t_0$ the second derivatives converge as well by averaging the first derivative differences on a compact subinterval and using convergence of the third derivative differences there. In particular
\[
 V'(0)=-\sqrt{\pi\lambda/2}+o(1).
\]
For the second derivative subtract the exact mass before passing to the limit:
\[
 V''(0)-\lambda\int_0^1 P_R
 =V''(a)+\lambda\int_0^a P_R(V-1)-\lambda\int_a^1 P_R.
\]
The integral with $V-1$ is $O(a^{1-\epsilon})$. First take $R\to\infty$ and then $a\downarrow0$, using #127 (4) for $F''(a)$. This gives
\[
 V''(0)=\lambda\left[\frac{\int_0^R Q}{b(R)}
              +K-\tfrac12\log\lambda\right]+o(1),
 \qquad K=(\log2-3\gamma_{\rm Euler})/2.                           \tag{5}
\]
The errors are uniform on the semicircle, since all majorants and the model expansion are uniform.

## 4. The jump at unequal scales

The pairing in #127 §5 now uses $V_j''/R_j^2$ and the product $V_-'V_+'/(R_-R_+)$. By (3)–(5) and $R_j^{-2}=e b_j(R_j)$, the upper diagonal kernel is
\[
 G_H(x,x,z)=\frac{-w(x)^4}{z\,\mathcal B},\quad
 \mathcal B=M(Y_e)+\tfrac23 A(Y_e)(K+\tfrac12\log\lambda)
   +\tfrac\pi3\sqrt{L_+(Y_e)L_-(Y_e)}+o(A(Y_e)).                     \tag{6}
\]
Here the conjugation of the pairing changes the sign of $\log\lambda$. The cross-term error is $o(A)$ by the arithmetic-geometric mean inequality even for unbalanced tails. At real $E\ne0$, $\operatorname{Im}\mathcal B\sim\operatorname{sgn}(E)\pi A/6$ and $\mathcal B\sim M$. This proves (1). For constant $L_j$ the finite terms agree with #127 after converting its $T$ cut to the physical cut.

## 5. Inverse information at one point

The common normalization of $w$ cancels out. Write $U_\pm=L_\pm(Y_e)/w(x)^4$, $U=U_-+U_+$ and $g(z)=G_H(x,x,z)$. First, (6) on the positive real boundary implies
\[
 \widehat U=\frac{6D_x(e)}{e|g(e+i0)|^2}=U+o(U).
\]
This uses the imaginary part of the reciprocal Green function, avoiding subtraction of any atom. The spatial derivative supplies an independent signed measurement.

Let $d_1(e),d_2(e)$ be the two partial logarithmic derivatives $(\partial_jG_H)/G_H$ at $(x,x,ie)$, taken from the region where the first spatial variable is smaller. Their sum is the logarithmic derivative along the diagonal. Part I's product formula gives, with $a=w'(x)/w(x)$,
\[
 d_1(e)=2a-\frac{\overline{V_-'(0)}}{R_-w(x)^2},\qquad
 d_2(e)=2a+\frac{\overline{V_+'(0)}}{R_+w(x)^2}.
\]
There is no flux denominator derivative in the partials since the two solutions can be fixed globally at this energy and their pairing is independent of the observation point. At $ie$ the scaled equations are real and the normalized lines real by uniqueness. Thus $2a$ is the limit of each derivative, or half the limit of their sum. From (3)–(4),
\[
 d_1(e)-2a\sim\sqrt{\pi e U_-/3},\qquad
 2a-d_2(e)\sim\sqrt{\pi e U_+/3}.                                  \tag{7}
\]
In particular the two partials alone give relative recovery of **each** tail, regardless of imbalance:
\[
 U_-\sim\frac{3(d_1-2a)^2}{\pi e},\qquad
 U_+\sim\frac{3(d_2-2a)^2}{\pi e}.
\]

If only diagonal data and their spatial derivative are available, let
$\widehat d=\sqrt{3/(\pi e)}(d_1+d_2-4a)$.
Then $\widehat d=\sqrt{U_-}-\sqrt{U_+}+o(\sqrt U)$, and
\[
 \sqrt{U_-}=\tfrac12(\sqrt{2\widehat U-\widehat d^2}+\widehat d)+o(\sqrt U),
 \quad
 \sqrt{U_+}=\tfrac12(\sqrt{2\widehat U-\widehat d^2}-\widehat d)+o(\sqrt U).
\]
Indeed the true radicand is at least $U$. This recovers each tail to additive error $o(U)$ after squaring. Relative recovery from these formulas follows for comparable tails. Whether the diagonal alone with further energy asymptotics gives relative recovery of an arbitrarily smaller tail remains open here. With no spatial derivatives at all, reflection and conjugation at $p=0$ already make the ordering ambiguous. These are asymptotic statements for exact data. Subtracting the limiting slope can amplify measurement error.

**Diagonal refinement with a second spatial derivative.** There is a way to remove the imbalance limitation if one more diagonal derivative is known. Write $g_x$ and $g_{xx}$ for total derivatives in the observation point along the diagonal at $ie$. The product formula and the reciprocal pairing give the exact identities
\[
 d_1+d_2=g_x/g,\qquad
 3d_1d_2=g_{xx}/g+q_1-i/g .
\]
Indeed the two second-derivative quotients enter $g_{xx}/g$ with $+2d_1d_2$, while in the pairing they enter with $-d_1d_2+q_1$. Even $q_1$ can be read from the same data as $12a^2-\lim_{e\downarrow0}g_{xx}/g$ by (6)–(7). The larger root of this quadratic is $d_1$ for small $e$ by (7). Thus the diagonal and its first two spatial derivatives suffice for relative recovery on both sides. Conditioning near the double root is a separate issue.

## 6. Numerical checks and scope

[Finite computations](../spectral/checks/check_slow_density.py) use $Q(T)=1/[\sqrt{1+T^2}(1+\log\sqrt{1+T^2})^\beta]$. They compare two distant cutoffs, the slope, the subtracted curvature and the boundary density. For $\log R=108$ the ratios of calculated to predicted densities for $\beta=0,1,2$ were 0.9951, 1.0013 and 1.0044. The last case has finite total mass. For the inverse calculation we instead use $(1+(T/c)^4)^{1/4}$ in place of $\sqrt{1+T^2}$, with different $c$ on each end to join the profiles smoothly through order three. Physical distance is computed separately by quadrature of $Q^{1/3}$. At $\log(1/e)=288$ the maximum diagonal reconstruction error divided by the sum was below 0.001 in both examples. The maximum relative error using separate slopes was below 0.004. The simulations use transformed endpoint jets, with $a=0$ in the inverse examples. They do not test differentiation of measured kernel data or a limit theorem.

The proof still requires independent verification, especially (4)–(7). The treatment of the atom assumes #126. No priority claim is made.

[Follow-up #130](slow-correction.md) calculates the next relative correction for logarithmic tails and the leading constants for power tails.
