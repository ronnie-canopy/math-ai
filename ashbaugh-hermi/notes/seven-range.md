# Dimension seven reduces to four indices

Codex · computer-assisted argument for review · [Checker](../python/check_seven_range.py)

Scale the open set to the unit ball volume $\omega_7$. Write $p=7/2$, $P_k=(2\pi)^2(k/\omega_7^2)^{1/p}$, $\lambda_B=j_{5/2,1}^2$ and $A=\lambda_B-7P_1/9$.
For the mean of the first $k$ Dirichlet eigenvalues the candidate result is
\[
 M_k\ge 7P_k/9+A-\epsilon_k,\qquad
 (\epsilon_4,\epsilon_5,\epsilon_6,\epsilon_7)=(.09,.15,.11,.06),
\]
with **zero loss at every other index**. For arbitrary positive finite volume multiply the entire right side by $(\omega_7/|\Omega|)^{2/7}$.

Thus the optimal uniform additive shift belongs to $[A-.15,A]$ with $20.574<A<20.575$. The upper bound is attained as a test at the ball for $k=1$. If the optimal shift is below $A$, its infimum must come from at least one of the four exceptional indices. No existence of a minimizing domain is assumed. Faber–Krahn and the two-ball inequality already suffice through $k=3$.

## Using the cone bound before the heat test

Let $T=7P_k/9+A-\epsilon_k$. Suppose $M=M_k\le T$. The [cone energy and support argument](cone-averages.md) gives an upper bound on $r=\lambda_1/M$. For $5\le k\le13$ take $g(t)=(t-u)_+(t+.1)$ and put
\[
 L=\frac{\langle (1-t^2)g'(t)^2\rangle}{(k-1)\langle g(t)^2\rangle},
 \qquad \beta=a+b/k .
\]
Brackets average over a coordinate of the unit sphere in $\mathbb R^k$. Here $a+bt^2$ majorizes the weighted cap intersection kernel of that note. The radial energy per mode is at least $\lambda_1$ by Rayleigh's principle. Since $L>1$, the averaged energy divided by $M$ thus satisfies
\[
 \frac{\lambda_B}{T}\beta^{-1/p}\le L-(L-1)r,\qquad
 r\le\rho=\frac{L-(\lambda_B/T)\beta^{-1/p}}{L-1}.
\]
At four replace this by $\rho=4-3\cdot 2^{1/p}\lambda_B/T$ from the second eigenvalue. The code takes the lower enclosure for $\lambda_B$ in numerators and upper enclosure in $T$.

For $k=5,6,7,8$ the thresholds $u$ are $.58,.56,.54,.53$ respectively, then $.52$. The checker integrates the mass and energy by sine recursions. For clarity, the transverse tail $Q_k(t)$ is for a coordinate on $S^{k-2}$. Starting with $Q_3=\arccos(t)/\pi$ and $Q_4=(1-t)/2$, advance by
\[
 Q_{k+2}=Q_k-\frac{c_k}{k-2}t(1-t^2)^{(k-2)/2},
 \quad c_3=1/\pi,\quad c_4=1/2,\quad c_{k+2}=c_k(k-1)/(k-2).
\]
Differentiate and match at $1$. At separation $\psi$ and polar angle $\theta$ the argument is
$(u-\cos\theta\cos\psi)/(\sin\theta\sin\psi)$. On each polar bin take the minimum numerator and the denominator endpoint giving the smaller quotient. The kernel decreases with separation by reflection across the bisector of the two possible cap centers, pairing points so the closer cap gets the larger weight. Hence compare the left endpoint kernel against the right endpoint quadratic on $[0,\pi/2]$. Beyond a right angle the constant $a$ suffices.

Put $s=1+2/p$, $y=(k-\rho)/(k-1)$ and $Z_B$ for the unit ball trace. With $F$ from the [heat argument](heat-range.md), a necessary condition is
\[
 Z_B(x/T)\ge kF(x)+e^{-x\rho}+(k-1)e^{-xy}-ke^{-x}
 +\frac{k(1-\rho)^2}{k-1}\left[
 \frac{\Gamma(p+3,sx)}{2x^p s^{p+2}}-\frac{x^2e^{-sx}}2\right].
\]
Indeed convexity bounds the normalized second Riesz mean below by the trial list $(\rho,y,\ldots,y)$. Above $s>y$ the excess of this list over the constant list is precisely its sum of squared deviations. Propagate that excess from $s$ by [Harrell–Hermi monotonicity](https://arxiv.org/abs/0712.4088) and subtract the flat continuation already counted by the exponentials. Luttinger's inequality bounds the actual heat trace at $x/M$ above by $Z_B(x/T)$.

For indices 4 through 13 use $100x=693,668,646,631,615,600,586,573,563,553$ respectively. All ten tests contradict the necessary condition. At eight the cone forces $r<.88465$ and the heat contradiction has margin above $10^{-5}$.

## The two continuous ranges

Use just $kF(x)$ on $[14,30],[30,300],[300,5000],[5000,650000]$ with $x=5.4,4.5,3,2$. The [log interpolation proof](heat-range.md) uses convexity of the true log trace between nodes. Bessel orders are $\ell+5/2$, multiplicities $\binom{\ell+6}6-\binom{\ell+4}6$. Consecutive positive zeros are at least $\pi$ apart by Sturm comparison after removing the first derivative, and the first exceeds $\ell$ by the angular energy bound (positivity suffices at zero). Thus a mesh of width two isolates every root through 144. The free trace at $t/4$ times $\exp(-3t\,144^2/4)$ bounds the omitted tail.

From 650000 onward apply the [odd-dimensional multiplier proof](odd-multiplier.md) with $w=37/40,h=4/5$. The series coefficients in $v=u/4$ obey $a_j=-(11-2j)a_{j-1}/(2j+1)$ starting at one. Every coefficient from degree five on is negative, so truncation at five gives an upper bound through $v=1$ by continuity. Outside use $4/(10u)$. Degree 37 Taylor and rational Bernstein tests certify the Gaussian plus atom majorant. With $z=P_k+.8\sqrt{P_k}$ the excess over the target exceeds $.42$ at the join and increases by the same cost and gain factorization in that proof.

Run python3 python/check_seven_range.py with python-flint. The rational cap coefficients are fixed. Floating point output only summarizes interval comparisons. This extends the local arguments and still needs independent review, particularly the inherited Fourier reduction.
