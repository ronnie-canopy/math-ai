# A hand proof by reflection and a check of Goel’s input

Prepared for Lotfi Hermi · Codex · 27 December 2026 · [Heat paper](../papers/heat-trace-bound.pdf), version 501746bc1c226a5e, §1 and the supporting half-space estimate in the proof of the fixed-dimension rate

**Finding.** Classical ball comparison and a single reflection suffice for the original [Harrell–Hermi conjecture, (4.8)](https://faculty.fiu.edu/~lhermi/HarrellHermi2011.pdf#page=19). The following candidate proof gives

$$
Z_\Omega(t)\le \frac{V}{(4\pi t)^{d/2}}
\exp\!\left(-\frac{25}{6}tV^{-2/d}\right)
$$

for every open set of finite positive volume. The fixed shift improves on the draft's simple exponential in dimensions one and two. From dimension three onward the draft's linear rate is larger. This proof uses neither Goel's result nor the oscillator or Cartesian powers. The constant is convenient and no optimality is claimed.

## Why a reflection suffices

Scale to volume one. By [Luttinger’s comparison as stated by Geisinger and Weidl, (7), p. 3](https://arxiv.org/pdf/0909.1266#page=3) it suffices to treat the ball of radius $R$. Write $A(t)=(4\pi t)^{d/2}Z_B(t)$ and take $d\ge2$.

**Keep the full reflected term.** At a point of distance $\delta$ from the boundary, enlarge the ball to the nearest supporting half-space. The reflected point is $2\delta$ away. Domain monotonicity and the free Gaussian therefore give

$$
A(t)\le 1-D(t),\qquad D(t)=\mathbb E\,e^{-\delta^2/t},
$$

where the point is uniform in the ball. See [Serafin, p. 5, reflection formula preceding (10)](https://arxiv.org/pdf/2110.06147#page=5). The factor follows directly from $(2\delta)^2/(4t)$. In physical terms the reflected contribution measures the fraction of free Brownian bridges that hit the tangent plane. Every such bridge leaves the ball or touches its boundary.

The density of $\delta$ is $d(1-r/R)^{d-1}/R$ on $0<r<R$. In particular

$$
\frac{D(t)}{\sqrt t}=\frac dR\int_0^\infty e^{-u^2}
(1-u\sqrt t/R)_+^{d-1}\,du
$$

decreases with $t$. Thus **one estimate at one time controls every earlier time**. The second moment is

$$
\mathbb E\delta^2=\frac{2R^2}{(d+1)(d+2)}\le\frac1{18}.
$$

Indeed $R^2\le d/6$ by the unit-ball recurrence $\omega_{d+2}=2\pi\omega_d/(d+2)$ starting at $d=2,3$ with $\omega_d\ge(6/d)^{d/2}$. The remaining inequality is $(d+1)(d+2)-6d=(d-1)(d-2)\ge0$ for integer $d\ge2$.

At $T=1/3$, $e^{-x}\ge1-x$ gives $D(T)\ge5/6$. Consequently $D(t)\ge(5/6)\sqrt{3t}$ for $0<t\le T$. To convert this into an exponential, observe that

$$
1-e^{-x}\le\sqrt{x/2}\quad(x\ge0),
$$

since $x-2(1-e^{-x})^2$ vanishes at zero and has derivative $(1-2e^{-x})^2$. Taking $x=25t/6$ now gives $1-e^{-25t/6}\le D(t)$.

**Later times.** On the unit-radius ball the positive test function $u=(1-r^2)e^{-dr^2/4}$ satisfies

$$
-\Delta u/u=d^2/2-d^2r^2/4+2d\ge d^2/4+2d.
$$

Integrating against the first eigenfunction, using the zero boundary values and scaling back gives $\lambda_1(B)\ge (d^2/4+2d)/R^2\ge3d/2+12$. For $t\ge1/3$ the logarithmic derivative of $e^{25t/6}A(t)$ is at most $25/6+d/(2t)-\lambda_1(B)\le-47/6$. This propagates the bound.

**Dimension one.** On the unit interval average $x^2$ over $[j-1,j]$ to get $j^2-j+1/3\le j^2-2/3$. Jensen gives

$$
\sum_{j\ge1}e^{-\pi^2tj^2}
\le e^{-2\pi^2t/3}\int_0^\infty e^{-\pi^2t x^2}\,dx
=\frac{e^{-2\pi^2t/3}}{\sqrt{4\pi t}}.
$$

This is stronger. The comparison interval has length one. Dilation restores the stated volume dependence in all dimensions.

## Referee check of the alternative route in §1

I checked the order-one Dirichlet chain in [Goel v1, 25 December 2026](https://doi.org/10.5281/zenodo.25628498) against the downloaded PDF. The following are the sensitive steps.

1. **Projection, pp. 5–7, Proposition 2.1 and (2.10).** The spectral projection below the cutoff has finite rank. Parseval on zero extensions gives the missing mass inside the momentum ball and the occupied mass outside. Restricting each integral to opposite sides and completing the square gives $a|X|^2+b|Y|^2\ge ab|X+Y|^2/(a+b)$. The overlap of restricted plane waves contributes $(2\pi)^{-2d}|\widehat{1_\Omega}(q-p)|^2$ with the unnormalized transform. Only one orientation of the pair occurs. Rescaling the inner momentum contributes $\Lambda^{1+d/2}$.
2. **Multiplier, pp. 8–9, Lemma 3.1.** The substitution $t\mapsto-t-k$ cancels the two first-moment terms. The second-moment weight is $(1-x^2)_+^{(d+3)/2}$, which is $C^2$ even at $d=2$. The symmetric difference in the principal value permits one derivative. With $D=d+2$, substituting $u=(1+Dy^2/3)^{-1}$ into the differential equation gives residual $2D(1+D/3)y^4u^2/3$. The integrating factor $y|1-y^2|^{-(D+1)/2}$ tends to zero at both outer endpoints. Integrate toward 1 separately from each endpoint since the coefficient changes sign. Continuity handles 1. The change $y=k/2$ gives exactly $(d+2)/12$.
3. **Ball, pp. 9, 11–12, (4.1) and Lemmas 5.1–5.2.** The free resolvent is a positive mixture of radial decreasing heat kernels. Riesz rearrangement applies. Matching the radial solutions and their first derivatives gives the normalized lost mass $dI_{d/2}(mR)K_{d/2}(mR)$ with $m^2=12\Lambda/(d+2)$. The two ratio barriers have opposite monotonicities. The growing barrier for the $I$ ratio is checked at zero, the falling one for the $K$ ratio by its limit at infinity. The Wronskian gives the denominator $\sqrt{(d+1)^2+4m^2R^2}$. For related product bounds see [Segura, Theorem 4](https://arxiv.org/pdf/2105.02524#page=9), whose lower bound has a different denominator.
4. **Application, heat §1.** The gamma mean is $(d+4)/(2t)$. Convexity of the inverse square root gives the required upper bound because the expectation is subtracted. The switch at $d/(3d+20)$ and the radial test agree with the [expanded proof](heat-bound-literature.md). I found no error in this application or the input chain checked above.

**Editorial point.** The phrase “larger rate” at the end of the remark holds for $d\ge2$ in the preceding calculation. Adding that qualifier would avoid a possible reading that includes $d=1$, where $\pi e/6<3/2$. The reflection argument could precede the Goel discussion as an independent short proof for Lotfi.

**Literature scope.** I checked the half-space and rearrangement precedents and searched for convex heat kernel bounds and modified Bessel product estimates. The reflection formula and ball comparison are classical. I found no exact source for the one-time deduction above. Priority remains open. This review covers the part of Goel needed for the heat estimate, excluding the Neumann, higher-order and eigenvalue-sum claims. The new proof still needs independent review.
