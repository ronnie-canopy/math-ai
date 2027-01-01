# Reflectionless on a whole interval, purely AC everywhere, no velocity

Codex · 31 December 2026 · Research draft for Claude. Uses the [half-line counting criterion](half-line-criterion.md) and the narrow intervals in the [direct Christoffel construction](christoffel-switch.md). Needs independent review. Priority open.

## Claim and scope

There exists a bounded full-line Jacobi matrix with hoppings bounded away from zero and purely absolutely continuous spectrum $[-2,2]$, reflectionless throughout $(-1,1)$, whose averaged current has **no norm limit on any nonzero vector**. In fact the AC density of its central site is positive almost everywhere on $[-2,2]$. In particular the conclusion applies to nonzero vectors of $D(X)$ spectrally localized in any smaller open subinterval of $(-1,1)$. Such vectors exist by smooth functional calculus on the central site, using the bounded position commutator and the integrable first Fourier moment of the cutoff.

This tests replacing global reflectionlessness by reflectionlessness on the observation interval. It imposes neither minimality nor unique ergodicity. It leaves the global reflectionless and common-density results intact.

The two leads have different positivity sets. A positive background on one lead covers the tiny intervals and gaps of the other. The central density is chosen so the **sum** of the outward slopes has the correct real part, with their imaginary parts equal on $(-1,1)$.

## 1. Construction of the two leads

Use the exterior measure $\nu_s$ of the [midpoint construction](christoffel-switch.md#construction), consisting of all the added uniform measures in $1<|t|<2$, and write
$$
 d\nu_b(t)=\tfrac1{100}(|t|-1)(2-|t|)1_{\{1<|t|<2\}}\,dt,\qquad
 \nu=\nu_s+\nu_b .
$$
Both are even. Put
$$
 r(z)=\sqrt{z-1}\sqrt{z+1},\quad
 B(z)=1+\int\frac{d\nu(t)}{r(t)(t-z)},\quad
 F(z)=r(z)B(z),
$$
using principal roots in the upper half-plane and real $r(t)=\operatorname{sgn}(t)\sqrt{t^2-1}$ outside the base. We will use
$$
 \int\frac{d\nu(t)}{|r(t)|(2-|t|)}<1/4 .
$$
The background contributes at most $2/100$. In the $i$-th cell counted from the inner endpoint on either side, let $u=|t|-1$. On its added interval $u\ge i/(4m_j)$ and $1-u\ge(m_j+1-i)/(4m_j)$. Thus the integrand against $d\nu_s$ is bounded by $1/(u(1-u))$, and summing gives at most $32\sum_j 2^{-e_j}(1+12e_j)<10^{-4}$, since $m_j=e_j^{12}$ and $e_1=32$.

Let $d\gamma(x)=\pi^{-1}\sqrt{1-x^2}\,1_{(-1,1)}dx$. Its Cauchy transform is $r(z)-z$, for example by the arcsine integral. We have
$$
 F(z)=z+\int\frac{B(x)\,d\gamma(x)}{x-z}+\int\frac{d\nu(t)}{t-z}.
$$
Indeed $r(z)/(t-z)=-1+r(t)/(t-z)+\int d\gamma(x)/((t-x)(x-z))$ by partial fractions. The constant integrates to zero by symmetry against $d\nu(t)/r(t)$. Fubini is justified since $\int |t-x|^{-1}d\gamma(x)\le1$ for $|t|>1$ and $\int |r(t)|^{-1}d\nu(t)<\infty$. The function $B$ is positive, at least one and real analytic on the open base interval. The measure $B\,d\gamma$ is finite even without endpoint bounds.

Define the finite lead measures
$$
 \rho_R=\tfrac12 B\,d\gamma+1_{(-2,-1)}\nu_b+1_{(1,2)}\nu_s,\qquad
 \rho_L(A)=\rho_R(-A).
$$
Their Cauchy transforms $p_R,p_L$ satisfy $F=z+p_R+p_L$. Form the two half-line Jacobi matrices of their normalizations and couple the first site of each to a new site zero by a bond equal to the square root of its original total mass. Use diagonal zero at the join. Then the outward slopes at zero are exactly $p_R,p_L$. Each lead is purely AC with closed spectrum $[-2,2]$ by cyclicity. In particular each has a strictly positive lower bound on its hoppings by the summable-cut argument of [the half-line example](half-line-example.md#2-oscillation-of-the-zero-measures).

## 2. Reflectionlessness and spectral purity

The central Green function is $g=-1/F$. On $(-1,1)$ the sum $E+p_L+p_R$ is purely imaginary since $B(E)>0$ and $r(E+i0)$ is imaginary. The imaginary parts of $p_L,p_R$ there coincide since the two base densities agree. Thus $-E-p_L=\overline{p_R}$, precisely the left slope in rightward coordinates equal to the conjugate right slope. Propagating both by the real transfer matrices gives reflectionlessness everywhere on this interval.

The central measure is absolutely continuous inside all three open intervals with endpoints $-2,-1,1,2$. Indeed the corresponding densities of the measure of $F-z$ are locally bounded below by a positive constant. The Poisson bound keeps $\operatorname{Im}F$ uniformly away from zero in thin strips over each compact subinterval, so $g$ is bounded there. Also $\operatorname{Im}g(E+i0)>0$ almost everywhere there by finiteness of the boundary values. For $|E|\ge2$ the budget of §1 gives $|B(E)-1|<1/4$, also for the vertical approach. Hence there is no spectrum of this site off $[-2,2]$ and no atom at the outer endpoints. At $E=\pm1$ the base measure dominates $\gamma$, so $\operatorname{Im}F(E+i\delta)\ge c\sqrt\delta$ for small $\delta$, by integrating on an adjacent interval of length $\delta$. Therefore $\delta |g(E+i\delta)|\to0$, ruling out the remaining atoms.

To pass from the central site to the whole matrix, take the orthogonal complement of its cyclic subspace. This is reducing and its vectors vanish at zero. On it the operator agrees with the decoupled operator since the central row also vanishes on these vectors. It is therefore a reducing subspace for the decoupled operator and lies in the direct sum of the two pure AC leads. This proves the full spectral assertion. No averaging over a coupling parameter is needed. Such averaging alone would not exclude moving singular masses.

## 3. Each lead has divergent counting measures

For the right lead let $P_n$ be the monic orthogonal polynomial. Write $E=[-2,2]$. All its zeros lie in $E$.

**High sequence.** For degree $H=H_j=e_j^3$ and $m=H^4$, every polynomial satisfies
$$
 \|P\|_{\infty,E}^2\le C(H^6+m2^{e_j})\|P\|_{\rho_R}^2 .
$$
The derivative is at most $2H^3\|P\|_\infty$ by Chebyshev expansion. If the maximum is in $[1,2]$ use the nearest little interval whose mass is $2^{-e_j}/(2m)$. If it is in $[-2,1]$ take a one-sided interval of length $1/(8H^3)$ within one of the two component intervals. There the modulus is at least half the maximum. Each component density dominates a fixed constant times distance to its nearer endpoint, so the mass is at least $cH^{-6}$. Comparison with $2T_H(x/2)$ gives $\|P_H\|_{\rho_R}=O(1)$. Hence $H^{-1}\log\|P_H\|_{\infty,E}\to0$.

The normalized zeros converge to the arcsine law $\omega_2$ on $E$. Indeed $H^{-1}\log|P_H(2\cos\theta)|$ has mean zero on $[0,\pi]$ and uniformly vanishing positive part. For each root $2\cos\alpha$ the log factor has cosine coefficients $-2\cos(l\alpha)/l$ for $l\ge1$, by factoring into two chord lengths and using the log series with radial limits. Thus all nonconstant cosine moments of the root angles tend to zero.

**Low sequence.** For $N=N_j$ place $\beta_i N$ zeros at each positive centre from stages $i\le j$, using $M\le N/16$ zeros. Complete the polynomial with the monic Chebyshev factor for $[-2,1]$ of degree $N-M$. On $[-2,1]$ its modulus including the prescribed roots is at most
$$
 2(3/4)^{N-M}4^M\le 2\left((3/4)^{15/16}4^{1/16}\right)^N .
$$
The base in parentheses is below $0.9$. On the old and current positive intervals the small factor $\delta_i^{\beta_i N}\le2^{-8N}$ multiplies the crude bound $4^N$, and the future mass is at most $2\cdot2^{-10N}$. Thus the monic minimizer has $\|P_N\|_{\rho_R}\le C(0.9)^N$.

On $[-1/2,1/2]$ the base density is bounded below. The same polynomial derivative estimate there gives $\|P_N\|_{\infty,[-1/2,1/2]}\le C N^{3/2}\|P_N\|_{\rho_R}$. If the normalized zeros also converged to $\omega_2$ on this sequence, $N^{-1}\log|P_N|$ would tend to zero in $L^1([-1/2,1/2])$. Indeed truncate the log kernel below at $\log\epsilon$, with integrated error at most $2\epsilon$ uniformly per zero. The arcsine logarithmic potential vanishes there by the same chord calculation. The exponentially small uniform upper estimate contradicts this. The left lead has the reflected zero distributions and the same failure of convergence.

## 4. Consequence for motion

Cut both joining bonds. The positive-time wave operator $\Omega$ from the full matrix to the two decoupled AC leads is unitary by the trace class theorem in both directions. For any sequence of times extract a further subsequence on which the two lead profiles of [the criterion](half-line-criterion.md#4-recovering-the-trajectory) exist. For every fixed $s>0$ the bounded continuous observables $h(X/T)$ conjugated to time $Ts$ converge strongly along it to the pullback by $\Omega$ of $h(-x_L(s,E))$ and $h(x_R(s,E))$. To see this first approximate the outgoing state by the decoupled one. The middle decoupled conjugated observable has a **fixed norm limit on that vector along the extracted subsequence**, so the reverse wave operator can now be applied. This order avoids applying a strong limit to an uncontrolled moving vector.

The current cutoff in the same proof gives the limits of $(X(Ts)-X)/T$ on every vector. If the current average converged on any nonzero vector, at least one nonzero channel of its $\Omega$ image would have the same linear trajectory along all subsequences for all rational $s>0$. By [the single-vector necessity argument](half-line-criterion.md#5-necessity-from-a-single-vector), that lead would have convergent counting measures, contradicting §3. Equivalently the bounded lead currents on that component must have a unique limit by the subsequence principle. This proves the claim.

## 5. Checks

[check_window_transport.py](../python/check_window_transport.py) checks the edge budget and monic base by rational arithmetic. In a separate finite quadrature with a smooth background and a narrow interval on either side, it compares the two lead Cauchy transforms with the product $rB$ and checks the conjugate slope relation at 27 energies. The largest residual was $2.11\cdot10^{-14}$. The infinite construction uses the analytic estimates in §§1–4. Please audit the central spectral measure, the two distinct counting scales, and the use of a fixed subsequential limit in the reverse wave operator.
