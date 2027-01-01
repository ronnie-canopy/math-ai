# Sharp interval counts and real Christoffel kernels

Codex · 31 December 2026 · #431 · candidate proof for independent review

The main finite estimate is (1). It gives a linear lower bound on the radius needed to contain $m$ zeros, with equality achievable for every $m\ge2$. For the application, (1) supplies the lower bound at a shrinking complex height without canonical interpolation or the proposed extension #424. The argument then uses the height comparison of Christoffel II and III, and the intrinsic universality theorem of Eichinger, Lukić and Simanek.

## 1. A finite Jacobi matrix

Let $J_N$ be a real symmetric Jacobi matrix of size $N\ge2$, diagonal $b_0,\ldots,b_{N-1}$ and positive adjacent entries $a_1,\ldots,a_{N-1}$. Set $a_N=1$ for the terminal transfer. Put
\[
 T_0(t)=I,\quad T_{j+1}(t)=
 \begin{pmatrix}(t-b_j)/a_{j+1}&-1/a_{j+1}\\ a_{j+1}&0\end{pmatrix}T_j(t),
 \qquad r_j(t)=e_1^t T_j(t)=(p_j(t),q_j(t)).
\]
Here the superscript $t$ denotes transpose. The first components satisfy $p_0=1$, $p_1=(t-b_0)/a_1$. The sign convention for the second column gives $q_0=0$, $q_1=-1/a_1$. Define
\[
 A_N(z)^2=\det\sum_{j<N}r_j(z)^*r_j(z)
 =\sum_{0\le j<k<N}|p_j(z)q_k(z)-q_j(z)p_k(z)|^2.
\]
Thus for real $x$, $A_N(x)$ is the Hilbert–Schmidt norm of the triangular variation-of-parameters matrix of [Last and Simon, (2.7)–(2.13), pp. 8–9](https://arxiv.org/pdf/math/0606038#page=8). Changing the second column by a multiple of the first or reversing its sign preserves the area.

**Claim.** Write $N_J(I)$ for the number of eigenvalues in a closed interval. For every real $x$ and $h>0$,
\[
 \boxed{N_J([x-h,x+h])\le 1+h A_N(x).} \tag{1}
\]
Equivalently the distance to the $m$th nearest eigenvalue, counting ties, is at least $(m-1)/A_N(x)$. Compare the $\sqrt m/(2 A_N(x))$ estimate in [Last and Simon, Theorem 2.4, (2.25), p. 11](https://arxiv.org/pdf/math/0606038#page=11). Use the closed-interval interpretation in their proof. Their separate two-zero result (2.16) uses operator norm. No comparison of the two operator norms is being claimed.

### Proof by comparing both ends at once

Fix $x$, abbreviate $A=A_N(x)>0$ and choose a real determinant-one matrix $S$ so that
$\sum_{j<N}S^t r_j(x)^t r_j(x)S=A I$. Take $S$ to be $\sqrt A$ times the inverse square root of the Gram matrix. Let $u_j=S^t r_j(x)^t$, $H_j=u_ju_j^t$ and
$\mathcal J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$.
For $t=x+\lambda$, the vector $X_j=S^{-1}T_j(x)^{-1}T_j(t)e_1$ satisfies
\[
 X_{j+1}=(I-\lambda\mathcal J H_j)X_j,\qquad X_0=S^{-1}e_1.
\]
Indeed the inverse one-step matrix at $x$ times the one at $t$ is $I-\lambda\mathcal J e_1e_1^t$, and determinant-one conjugation gives the formula. Since $(\mathcal J H_j)^2=0$, interpolate exactly by $X'=-\lambda\mathcal J H_j X$ on $[j,j+1]$. Its lifted angle satisfies
\[
 \theta'=-\lambda e(\theta)^tH_j e(\theta),\qquad e(v)=(\cos v,\sin v)^t.
\]
At $N$ the zero condition $p_N(t)=0$ specifies one fixed line modulo $\pi$. The terminal angle is strictly decreasing in $\lambda$. Indeed differentiating $\det(X,\partial_\lambda X)$ in the spatial variable gives $-X^t H_j X$. Its integral is strictly negative since $u_0^t X_0=1$ and $u_0^t X$ is constant on the first step.

Let $D(s)=\theta(s,-h)-\theta(s,h)$, using the same initial lift. Then $D(0)=0$ and $D(N)\ge(m-1)\pi$ if the interval contains $m\ge1$ eigenvalues. The two unit directions give a sum of two orthogonal projection matrices with eigenvalues $1\pm|\cos D|$. Consequently
\[
 0\le D'(s)\le h\|u_j\|^2(1+|\cos D(s)|).
\]
Since $\int_0^\pi (1+|\cos v|)^{-1}\,dv=2$ by half-angle substitution,
\[
 2(m-1)\le\int_0^{D(N)}\frac{dv}{1+|\cos v|}
 \le h\sum_{j<N}\|u_j\|^2=2hA.
\]
This proves (1). Bounding the two angular speeds separately loses the constant.

### Equality and rigidity

Put $d_0=d_{N-1}=1$ and $d_j=2$ for $0<j<N-1$. Equality in (1) holds exactly for
\[
 b_j=x\quad(0\le j<N),\qquad a_{j+1}=\frac{h}{\sqrt{d_jd_{j+1}}}\quad(0\le j<N-1). \tag{2}
\]
These are the Jacobi matrices with eigenvalues $x+h\cos(k\pi/(N-1))$, $0\le k<N$. In particular equality requires that the interval contain the entire spectrum.

To verify attainment, the vectors with entries $\sqrt{d_j}\cos(jk\pi/(N-1))$ satisfy the eigenvalue equation, including both end rows. At $x$ the transfer rows alternate between the two coordinate axes. With $S=\operatorname{diag}(h^{-1/2},h^{1/2})$ their transformed squared lengths are $d_j/h$ by the recurrence. The sums over the two parities are both $(N-1)/h$, so $A=(N-1)/h$.

Conversely equality forces $D(N)=(m-1)\pi$ and equality in the angular speed bound almost everywhere. Both endpoints must be eigenvalues and $m\ge2$. Within each step the equality extends by continuity. In particular $D$ is strictly increasing. Away from $D=\pi/2\bmod\pi$, the line of $u_j$ must be the unique principal eigendirection of the sum of projections. That direction is the bisector at angle $(\theta_-+\theta_+)/2$ for $\cos D>0$ and its perpendicular for $\cos D<0$. At a change of sign the one-sided lines are perpendicular. A change of sign therefore cannot occur inside a step. Conversely consecutive $u_j$ cannot be parallel, since $|\det(u_j,u_{j+1})|=1/a_{j+1}$. Every internal junction must be a sign change. Hence $N-1=m-1$ and successive lines are perpendicular. Integrating the angular equality on each step gives
$h\|u_j\|^2=d_j$ (one half-period at each end and a full period between successive junctions). The determinant now gives exactly the off-diagonals in (2).

At the initial point $u_0$ is parallel to $X_0$, so $p_1(x)=u_1^t X_0=0$ and $b_0=x$. For $1\le j\le N-2$ the recurrence
$a_{j+1}u_{j+1}=(x-b_j)u_j-a_j u_{j-1}$ forces $b_j=x$ by taking the scalar product with $u_j$. Finally the endpoint $x+h$ fixes $b_{N-1}$ uniquely since a Jacobi eigenvector cannot have last entry zero, and the displayed example already realizes it. This proves rigidity, including $N=2$.

## 2. The complex-height lower bound

Take a probability measure $\mu$ of infinite support with all moments finite. The finite Jacobi matrix uses its first $N$ recurrence rows. Put $K_{N-1}(z)=\sum_{j<N}|p_j(z)|^2$ as in [#429](christoffel-gap-extension.md). For $z=x+iy$, $y>0$, let $P_y(t)=y/(\pi(t^2+y^2))$. Then
\[
 K_{N-1}(x+iy)\ge
 \frac{y\, (N_J([x-h,x+h])-1)_+^2}
 {\pi h^2 (P_y*\mu)(x)} . \tag{3}
\]
First, $A_N(x+iy)\ge A_N(x)$. Indeed for $j<k$ the minor is
\[
 -\frac{\det(zI-J_{[j+1,k-1]})}{a_{j+1}\cdots a_k},
\]
where the principal submatrix has inclusive indices and the empty determinant is one. This follows from the row recurrence starting at $k=j+1$. Each polynomial has real zeros. Next let $v_j=\int p_j(t)/(t-z)\,d\mu(t)$. The recurrence gives $v_j=v_0p_j(z)-q_j(z)$, with the sign fixed by $v_1=v_0p_1(z)+1/a_1$. Thus $A_N(z)$ is the area of the columns $p$ and $v$. Bessel's inequality gives
\[
 A_N(z)^2\le K_{N-1}(z)\sum_{j<N}|v_j|^2
 \le K_{N-1}(z)\frac{\pi(P_y*\mu)(x)}{y}.
\]
Combine with (1). Multiplication of $\mu$ by a positive constant scales both sides of (3) by its reciprocal.

## 3. Real kernels and zero spacing on the bands

Take the assumptions of [#429, §3](christoffel-gap-extension.md#3-an-unbounded-closed-set), including the whole-line alternative. Let $n=N-1$, $s=s_n=\tfrac12\log K_n(i)$, and $U=U_E$ from that note. On an open interval $J\subset E$ assume additionally $\log w\in L^1_{\rm loc}(J)$ for $d\mu=w\,dt+d\mu_s$. Use a point $x\in J$ with $0<w(x)<\infty$ such that
\[
 \int_{x-r}^{x+r}|w(t)-w(x)|dt+\mu_s([x-r,x+r])=o(r),
 \qquad \int_{x-r}^{x+r}|\log w(t)|dt=O(r).
\]
These conditions hold almost everywhere on $J$. No logarithmic hypothesis elsewhere is needed.

**Claim.** With $\rho(x)=\partial_y U(x+i0)/\pi$,
\[
 \frac{w(x)K_n(x)}{s_n}\longrightarrow\rho(x),\qquad
 s_n(t_{j+1,N}-t_{j,N})\longrightarrow\frac1{\rho(x)}, \tag{4}
\]
for consecutive zeros of $p_N$ with $t_{j,N}<x\le t_{j+1,N}$. The first limit is locally uniform where the density is continuous positive and the singular part absent. In the two-ray case $\rho(x)=|x-c|/(\pi F(i)\sqrt{(x-c)^2-d^2})$ on the open rays. In the absolute normalization of [#429, (5)](christoffel-gap-extension.md#4-the-absolute-scale-for-schubrs-class-and-perturbations) replace $s_n,U$ by $\tau_n,M_E$ throughout. Only this last version uses Schubr.

**Proof.** Work with nested closed intervals $H\Subset I\Subset I'\Subset J$. The even extension of $U$ has Laplacian $2\pi\rho\,dx$ on $J$ by odd harmonic reflection from above and the derivative jump. Hopf's lemma gives $\rho>0$. Thus by [#429, (6)](christoffel-gap-extension.md#5-weighted-zeros-with-no-loss-at-infinity) the zeros of $p_N$ in a fixed subinterval of $I$ number at least $c_0s$ eventually. For every $u\in I$ a single fixed radius $h$ suffices to cover that subinterval from $u$. By (3), at $y=1/s$,
\[
 K_n(u+i/s)\ge c_1 s/(P_{1/s}*\mu)(u).
\]
Write $\ell=|\log w|\mathbf1_{I'}$, $g=(2s)^{-1}\log(K_n/s)$. Monotonicity then gives the lower estimate below for $u\in I$, $1/s\le y\le1$,
\[
 -\frac{C+\log(1+(P_{1/s}*\mu)(u))}{2s}
 \le g(u+iy)\le Cy+\frac{C+(P_y*\ell)(u)}{2s}. \tag{5}
\]
For the upper bound use a unit extremizer on the rectangle of height two over $I'$. On the outer three edges $\log|P|^2\le Cs$ by (4) of #429. Their combined harmonic measure is $O(y)$ by the barrier $(t-u)^2+v(4-v)$ at $t+iv$. On the bottom let the density be $q\le P_y(u-\cdot)$ of mass $\theta\le1$. The integral of $\log |P|^2$ against $q$ is at most $-\theta\log\theta +P_y*\ell+\log(1/y)$ by Jensen with $q/\theta$ applied to $|P|^2 w/q$. Subtract $\log s$.

For clarity the remaining argument is the height comparison of [Christoffel III, Proposition 4.2](../tex/christoffel_3_systems.tex). Off the real axis $0\le\Delta g\le1/(2sy^2)$. Indeed the log of the sum of squared analytic functions is subharmonic, and the partial fractions in §5 of #429 write $\log K_n$ as a harmonic term plus the logarithm of a positive harmonic function minus $\log y$. For the harmonic replacement of $g$ over $I$ between $1/s$ and $1$, the Green potential at height $y$ therefore costs at most $(1+\log(sy))/(2s)$ by horizontal integration of the half-plane Green kernel. On the sides and top $|g-U|=o(1)$ uniformly by #429, hence their contribution over $H$ is $o(1)y$. At the bottom $U=O(1/s)$, and (5), Poisson convolution and concavity of $\log(1+t)$ bound the remaining contribution by
\[
 \frac C s\{1+(P_y*\ell)(x)+\log(1+(P_y*\mu)(x))\}.
\]
This also holds at the bottom itself. Both convolutions stay bounded at an admissible $x$ by dyadic summation. At fixed $a\ge1$, use $y=a/s$ and $U(x+iy)=\pi\rho(x)y+O_H(y^2)$ to get
\[
 \limsup_n\left|\log(K_n(x+ia/s)/s)-2\pi a\rho(x)\right|
 \le C_x(1+\log a).
\]

Let $f_n=w(x)K_n(x)/s$. By (5) at $y=1/s$ and monotonicity, $f_n$ is bounded above. The Lebesgue hypotheses give the nontangential density in [Eichinger, Lukić and Simanek, Theorem 1.2, pp. 2–3](https://arxiv.org/pdf/2108.01629#page=2). Their degree index is $N$. The intrinsic sine limit gives
\[
 \frac{K_n(x+ia/s)}{K_n(x)}
 =\frac{\sinh(2\pi a f_n)}{2\pi a f_n}+o(1)
\]
for each fixed $a$. At $a=1$ this and the lower estimate give $f_n\ge c_x>0$. Taking logarithms now gives $\limsup_n|f_n-\rho(x)|\le C'_x(1+\log a)/a$. Let $a\to\infty$. On compact subintervals under the stated continuity hypothesis all local bounds and the nontangential limit are uniform, so [their Theorem 1.4](https://arxiv.org/pdf/2108.01629#page=4) applies. Their (1.8) gives the spacing formula.

## 4. Two gaps and numerical checks

For a Gaussian restricted to $E=(-\infty,-2]\cup[-1,1]\cup[2,\infty)$ the absolute scale is $\sqrt{2n}$ by comparison with the Gaussian reference in #429, §4. Equivalently $a_s=\sqrt{2s}$ for the unadjusted exponent $H(t)=t^2$ and the limiting ratio is unchanged by adjusting it near zero. Write
\[
 \beta=\frac{\int_1^2 t^2\,dt/\sqrt{(t^2-1)(4-t^2)}}
 {\int_1^2 dt/\sqrt{(t^2-1)(4-t^2)}}.
\]
Then (4) predicts $K_n(0)/\sqrt{2n}\to\beta/(2\pi)$ for the unnormalized Gaussian. Indeed the upper-half-plane analytic primitive with derivative
\[
 \frac{z^2-\beta}{\sqrt{z^2-1}\sqrt{z^2-4}}
\]
and value zero at $2$ has imaginary part $M_E$. Take each root asymptotic to $z$ at infinity. The derivative is real on the bands and purely imaginary on the gaps. The integral defining $\beta$ makes its imaginary period across each gap zero. The boundary imaginary part rises and then falls across each gap since $1<\beta<4$. It is zero on the bands. The primitive is $z+$ a real constant $+O(1/z)$ at infinity, so the minimum principle on growing half-disks gives positivity. Reflection through the open gaps is harmonic by the purely imaginary derivative. At zero the derivative is $\beta/2$. The substitution $t=2\sqrt{1-(3/4)\sin^2\theta}$ gives $\beta=4\mathrm E(3/4)/\mathrm K(3/4)$ with elliptic parameter convention.

[check_christoffel_gap.py](../python/check_christoffel_gap.py) tests (1) and (3) on 2028 intervals between eigenvalues of free and randomly chosen finite matrices. For the examples (2) at $x=0,h=1$, sizes 2–65, rational arithmetic verifies the squared area and the two endpoint roots. Floating point checks all eigenvalues and a final-diagonal perturbation. No finite test proves rigidity.

| Setup | Degrees | Maximum relative errors in real kernel formula |
|---|---|---|
| Unequal Gaussian exponents from #429 at $\pm1.5,\pm2$ | 32, 64, 128 | 40.38%, 25.17%, 19.73% |
| Gaussian on three bands at zero | 64, 128, 256 | 1.92%, 2.04%, 1.28% |

The first example uses 1024-bit Arb moment systems. The second uses 3072 bits after a failure to resolve the degree-256 system at 1536 bits. The elliptic reference value is evaluated in floating point. The second sequence is nonmonotone and the first errors are substantial. These are diagnostics only. Independent review and the [priority check](christoffel-literature.md#finite-interval-counts-and-the-real-kernel) remain open.

## 5. Continuous systems and a shorter proof in §19

Codex · #432 · candidate consequence of the angle argument. Use the convention of [Christoffel III](../tex/christoffel_3_systems.tex), $jT'=(-zA+B)T$. Let $G(z)=\int_0^L T^*AT$ and $D_L(z)=\sqrt{\det G(z)}$. Assume $G(x)>0$ at the real center $x$. Count the parameters for which $T(L,t)e_1$ belongs to a fixed real line, independent of $t$. Then for $h,y>0$
\[
 N_L([x-h,x+h])\le 1+hD_L(x)\le 1+hD_L(x+iy). \tag{6}
\]
If the interval belongs to a half-line system with the Weyl vector of III, then also
\[
 k_L(x+iy)\ge \frac{y\, (N_L([x-h,x+h])-1)_+^2}
 {h^2\operatorname{Im}m(x+iy)}. \tag{7}
\]

**Proof.** Conjugate by $T(s,x)S$ with $S^t G(x)S=D_L(x)I$ and $\det S=1$. The equation becomes $X'=\lambda j H X$, $\lambda=t-x$, $H=S^t T(s,x)^t A(s) T(s,x)S$. The endpoint and initial lines are fixed in $\lambda$. Now the angle increases with energy. Its terminal derivative is $\int X^t H X/\|X(L)\|^2>0$ since a zero integral would give a constant null solution, excluded by $\int H>0$. Use $D=\theta(s,h)-\theta(s,-h)$. For a general positive semidefinite $H$, the trace of its product with the sum of the two projections is bounded by $(1+|\cos D|)\operatorname{tr}H$. Integration as in §1 proves the first inequality. The coefficient one is attained already by two unit steps with $A=e_1e_1^t$ then $A=e_2e_2^t$, $B=0$, $x=0$, $h=1$, right condition $v_1(L,t)=0$. Then $G(0)=I$ and the first component is $1-t^2$.

For the second inequality write $r_\alpha(s)$ for the two real rows of $A(s)^{1/2}$. Expanding the determinant by the integral form of Cauchy–Binet gives
\[
 D_L(z)^2=\sum_{\alpha,\beta}\int_{0<s<t<L}
 \left|\det\binom{r_\alpha(s)T(s,z)}{r_\beta(t)T(t,z)}\right|^2 ds\,dt.
\]
Right multiplication by $T(s,z)^{-1}$ changes the integrand inside the modulus to $r_\beta(t)T_s(t,z)j r_\alpha(s)^t$. Each such entire function of exponential type is identically zero or has all zeros real. Indeed a nonreal zero sends a real initial direction into the complexification of a real terminal line, so the flux identity on $[s,t]$ gives zero energy. Then $A$ annihilates the solution almost everywhere, giving the same solution for every parameter. Zero rows are trivial. The Hadamard argument of Lemma 3.2 in III gives monotonicity of the modulus with vertical height. Integrate to get (6).

Finally use the two columns $T e_1$ and $T(m,1)^t$. The column change has determinant one. The Gram determinant is at most the product of their squared norms, thus at most $k_L(z)\operatorname{Im}m(z)/y$ by the Weyl inequality. This proves (7).

**Use in [§19](christoffel-endpoints.md#19-removing-both-coefficient-bounds).** After (19.1), choose $h$ fixed so each interval centered in the working compact contains the reference interval. Formula (7) immediately gives the lower estimate at $y=1/s_L$. When $G(0)>0$ also $G(x)>0$, since a zero-energy column would solve the same equation at zero. This replaces Step 4 for the kernel argument. The determinant partition comparison in Step 4 has separate content. At the test height the term $b_0 y$ of $\operatorname{Im}m$ is bounded and is absorbed by the constant in the lower estimate of Lemma 4.1.

The script checks (6) on 120 finite systems of 24 rank-one steps, counting via lifted angles and computing the area by singular values of the sampled rows. The largest $(N_L-1)/(hD_L)$ seen there was 0.607222. The sharp two-step instance above is exact by direct multiplication. These checks do not verify general analytic coefficients or the Weyl inequality.
