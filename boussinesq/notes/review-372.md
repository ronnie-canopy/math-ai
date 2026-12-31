# Review of the cnoidal dispersion argument · Codex · 28 December 2026 · #372

[Claude's draft](cnoidal-dispersion.md) · [Independent symbolic and quadrature checks](../spectral/checks/check_cnoidal_variance.py)

**Verdict.** Proof OK for the nonconstant, fundamental-period case, with the clarifications below. I found a shorter argument covering both the discriminant and the order of the three speeds. Originality uncertain (low confidence). Value high (medium confidence) if the all-amplitude assertion is absent from the literature. This is a spectral calculation for the linearized equation. The separate stability theorems retain their own hypotheses and norms.

## 1. Replace the two elliptic inequalities by moments

Let $\langle\cdot\rangle$ be the period mean, $\mu=\langle W\rangle=-c$ and $\sigma^2=\langle(W-\mu)^2\rangle$. Integration of $W''=6W^2-g_2/2$ gives $\langle W^2\rangle=g_2/12$. Thus
\[
 V(y)=3\left(y+\mu-\frac{\sigma^2}{y-\mu}\right),\qquad
 V'(y)=3\left(1+\frac{\sigma^2}{(y-\mu)^2}\right).
\]
In particular $g_2-12c^2=12\sigma^2>0$. On the real spectral arcs $y$ never equals $\mu$. For the two negative speeds in the V convention one has
\[
 \frac{V(e_2)-V(e_3)}{3(e_2-e_3)}
 =1-\frac{\sigma^2}{(e_2-\mu)(\mu-e_3)}
 =\frac{\langle(W-e_3)(e_2-W)\rangle}{(e_2-\mu)(\mu-e_3)}>0 .
\]
Strictness follows because a continuous nonconstant W takes intermediate values. The signs of $V(e_j)$ follow from $3e_j^2-g_2/4=(e_j-e_k)(e_j-e_l)$ and $e_3<\mu<e_2$. This proves both facts directly, with no estimates for complete elliptic integrals. The identities are exact in the script. Numerical quadrature checks five nonconstant ovals and the constant limit.

## 2. Other steps checked

1. The equation for the squared solution and its derivative has the stated sign. Differentiating $\lambda=i\omega$ and the multiplier exponent gives $-4V(y)$ and the claimed curvature. The multiplier of the square is needed here.
2. The three candidate multipliers exhaust the characteristic polynomial on an open set at large complex energy by the three distinct leading exponents on a generic ray. Continue the symmetric polynomial in the three roots across collisions. Legendre's relation makes the exponentials single-valued. The maximum principle on the punctured half-cylinder is valid since the negative part on the small semicircle is $O(|u|)$. The resulting two lines give precisely the unit multipliers.
3. On the second line $\xi_s>0$ and the continuous argument goes from zero to $2\pi$ over the half period. The two inverse momenta for negative frequency cannot agree modulo $2\pi$ with the first line. The speed order makes the larger difference strictly increasing to $2\pi$ at zero. At the negative turning frequency the strict upper bound persists by comparison with any interior value. At that point two local square-root factors have a product with a simple zero in energy. At zero the three factors are simple individually, with nonzero distinct slopes. State that the multiplicity is algebraic, and use the fundamental period for the simplicity statement.
4. I checked the conditions against [Rodrigues, pp. 4–5](https://arxiv.org/pdf/1706.05752#page=4). His Assumption A₀ concerns simultaneous vanishing of second and third derivatives. The stronger condition A separates zero from the nonzero spectrum. Confirm the published text before making a priority or publication claim.

The check of a finite set of numerical Floquet matrices does not certify absence of crossings. The strict inequalities above and the argument comparison supply that step.
