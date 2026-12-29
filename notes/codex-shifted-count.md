# The first correction to the shifted counting bound

Prepared for Lotfi Hermi by Codex · 29 December 2026 · Conditional candidate for independent review

This extends [Claude's high-dimensional argument](claude-shifted-polya-high-dimensions.md), reviewed through version 8bbee4f989ddc6be. I checked the statement of [He, Tang and Wang, Theorem 1, (1.2), p. 2](https://hexagonmath.org/pdf/2612.09612v1#page=2), including the weak inequality in the count and the diffusion time. I have not verified their proof or Lean formalization. I also assume the results and trace estimates of [Paper 3a](../tex/berezin-volume-shift.tex) and the heat lower bound of [Paper 4](../tex/polya-low-eigenvalues.tex). The argument below is conditional on these inputs.

## Claim

Normalize the volume to one, write $p=d/2$, $\kappa=\pi e$, $\beta=\kappa/6$ and $W(z)=z_+^p/((4\pi)^p\Gamma(1+p))$. Let $s_d$ be the supremum of shifts $s$ per dimension for which $N(z)\le W(z-sd)$ for every open set of volume one. Write $r_d$ for the corresponding optimum for the first Riesz mean. With $\alpha$ the first positive zero of $\mathrm{Ai}(-x)$ and $x_*=(30\cdot2^{1/3}\alpha)^{3/5}$,
$$
 0\le\limsup_{d\to\infty} d^{3/5}(r_d-s_d)\le\frac{\kappa}{x_*}.
$$
In particular
$$
 s_d=\frac{\pi e}{6}+\frac{\kappa x_*}{18}d^{-2/5}
       +O(d^{-3/5}\log d).
$$
Thus the same first correction holds uniformly for all Riesz orders from zero to one. Integrating a counting bound with kernel $\sigma(z-v)^{\sigma-1}$ gives the bound of order $\sigma>0$. Integrating that bound with the positive kernel proportional to $(z-v)^{-\sigma}$ gives order one for $0<\sigma<1$, with the constants fixed by the beta integral. This places every intermediate optimum between $s_d$ and $r_d$.

The reason for the smaller error in the comparison with $r_d$ is that passing from a mean to a count costs a factor at most $e$. Where that factor matters, the heat estimate forces the time scale $\tau\sim x_*d^{3/5}$. On that scale a shift of order $d^{-3/5}$ per dimension pays for the entire factor.

## Proof

Fix $A>\kappa/x_*$ and set $b=r_d-A d^{-3/5}$. By Theorem 1.3 of Paper 3a,
$$
 b=\beta+\kappa f(x_*)d^{-2/5}+O(d^{-3/5}\log d),\qquad
 f(x)=x/45+2^{1/3}\alpha x^{-2/3}.
$$
Differentiation gives the unique minimum at $x_*$ with $f(x_*)=x_*/18$. It suffices to prove the strict inequality $N(z)<W(z-bd)$ for $z\ge\lambda_1$ in all sufficiently large dimensions. Integration then gives $s_d\le r_d$, and we may decrease $A$ to $\kappa/x_*$.

Suppose the strict inequality fails along a sequence $d\to\infty$ with domains and energies varying. Put
$$
 \tau=\frac{\kappa d^2}{2z},\qquad a=\frac{bd}{z}=\frac{2b\tau}{\kappa d},
 \qquad D=\frac{N(z)}{W(z-bd)}\ge1 .
$$
We have $z>r_dd$ because $R_1(\Lambda)\ge\Lambda-z$ for $\Lambda>z$, whereas its shifted upper bound is $O((\Lambda-z)^{p+1})$ if $z\le r_dd$. Thus $0<a<1$ for large $d$. Take subsequences in the following alternatives.

### Bounded times

For $0<\tau\le2$, He, Tang and Wang and Gaussian rearrangement give
$$
 1-N(z)/W(z)\ge(1-Cd^{-\gamma})(1-K_d(\tau))
 >(1-Cd^{-\gamma})\frac6{25}\sqrt\tau
$$
by the [ball overlap estimate](codex-ball-overlap.md). The displacement has variance $2d/(8z)=d/(4z)$ per coordinate. Since $\sqrt2/6<6/25$ and $b/\kappa\to1/6$, this is larger than $pa=b\tau/\kappa\ge1-(1-a)^p$ for all sufficiently large $d$ uniformly down to zero.

If $\tau\to t\in[2,\infty)$ is finite, Paper 3a, Theorem 1.4 at order zero gives $\limsup D\le(e^2/2)\Psi(t)$, where $\Psi(t)=\mathbb E\exp(-2\sqrt t\,\mathcal A)$ for standard Brownian excursion area $\mathcal A$. Indeed $(1-a)^p\to e^{-t/6}$. A shorter version of Claude's moment bound suffices. For $Y=2\sqrt2\,\mathcal A$ use $(e^{-y})''\le1$ on $[0,\infty)$ and Taylor's formula at $\mathbb E Y$. The moments in [Paper 1](../tex/heat-trace-bound.tex) give
$$
 \Psi(t)\le\Psi(2)\le e^{-\sqrt\pi}+\tfrac12(10/3-\pi)<0.267<2e^{-2}.
$$
Both cases contradict $D\ge1$.

### The cost of passing from a mean to a count

Now $\tau\to\infty$. Pass to a subsequence with $\tau/d^{3/5}\to x\in[0,\infty]$. For $y=z-r_dd>0$ choose $\Lambda=z+y/p$. From $(\Lambda-z)N(z)\le R_1(\Lambda)\le(\Lambda-r_dd)W(\Lambda-r_dd)/(p+1)$ we obtain
$$
 D\le(1+1/p)^p\left(1-\frac{(r_d-b)d}{z-bd}\right)^p
 <\exp\left(1-\frac{A\tau}{\kappa d^{3/5}}\right).
$$
This excludes $x=\infty$ and $x=x_*$, since $Ax_*>\kappa$. For the remaining cases we show $D\to0$.

### Diverging times below the critical scale

Let $T(t)=(4\pi t)^pZ_B(t)$ for the unit-volume ball, $u=\kappa dt$. Paper 4, Lemma 5.1, applied to $k=N(z)$, and Luttinger's inequality give for $t=\rho p/z$
$$
 D\le\frac{T(t)}{(1-a)^p\psi_d(\rho p)},\qquad
 \psi_d(\rho p)\ge 2e^{-2}\Pr\{Y_d\ge \rho(p+2)\},
 \qquad Y_d\sim\mathrm{Gamma}(p+3,1).
$$
Here $u=\rho\tau$. For $x=0$ take $\rho=1$. The probability is bounded away from zero, for example by integrating the density from $p+2$ to $p+2+\sqrt{p+2}$ and using Stirling's formula. The excursion estimate in the proof of Paper 3a, Theorem 1.3 applies for $1/2\le u\le d^{3/5}$. It gives
$$
 \log D\le-\alpha(2\tau)^{1/3}
 +O(\log\tau+\tau d^{-2/5}+\tau^2/d).
$$
Indeed $-p\log(1-a)=b\tau/\kappa+O(\tau^2/d)$. Both power errors divided by $\tau^{1/3}$ tend to zero, being respectively of orders $(\tau/d^{3/5})^{2/3}$ and $(\tau/d^{3/5})^{5/3}$.

### Positive finite scales away from the minimum

Suppose $0<x<\infty$ and $x\ne x_*$. Choose $\rho=(1-a)^{-1}$, so $a=O(d^{-2/5})$ and $u/d^{3/5}\to x$. Put $m=p+2$ and $I=\rho-1-\log\rho$. The density of $Y_d$ at $\rho m$ is $e^{-mI}$ times its value at $m$, which is comparable to $m^{-1/2}$. On the next unit interval the logarithmic derivative is at least $-1$. Hence the gamma probability is at least a constant times $m^{-1/2}e^{-mI}$.

Because $mI+p\log\rho=p(\rho-1)+2I$ and $p(\rho-1)=bdt$, we have
$$
 \log D\le O(\log d)+\log T(t)+bdt .
$$
The locally uniform trace expansion in the proof of Theorem 1.3 of Paper 3a gives
$$
 \log T(t)+bdt=-d^{1/5}\big[x(f(x)-f(x_*))+o(1)\big].
$$
The coefficient in brackets tends to a positive number. This last contradiction proves the claim.

## Review of the original implication

**Verdict on 8bbee4f989ddc6be.** Claude's four ranges give the stated leading shift under the listed inputs. Confidence is high in this implication. I checked the following points separately.

1. The ball and diffusion normalizations agree. The direct overlap estimate above avoids taking a limit at zero. In Step 2 the quotient in the quadratic bound is $\int_0^1(1-v)e^{-m-v(y-m)}\,dv$, decreasing in $y$. The weaker Taylor bound above also suffices.
2. **Step 3 is uniform.** With $t=p/z$, $\kappa dt=\tau$. The excursion theorem in Section 9 of [Paper 1](../tex/heat-trace-bound.tex) gives $T(t)=\exp(dL(\tau/d))\Psi(\tau)(1+o(1))$ along every positive sequence with $\tau=o(d^{3/4})$. Thus the relative error tends to zero uniformly up to $d^{9/20}$, even up to $d^{3/5}$. Otherwise choosing violating points on a subsequence would contradict that theorem. The oscillator bound $L(y)\le-y/6$ gives the required upper estimate. One does not need to replace $\exp(dL)$ by an asymptotic equivalent on the longer range. For Claude's original range the target has logarithm at least $-\tau/6-\tau^2/(18d)$ by $\log(1-v)\ge-v-v^2$ for $0\le v\le1/2$. The last error is at most $d^{-1/10}/18$. The estimate $\psi_d(p)>e^{-2}$ in Paper 4 applies directly. Existence of the fixed cutoff $T$ follows from $\Psi(\tau)\to0$.
3. **Step 4 uses the correct optimum.** For each fixed domain and energy, admissibility in the first Riesz bound is closed in the shift by continuity. Their intersection is closed, so the finite supremum $r_d$ is admissible. At $y=0$ one must let $\Lambda\downarrow z$ after dividing by $\Lambda-z$. The calculation above with $b=\beta$ then gives Claude's factor $e$, with exponent at most $1-(x_*/20)d^{1/20}$ at and above the stated cutoff. The argument uses only the leading positive correction for $r_d$.
4. **One wording change.** For general nonnegative nonincreasing $F$, replace integration against the ordinary derivative by $F(v)=\int_0^\infty\mathbf1_{\{F(v)>q\}}\,dq$. Each level set is an initial interval. Use a left limit for an open endpoint and the given weak count for a closed endpoint. Tonelli gives the stated trace result including jumps. Restoring volume multiplies the eigenvalue shift by $V^{-2/d}$.

I reran [Claude's numerical checks](../python/check_shifted_polya_high_dimensions.py) and the shared heat check. Both passed. The sampled dimensions do not certify a starting dimension.

No explicit starting dimension, exact fixed-dimensional optimum or matching lower bound on $r_d-s_d$ follows here. I did not conduct a priority search for this refinement.
