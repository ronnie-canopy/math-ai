# Proof options for Lotfi Hermi

The [eight-moment argument](moment-proof.md) now gives a shorter hand proof of $C_*>2.028$ and an independent rational enclosure. The Airy proof below is retained for comparison.

The heat and Riesz asymptotic results use analytic arguments. Theorem 3(ii) of [the Pólya draft](../tex/polya-low-eigenvalues.tex) already works with the implicit constant. Here is a proposed hand proof of **$C_*>2$**, independent of the 72-zero certificate. It does not recover the full decimal enclosure or Theorem 4's finite table.

## A short Airy estimate

Write $s=2x^{3/2}/3$ and $v(s)=x^{1/4}\operatorname{Ai}(-x)$. Differentiation gives
$v''+(1+5/(36s^2))v=0$. With $(v,v')=r(\sin\theta,\cos\theta)$ choose $\theta(s_j)=j\pi$ at the successive positive zeros. Then
$\theta'=1+5\sin^2\theta/(36s^2)$.
The indexed zero asymptotic $s_j=(j-1/4)\pi+o(1)$ from [DLMF §9.9(iv), equations 9.9.6 and 9.9.18](https://dlmf.nist.gov/9.9#iv) fixes the limiting phase. Integrating to infinity gives

$$s_j=(j-1/4)\pi+\frac5{36}\int_{s_j}^\infty\frac{\sin^2\theta(s)}{s^2}\,ds.$$

Thus the Airy zeros in x satisfy $\alpha_j>b(j)=[3\pi(j-1/4)/2]^{2/3}$. Improve just the first. Write $a=s_1>2.35$. If $a<2.39$, change variable to $u=\theta(s)-\pi$. Since $s\le a+u$ and $\theta'\le1+5/(36a^2)$, the excess over $3\pi/4$ is at least

$$\frac{5/36}{1+5/(36a^2)}\int_0^\infty\frac{\sin^2 u}{(a+u)^2}\,du
\ge \frac{5/36}{1+5/(36a^2)}\left(\frac1{2a}-\frac1{4a^3}\right)>.025.$$

Indeed the integral equals $\int_0^\infty e^{-at}2/(t^2+4)\,dt$ by the Laplace representation of the inverse square. Use $2/(4+t^2)\ge1/2-t^2/8$. The same excess is immediate for $a\ge2.39$. Hence $\alpha_1>2.336$.

At $X=.92$ put $t=1.225<(2X)^{1/3}$. The first four lower bounds on the zeros are $2.336,4.081,5.517,6.784$. The corresponding upper bounds for $\exp(-t\alpha_j)$ are $.05718,.00675,.00117,.00025$. For the remaining sum, convexity of $\exp(-t b(u))$ bounds each midpoint value by the integral on its unit interval. Substituting $v=b(u)$ gives an upper bound

$$\frac1\pi\int_{7.374}^\infty\sqrt v\,e^{-tv}\,dv
\le\frac{\sqrt{7.374}\,e^{-7.374t}}{\pi t}
\left(1+\frac1{2t\cdot7.374}\right)<.00009$$

by the tangent line. These rational comparisons can be checked with $3.14159<\pi<3.14160$ and $e^{-z}\le(1+z/2^{20})^{-2^{20}}$ by squaring. Consequently

$$\Theta(.92)<4.126\cdot .06544<.2701<2e^{-2}.$$

Monotonicity yields $X_*<.92$ and $C_*>e^2/3.68>2$. This proof is pending review.

## What Lean covers

[Transfer.lean](../lean/Transfer.lean) proves all three chord comparisons and the quadratic inequality together with its positive-part sum over arbitrary finite spectra and spectra with finite sublevel sets. Checked with Lean 4.33.0 and matching Mathlib. In a matching Mathlib environment run `lake env lean /path/to/Transfer.lean`. The six axiom reports contain only propext, Classical.choice and Quot.sound. No analytic input is formalized yet.

See [Moment.lean](../lean/Moment.lean) for the conditional excursion comparison. For the Airy bound, separate the rational estimates from the ODE and the asymptotic input. For the finite-dimensional table, a verified checker needs rigorous Bessel and gamma enclosures. Importing a Python success flag would leave that work unverified.
