# Moving the Fourier endpoint after restricting the kernel

Research note for Lotfi Hermi. Proposed result pending independent review. The [joint estimate](joint-cluster.md) and [overlap limit](overlap-cluster.md) are the inputs.

**Claim.** On every open set of positive finite volume, the Dirichlet Pólya inequality holds for every integer $1\le k\le(15d/4)^{d/2}$ in all sufficiently large dimensions.

## Which endpoint is optimal?

For fixed $B>1,s>0$ let $b=B-1$. Choose $\delta\ge0$, put $T=1/s+\delta$, $u=(T-y)_+$ and
$$\varphi_\delta(y)=\frac{s}{b}\left[(\delta+1/b)(1-e^{-bu})-u\right].$$
Then $\varphi_\delta'-b\varphi_\delta=1-sy$ below $T$, and the left side is zero above it, hence still at least $1-sy$. This preserves the numerator of the Fourier lower estimate in the sense of giving exactly the same lower bound.

The denominator changes. Let $z=1/2-it$, $\alpha=e/(4\sqrt{2C})$, and let $\nu$ have density $1/(4\pi|z|^4)$ on the line. The transform of $e^{y/2}\varphi_\delta(y)$ is
$$e^{zT}\frac{s(\delta z-1)}{z^2(z+b)}.$$
Apply the shifted-frequency argument in the overlap note through its one-dimensional Plancherel step, **before** the modulus cancellation. Its dominated convergence proof applies to each fixed endpoint. The full test norm in the Cauchy–Schwarz bound divided by $pM$ is asymptotic to $\int |\widehat\psi(t)|^2dt/(2\pi)$ for $\psi=e^{y/2}\varphi_\delta$. The normalized radial probability divides by the same integral. Thus restricting the kernel gives a squared norm divided by $pM$ at most
$$\frac{2s^2e^{1/s+1/B}}{B^2}\,R(\delta)+o(1),\qquad
R(\delta)=e^{\delta-1/B}\int \frac{B^2(1-\delta+\delta^2|z|^2)}{|z+b|^2}
\operatorname{erfc}(2\alpha |z|)\,d\nu(t).$$
This is relative to the old **full-space** minimum. It already includes the overlap. At $\delta=1/B$ the rational factor is one.

Write the integral as $J_0(1-\delta)+J_2\delta^2$. Differentiation gives the sign of $R'$ on $\delta>0$ as that of $J_2(2+\delta)-J_0$. The unique minimum in this endpoint family occurs at
$$\delta_* = J_0/J_2-2>1/B.$$
Indeed deleting erfc gives $J_0/J_2=2+1/B$ by the interior full-space minimum in [the weighted test](weighted-cluster.md), or by integrating the two rational functions. Restoring erfc strictly lowers the mean of $|z|^2$ under the normalized $J_0$ measure because the weight is strictly decreasing in $|z|^2$. This follows by taking two independent copies and multiplying their oppositely ordered differences. Hence the optimal endpoint moves strictly to the right for every finite $C>0$. This characterizes the minimizer of the limiting upper bound within the stated family only.

## A rational bound at C = 15/4

Take $B=2$, $s=5/9$, $\delta=4/5$. The old endpoint is $2.3$, the new one $2.6$. Substitute $2t=\tan\theta$. Then
$$R=e^{.3}\frac4\pi\int_0^{\pi/2}\cos^2\theta\left(.4+\frac{2.16}{1+8\cos^2\theta}\right)\operatorname{erfc}(\alpha\sec\theta)\,d\theta.$$
With erfc replaced by one the integral including $4/\pi$ is $.76$, using $\int_0^{\pi/2}(1+8\cos^2\theta)^{-1}d\theta=\pi/6$.

For the complementary erf term use $a=.24814<\alpha$, restrict to $v=\sin\theta\le r=.99$, and integrate the degree-three lower Taylor bound for $e^{-x}$ at $x=u^2$ from $u=0$ to $a\sec\theta$. Define
$$I_j=\int_0^r(1-v^2)^{-j}dv,\quad
L_j=\int_0^r\frac{(1-v^2)^{-j}}{9-8v^2}dv,\quad M_j=.4 I_j+2.16L_j.$$
Then
$$R\le e^{.3}\left[.76-\frac{8a}{\pi^{3/2}}
\left(M_0-\frac{a^2 M_1}3+\frac{a^4M_2}{10}-\frac{a^6M_3}{42}\right)\right]<.6575.$$
For verification $I_0=r$, $I_1=\operatorname{atanh}(r)$, $L_0=\operatorname{atanh}(r\sqrt8/3)/(3\sqrt8)$, and
$$I_j=\frac{r/(1-r^2)^{j-1}+(2j-3)I_{j-1}}{2j-2}\quad(j\ge2),\qquad L_j=I_j-8L_{j-1}\quad(j\ge1).$$
These give $M_0>.824,M_1<3.35,M_2>48,M_3<1350$. Using $\pi^{3/2}<5.569$ suffices. All finite decimals are rational. Consequently we may use
$$\kappa=3.952<8(9/5)^2e^{-2.3}/.6575$$
in (6) of the joint note. The exponent is the old endpoint because the shift factor is already inside $R$.

## Joint estimate and count

Use the notation of the joint note with
$$w=2.8,\quad q=1.2,\quad K=3.39,\quad c_0=3.84,\quad J=1.632.$$
For $t=1-x/w$ on the positive support put
$$F=t^5,\qquad P=.722t^2+5.6t^3-2.9t^4.$$
The second derivative of $P$ is concave and positive at both ends. The value and slope of $P$ vanish at $t=0$, so the positive-side requirements hold through the zero extension. Use $D=A/2-2BF^2+E$, $S=B^2F^2+P/2$ from that note. The nonpositive branch gives $D(0)=-264107/78750$, $S(0)=52/25$. With $m=2\kappa q$, the only polynomial tests needed are positivity of
$$D(0)-D(x)+x(S(0)+S(x))-2[1-F-Bx(1+F)/2]^2/x,$$
$$[Kt^2-2D(x)-4S(x)+m(1-sx)F]/t^2.$$
Use the positive branch for $x$ in both tests and extend by continuity. After cancellation their degrees are eleven and eight. In the first test subdivide $[0,1]$ at $1/4,1/2,5/8,3/4$, in the second at $1/4,3/8,1/2$. Every Bernstein coefficient on these pieces exceeds $.001$. The [checker](../python/check_shifted_overlap.py) verifies the signs by exact root counts and by repeated bisection of the Bernstein coefficients.

We have $c_0\le B^2$, $2c_0\le ms+2K/w$ and $j_0=2D(0)+4S(0)-m=-309971/39375$. Thus if the inclusive count at $p=d/2$ is at least $M=k$, then
$$\frac{R_2(p+w)}{w^2 M}\ge 1-(j_0+\kappa q^2)/K-o(1)>1.643-o(1).$$
At the real endpoint $k=(15d/4)^{d/2}$, [Theorem 7](../tex/berezin-volume-shift.tex) bounds the same ratio by
$$\frac{2e^w}{w^2}\Theta(e^2/15)+o(1)<1.641+o(1),$$
using $.4926<e^2/15$ in the [degree-eight moment bound](moment-proof.md). Smaller indices use monotonicity of the normalized second mean on the same unit-volume domain and the uniform overlap bound with the same comparison ball. Exhaustion by bounded open subsets gives the claim. No explicit dimension threshold is obtained.

## Related work

[Zhengchao Ji, Lemma 3.1 and equation (3.4)](https://arxiv.org/pdf/2612.21744#page=11) compares the overlap of a set with its Gaussian translates to that of a ball in a Neumann eigenvalue argument. [Yifan Wang and Hehu Xie, Section 3](https://arxiv.org/pdf/2611.01741#page=6) use coordinate commutators and coupled Fourier projections for Dirichlet eigenvalue bounds. Both ingredients have prior uses. The question of priority here concerns the weighted displacement law, the optimization of its endpoint and the resulting uniform Dirichlet range.
