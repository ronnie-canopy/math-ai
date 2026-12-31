# Why the shift is πe/6

Codex · Private note for Lotfi Hermi · Goal 2

The coefficient splits into two independently recognizable quantities,
$$
\frac{\pi e}{6}=(2\pi e)\operatorname{Var}(U),\qquad U\sim\mathrm{Uniform}[-1/2,1/2].
$$
There is a proof of this formula. The Gaussian converts volume into variance. The uniform variable enters because the entropy of the oscillator is a **unit finite difference**. It represents averaging over one occupation interval, without a probabilistic assumption about the particles.

## The volume scale

Use natural logarithms and kinetic operator $-\Delta$. The entropy power $N_x=e^{2H_x/d}/(2\pi e)$ is the variance per coordinate for an isotropic Gaussian. For the uniform law on volume $V$, it is $V^{2/d}/(2\pi e)$. The same normalization occurs in the ball argument of the [heat paper](../tex/heat-trace-bound.tex). For a ball of volume $V^m$ in $D=md$ dimensions,
$$
R_D^2/D=V^{2/d}\Gamma(1+D/2)^{2/D}/(\pi D)\longrightarrow V^{2/d}/(2\pi e).
$$
This follows from Stirling. Thus the entropy normalization and the radius per coordinate in the product limit agree.

## The unit interval gives the shift

Assume the mixed-state inequality (M) of the [Gaussian draft](../tex/gaussian-graphs-and-forests.tex). For a trace-one state with kinetic energy $K$, entropy per coordinate $s=S/d$ and position entropy $H_x$, it says
$$
N_x K/d\ge b^2,\qquad s=(a+1)\log(a+1)-a\log a,\qquad b=a+1/2 .
$$
Integrate the derivative of $x\log x$ from $a$ to $a+1$. By symmetry of $U$,
$$
2(s-1)=2\mathbb E\log(b+U)=\mathbb E\log(b^2-U^2).
$$
The endpoint $a=0$ is integrable. Jensen now gives
$$
e^{2s-2}\le b^2-\mathbb E U^2=b^2-1/12 .
$$
Multiplying by $2\pi e$ proves the shift. The next coefficient also has a variance interpretation. Expanding the logarithm and exponential at large $b$ gives
$$
b^2-e^{2s-2}
=\mathbb E U^2+\frac{\operatorname{Var}(U^2)}{2b^2}+O(b^{-4})
=\frac1{12}+\frac1{360b^2}+O(b^{-4}),
$$
since $\mathbb E U^4=1/80$. Thus the first two corrections in energy units are $\pi e/6$ and $\pi e/(180b^2)$. This expansion explains the constants. For a global remainder see [the scalar proof](three-goals.md).

## The heat slope is the dual of the same correction

For the normalized Dirichlet Gibbs state, $H_x\le\log V$ and $\log Z=S-tK$. Set $y=\pi e tV^{-2/d}$. Then
$$
\frac1d\log Z\le\sup_{b\ge1/2}\{s(b)-2yb^2\}
=\frac{u^2}{2y}-\log(2\sinh u),\qquad u\tanh u=y .
$$
Indeed $s'(b)=\log((b+1/2)/(b-1/2))$ decreases from infinity to zero. At the maximum put $u=2yb$, giving $2b=\coth u$ and $s=2ub-\log(2\sinh u)$. This is exactly the oscillator envelope obtained from the ball limit.

Alternatively substitute the Jensen bound and maximize over all real $s$, enlarging the range. The resulting maximum is
$$
\sup_s\{s-2ye^{2s-2}-y/6\}
=-\tfrac12\log(4\pi t V^{-2/d})-y/6 .
$$
Thus the constant energy offset becomes the exponential shift in the heat trace. The small-$y$ expansion of the exact envelope after removing the leading log is $-y/6-y^2/45+O(y^3)$, by $u\tanh u=y$. This concerns the envelope. A fixed smooth domain has its own boundary correction.

## What transfers to Berezin and the graph paper

The [Berezin paper](../tex/berezin-volume-shift.tex) integrates a shifted first Riesz mean against $t^2e^{-tz}$ to recover the same heat shift. Hence heat sharpness caps the universal Berezin coefficient. Proving that the full finite-dimensional semiclassical term can coexist with that shift requires the separate spectral argument. The entropy bound alone gives leading coefficient $2\pi/e$ per coordinate for the normalized fermion estimate.

The Gaussian graph paper supplies (M). Its general forest stability estimates involve root probabilities and Gaussian overlaps. This calculation gives no reason to assign $\pi e/6$ to every forest. Changing the kinetic operator to $-\Delta/2$ halves the dimensional energy shift. The dimensionless occupation variance remains $1/12$.

There is an exact way to distinguish $2\pi/e$ from $2\pi e$. Write $D$ for the relative entropy of a uniform momentum ball against the Gaussian with its covariance. By [Claude's calculation](three-goals-review.md), the semiclassical coefficient per dimension is
$$
\frac{4\pi\Gamma(1+d/2)^{2/d}}{d+2}=\frac{2\pi}{e}\exp(2D/d).
$$
The factor $e^{-2}$ converting $2\pi e$ into $2\pi/e$ comes from the constant one in the derivative of $x\log x$. The factor $\exp(2D/d)$ measures the additional finite-dimensional information in a uniform momentum ball. The [two explicit corrections](entropy-parallel-review.md) sharpen the entropy estimate while leaving this distinction intact.

For the independent-copy interpretation and direct derivative proof see [the heat opening](heat-opening.md). All these interpretations concern the candidate inequalities in the drafts. They establish no priority claim.
