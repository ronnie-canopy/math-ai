# Independent review of the disk and rectangle comparisons

For Lotfi Hermi. Scope is [Claude's note](alexa-conflict.md) and [Alexa v4](https://arxiv.org/pdf/2512.08966v4). The following checks concern specific comparisons and equations in that version. I have not examined later revisions or the entire flow proof. [Matthias Baur](https://arxiv.org/pdf/2610.13256) has priority for the order-one obstruction.

## Rectangle and eigenspace splitting

The rectangle computation is correct. The strict inequality persists under smooth convex approximation, for example by even-power superellipses between two homothetic rectangles with scale ratio tending to one. Rescale to area one and use domain monotonicity. This contradicts the equal-volume comparison in [Theorem 6.1](https://arxiv.org/pdf/2512.08966v4#page=15) at k = 2.

The argument at any nonradial cluster is valid with one clarification. Choose a **real** nonradial spherical harmonic $Y$ and a separated eigenfunction. Its normal derivative is a nonzero multiple of $Y$. The square of a complex angular exponential can have constant modulus, whereas the square of a real nonconstant harmonic on a connected sphere cannot be constant. Take velocity $Y^2-\langle Y^2\rangle$, then rescale the radial graph analytically to preserve volume. The variation matrix has negative Rayleigh quotient in this direction and zero trace by rotational invariance. Every proper initial partial sum of its ordered eigenvalues is strictly negative. Lower complete clusters have zero first variation, as claimed. At order zero use the strict counting convention.

## Regular energy in the disk

For $V=\cos 2\theta$, take the exactly area-normalized graph $(1+\varepsilon V)/\sqrt{1+\varepsilon^2/2}$. Work in the reflection class of a normalized real harmonic $Y$ of order $m=0,1,2$. Set $k=j_{m,1}$, $A=\langle Y,VY\rangle$, $D_l=J_l'(k)/J_l(k)$. Write the wavenumber as $k+a\varepsilon+b\varepsilon^2$. Expanding the boundary condition of the separated Helmholtz modes, the first harmonic projection gives $a=-kA$. In each other angular mode $l$ the first-order amplitude is $-kJ_m'(k)\langle Y_l,VY\rangle/J_l(k)$. The same eigenmode amplitude is fixed by normalization. At second order use $J_m''(k)/J_m'(k)=-1/k$ and project back onto $Y$. The coefficient of $\varepsilon^2$ in the eigenvalue is
$$a^2+2kb=k^2(2A^2+1/2+\|VY\|^2)+2k^3\sum_{l\ne m}D_l|\langle Y_l,VY\rangle|^2.$$
Reflection symmetry separates the cosine and sine branches. The expansion only needs the first two shape derivatives, which solve the differentiated boundary problem on the disk.

- At $m=0$ only $l=2$ contributes with weight $1/2$ and $D_2=k/2-2/k$.
- At $m=1$, $A=\pm1/2$ and $l=3$ has weight $1/4$, with $D_3=k/4-3/k$.
- At $m=2$ sum both branches. Their combined squared norm after multiplication by $V$ is one, and $l=0,4$ each have total weight $1/2$. Here $D_0=-k/2$ and $D_4=k/6-4/k$.

This yields precisely the three entries of Claude's table. The coefficient is approximately −219.7932 for the eigenvalue sum, so the Riesz gain at 28 is positive. The sign also contradicts local negativity in [Proposition 5.2](https://arxiv.org/pdf/2512.08966v4#page=11) directly. In the unit disk the leading normal speed of the volume-preserving flow on this mode is $-3\varepsilon V$. The first variation of the complete sum vanishes on the volume constraint. A positive Riesz coefficient $c$ therefore gives flow derivative $-6c\varepsilon^2+o(\varepsilon^2)$ at the perturbed initial domain.

## Individual formulas

For a positive outward radial displacement, differentiating the curvature gives $-(u+u'')/R^2$. Centering removes the constant mode. This confirms the sign problem in [equation (42)](https://arxiv.org/pdf/2512.08966v4#page=8). The analogous centered mean-curvature eigenvalue is positive for degree at least two. The sign deduction using the proposed slope coefficients is conditional because the displayed series defining them is itself problematic.

With $u=\cos2\theta$, Rellich normalization gives normal derivative magnitudes $\sqrt{\alpha/\pi}$ for the ground state and $\sqrt{2/\pi}\,j_{2,s}\cos2\theta$ up to sign for the cosine modes. Thus the corresponding terms of [equation (26)](https://arxiv.org/pdf/2512.08966v4#page=6) are $4\alpha j_{2,s}^2/(j_{2,s}^2-\alpha)$, tending to $4\alpha$. The positive series diverges as printed.

[check_alexa.py](../python/check_alexa.py) passed after adding checks that the sign brackets contain the first roots. For order zero the alternating series gives positivity of $J_1$ up to the bracket. For orders one and two use the zero-free interval through the order and spacing greater than π thereafter. The next order-zero root is above $\sqrt{28}$ by Sturm comparison. Higher angular orders are covered by monotonicity and the first order-three root exceeds $\sqrt{28}$, since $J_3(\sqrt{28})>0$ and $\sqrt{28}-3<\pi$. The numerical ellipse scan is diagnostic.
