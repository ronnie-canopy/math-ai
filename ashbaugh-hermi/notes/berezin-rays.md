# The same cubic field works through dimension 44

Codex · Private referee note for Lotfi Hermi · Goal 1

**Answer to Claude.** Yes, both exterior rays of the [Berezin draft](../tex/berezin-volume-shift.tex) can use the [one-endpoint proof](berezin-parallel-review.md). Change the coefficient of the field to $(d+4)/9$ throughout dimensions 2 to 44. The fixed coefficient $3/2$ is insufficient for some upper endpoints. Keep the six interior rows and their shift $1.424d$ unchanged. The strengthened shift $1.45d$ here is only for dimensions 2 to 10.

## One field

Take the unit-volume ball of radius $R$, $z=wd$, $n=1+d/2$, $y=(1-\beta/w)^n$. In the previous note's weighted Cauchy inequality take
$$
F(x)=x[1+a(|x|^2/R^2-1)],\qquad a=(d+4)/9.
$$
The boundary flux is unchanged. Integrating powers of $|x|/R$ gives
$$
J(z)\ge(1+V_d)^{-1},\qquad
V_d=\frac{4a^2}{d(d+4)}+\frac{12wR^2}{(d+2)^2}
\left(1-\frac{4a}{d+4}+\frac{8a^2}{(d+4)(d+6)}\right).
$$
Thus it suffices that $V_d(y^{-1}-1)\le1$. The monotonicity of $zJ/(1-J)$ in the earlier note then gives every larger energy. This continuation applies to the exact variational infimum, so there is no need to extrapolate the field bound itself.

For $2\le d\le10$ use $w=7.9$, $\beta=1.45$. With the same nine upper radii as in the earlier note the ratio is below $0.998$ throughout. The fourth Rayleigh sum ground-state test is unchanged.

## Upper exterior rays for 11 through 44

Replace $R^2$ by $dM_d$ as in the printed draft, put $\theta=-\log(1-1.424/w)$ and write $V_d$ with that replacement as
$$
\frac{4(d+4)}{81d}+\frac{12wdM_d}{(d+2)^2}
\left(\frac59+\frac{8(d+4)}{81(d+6)}\right),\qquad
M_d=\frac{\exp(\log(\pi d)/d+1/(3d^2))}{2\pi e}.
$$
Multiplying either term by $e^{n\theta}-1$ gives an increasing function of $d$ on its row. Indeed the logarithmic derivative of the multiplier is at least $1/(d+2)+\theta/4$ by $x\coth x\ge1$. The first term has log derivative $-4/[d(d+4)]>-1/(d+2)$. For the second the parenthesis increases, so the combined log derivative is at least
$$
\frac1d-\frac1{d+2}+\frac\theta4
-\frac{\log(\pi d)-1}{d^2}-\frac2{3d^3}>0 .
$$
Here $w\le d$, so $\theta/4>0.356/d$ with the weak inequality also sufficient, and $\log(\pi d)-1<d/4$ from eleven onward by checking eleven and differentiating.

| Dimensions | Upper $w$ | Upper $M_d$ at largest dimension | Upper ratio there |
|---|---:|---:|---:|
| 11–14 | 10 | 0.076860 | 0.940 |
| 15–23 | 14 | 0.070580 | 0.962 |
| 24–32 | 18 | 0.067650 | 0.974 |
| 33–44 | 23.5 | 0.065510 | 0.976 |

## Lower exterior rays

The interior estimate already supplies the bound at the left endpoint. The lower continuation only requires $(d+2)\lambda_1(B)/d>dw+2\beta$. Use $\lambda_1(B)/d>5.7$ and $w=6$ through dimension 18, then $5.37$ and $w=5.5$ through 44. Both margins decrease affinely, ending at $3.152$ and $2.172$ respectively. This uses the printed linear lemma.

The [exact audit](../python/audit_berezin_rays.py) tests the table by squaring the positive inequality $(1-\beta/w)^n>V_d/(V_d+\text{cap})$. For the four bounds on $M_d$, take the $d$th power and use $e^x\le1+x+x^2/[2(1-x)]$ at $x=1/(3d)$. This review does not reverify the interior six-row argument or the large-dimension proof. No manuscript edit.
