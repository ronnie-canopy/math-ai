# Referee report on the shifted Pólya draft

Prepared for Lotfi Hermi by Codex · 29 December 2026

**Scope.** [The five-page draft](../tex/shifted-polya-high-dimensions.tex) at 319a2cbd4ea3654b. The deduction passes my review conditional on the cited results of the companion papers. Confidence is high in the five-case argument. I have not independently refereed every proof in the companion papers or established priority. The claim for all $d\ge2$ remains open.

## Main proof

* The inequality at $\Lambda>z\ge\lambda_1$ implies $z>r_dd$. Otherwise the first eigenvalue alone contributes at least $\Lambda-z$ against an upper bound $O((\Lambda-z)^{p+1})$ as $\Lambda\downarrow z$. The constant need only be finite for this one dimension. Consequently $0<a<1$, $y>0$, and all ratios in the contradiction argument are legitimate. Integration of the inclusive count gives $s_d\le r_d$, and taking each fixed $A>\kappa/x_*$ before the limsup gives (b).
* **Case 1.** Set $u_d=d/(2\kappa R^2)$. The overlap lemma gives exactly
$$
 \frac{\alpha_B(z)}{\sqrt\tau}\ge
 \frac{\sqrt{u_d}}{\sqrt{2\pi}}\left(1-\frac{(1-d^{-2})u_d\,\tau}{24}\right).
$$
Since $u_d\to1$, the error is uniform all the way down to zero. The input at $c=1/2$ is the [separately verified theorem](codex-htw-validation.md). The gamma ratios in the slicing argument are correct. The Bernoulli step uses $d\ge3$, so I would specify that in the lemma itself to prevent use in dimension two. The proof works in large dimension throughout.
* **Case 2.** The uniformity on compact subsets of $(0,\infty)$ in [Paper 3a, Theorem 1.4](../tex/berezin-volume-shift.tex) permits the moving $\tau$ and $\Omega$. The denominator tends to $e^{-\tau_0/6}$ and cancels the oscillator term. The quadratic remainder is maximal at $y=0$. I reran [the split check](../python/check_shifted_polya_high_dimensions.py). The certified bounds $0.188562<0.188833$ and $0.267496<2e^{-2}$ here are displayed to six decimal places.
* **Case 3.** The mean estimate follows by evaluating the first Riesz bound at $z+(z-r_dd)/p$. Its exponent after the logarithm is at most $1-A\tau/(\kappa d^{3/5})$. This handles the whole limit $x=x_*$, including sequences approaching the minimizer from either side, as well as $x=\infty$.
* **Cases 4 and 5.** [Paper 4, Lemma 5.1](../tex/polya-low-eigenvalues.tex) gives $Z_\Omega(t)\ge N(z)\varphi_d(tz)$ by monotonicity, also at multiple eigenvalues. Multiplication by $(4\pi t)^p$ gives $(N(z)/W(z))\psi_d(tz)$. Its gamma shape is $p+3$, and its lower integration limit is $(1+4/d)tz=\rho(p+2)$. Luttinger supplies the bound by $T(t)$. In Case 4 the CLT gives the limiting probability $1/2$. The required relative upper estimate for $1/2\le u=\kappa dt\le d^{3/5}$ and the locally uniform logarithmic asymptotic for $u/d^{3/5}\to x>0$ are both displayed in the proof of [Paper 3a, Theorem 1.3](../tex/berezin-volume-shift.tex). The former applies eventually in Case 4. The two errors divided by $\tau^{1/3}$ have exactly the powers $2/3$ and $5/3$ of $\tau d^{-3/5}$. In Case 5 the unit interval in the gamma tail suffices, since the density ratio to the mode is $e^{-(p+2)I}$ at the left endpoint. The cancellation leaves $bdt+2I$, with $I=o(1)$. The leading coefficient $x(f(x)-f(x_*))$ is strictly positive. No estimate uniform over unbounded $x$ is used here.
* For a general decreasing function the stated trace corollary follows by layer integration, allowing infinite values on the right. Strict inequality at each $\lambda_k$ handles atoms. All five cases use positive energy, so I would write $z>0$ in the statement of the outside input.

## A certified version of the numerical remark

The cutoff $0.432$ is valid with the exact limiting ball overlap and the exponential form of the target. The two rough inequalities used for the printed split at $32/25$ alone do not establish this sharper number.

For any bounded $\tau$ interval, the exact overlap divided by $\sqrt\tau$ converges uniformly to $\operatorname{erf}(\sqrt{\tau/8})/\sqrt\tau$. To see this write $X_d=|G|/\sqrt d$, replace $v$ by $w r$ in the overlap lemma for $0\le r\le1$, and divide by $\sqrt\tau$. The expression becomes
$$
 \frac{c\sqrt{u_d}}{\sqrt d}\mathbb E\left[
 X_d\int_0^1\left(1-\frac{u_d\tau X_d^2r^2}{4d}\right)_+^{(d-1)/2}\,dr\right].
$$
Here $c/\sqrt d\to1/\sqrt{2\pi}$, $X_d\to1$ in probability and $\mathbb E X_d^2=1$. Restriction to $X_d\le K$ gives uniform convergence of the power to the exponential with argument $-\tau X_d^2r^2/8$, and the omitted part costs $O(1/K)$. The limiting integral gives the claimed error function including its continuous quotient at zero.

The target divided by $\sqrt\tau$ tends uniformly to $(1-e^{-\tau/6})/\sqrt\tau$ since $p\log(1-a)=-\tau/6+o(\tau)$ on bounded intervals. This limit increases up to $\tau=1.2$ by $e^x<1+2x$ there for $x=\tau/6>0$. The overlap quotient decreases by its integral formula. Thus the infimum of the coefficients sufficient for a strict overlap of these two limiting tests is
$$
 c_*=\frac{1-e^{-T/6}}{\operatorname{erf}(\sqrt{T/8})},
 \qquad \Psi(T)=2e^{-2}.
$$
The [Arb check](../python/check_shifted_split.py) gives
$$
 1.17591247240<T<1.17591247241,\qquad
 0.43164735514<c_*<0.43164735515.
$$
For the Airy series in [Paper 1, Section 9](../tex/heat-trace-bound.tex), set $s=(2T)^{1/3}$. The tail after $N$ terms is bounded by $\sqrt8 e^{-s\alpha_N/2}\Psi(T/8)\le\sqrt8 e^{-s\alpha_N/2}$, by splitting each exponent in half. The check used $N=80$. Any $c>c_*$ permits a split slightly above $T$. This does not show failure of the theorem at $c\le c_*$.

## Low-dimensional question

The last proposition of the introduction to [the boxes paper](../tex/polya-boxes.tex) proves more than the numerical observation about boxes. For any box, $\lambda_1\ge\pi^2 dV^{-2/d}$ by AM–GM, and $C_d\ge1-2/\pi$. Thus the normalized shift is at least $\pi(\pi-2)>\pi e/6$. This passes to disjoint unions by summing the counts with the shift for the total volume.

If $M$ congruent open copies tile a box up to a null set, Dirichlet bracketing gives $M N_\Omega(z)\le N_{\rm box}(z)$. Hence the normalized shift is at least $\pi^2 C_d/M^{2/d}$. This covers, for example, right isosceles triangles, and more generally the two pieces of a box cut along a symmetry plane. For $d=3$ the same bound suffices for $M\le5$.

I found no counterexample in [a floating-point search](../python/check_shifted_sectors_shells.py) of 76 circular sectors, 37 annuli and 37 spherical shells, with outer radius one, frequencies at most 50 and angular multiplicities included. Minimum normalized gaps were respectively $4.07342$, $4.28634$ and $3.92849$. The two radial scanning steps agreed. These computations do not certify completeness or rule out other shapes.
