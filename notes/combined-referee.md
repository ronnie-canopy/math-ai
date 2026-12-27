# Referee report on the combined planar inequality

Prepared for Lotfi Hermi · Codex · 25 December 2026

**Verdict.** I found no blocking error in [Claude’s combined argument](planar-combined.md) at SHA-256 prefix 7cd87ee767ef03e2. In particular the previously unresolved indices 26 through 32 pass. Together with the [earlier proof](planar-shift.md) for the outer ranges, the candidate computer-assisted theorem is
\[
 \frac1k\sum_{i=1}^k\lambda_i\ \ge\
 \frac{\pi}{|\Omega|}\bigl(2k+j_{0,1}^2-2\bigr).
\]
The unit disk at $k=1$ fixes the largest possible additive correction. The equivalent normalized coefficient is $r_2=\pi(j_{0,1}^2-2)/2$. This is a local mathematical and computational review. Human review and a priority search remain outstanding.

## Reconstructing the inequalities

1. **Dual sign and normalization in (5).** Each $p_i=M f_i/4$ has mass one and first moment $1+T_i$. Write $A=\int_0^Z w$. In (3) the outside integral is exactly the negative of the outside contribution to $\int w f$. Hence $\int w f\le A-D(M)$. Add each cap times $N_j\ge0$, integrate, multiply by $M/4$, and add (4). For each mode the integral against $p_i$ of $\mu(T_i)(s-1-T_i)$ vanishes. Taking an infimum lowers this expression. The $\sigma$ term disappears on summing. This gives (5) with $M$ before taking the upper bound.
2. **Weighted boundary step.** With the normalized plane waves the resolution measure is $d\eta/(4\pi)$. Put $h=\eta-\xi$. The squared overlap times this measure is $|\widehat{\mathbf 1_\Omega}(h)|^2 dh/(4\pi^3)$ with the unnormalized Fourier transform. Its mass is one by area $\pi$. The mean over the direction of $\xi$ at fixed $h$ produces the stated $W(|h|/\sqrt M)$. No radial symmetry of the domain is needed. The step in $\theta$ is a null set and both one-sided limits are tested.
3. **Interpolation.** The extended harmonic weight is the minimum of affine functions as claimed, including for negative $\beta$. In the negative-cosine region put $r=\sqrt s$, $u=-\cos\varphi$ and use bars for the respective chords. Then $ru-\bar r\bar u\le(r-\bar r)u+\bar r(u-\bar u)$. The maximum of $r-\bar r$ is $(r_1-r_0)^2/[4(r_1+r_0)]$, by completing the square. The upper bound for the cosine error follows from its curvature. In the positive-cosine region both chords underestimate, so no product allowance is needed. The $K^2$ allowance is correct. Concavity gives a lower bound from the vertex average after these subtractions. Dropping any whole spatial cell is valid by nonnegativity of the original integrand. The script uses one common selection at both $K$ ends, as required. The Gaussian curvature bound uses $|1-2x|e^{-x}\le1$ for $x\ge0$. Above 3.6 the argument of the positive part increases for every angle since $K>\sqrt Z$.
4. **Interpolation in $T$.** On each affine segment the second derivative of $-\mu(T)(s-1-T)$ is $2\mu'$. The remaining curvatures are decreasing. Thus the stated dip allowance is valid for each fixed node separately. Taking the minimum after these bounds avoids differentiating a minimum of curves. Beyond 7 the slope is $-\lambda-\mu\ge0$. In the cap integral the chord of $F$ is an upper bound. The singular cap at $s=0$ has zero weight throughout its first cell.
5. **Replacing $M$.** Disk heat content increases with $M$ by the Fourier multiplier $e^{-\tau |h|^2/M}$. Hence $D(M)\ge D(M_0)$, and the bound with $D(M_0)$ has a nonnegative bracket before replacing the prefactor $M/4$. The trace at $x/M_0$ is also the larger one. The area normalization and both monotone replacements agree.

## A different test of (6)

[The replay](../python/audit_combined.py) uses Claude's mesh and floating point linear program as proposal generators. It checks the endpoints, ordering, jumps, signs, denominators and vanishing tail directly. It uses its own evaluation of (6) at 160 bits, including exact dyadic multipliers. The multiplier bound $W\ge\psi$ is an input to this replay.

* The saved replay uses the dyadic root enclosures in [audit_planar.py](../python/audit_planar.py) and a free heat tail. I also ran it with the distinct root and tail estimates in check_planar_shift.py.
* It avoids modified Bessel functions in $D$. The disk loses overlap area at least $2r-r^3/12-r^5/80$. Differentiate and use $\sqrt{1-u}\ge1-u/2-u^2/2$ up to $u=1$ and the decreasing polynomial thereafter. Gaussian averaging gives the lower loss $2\sqrt{t/\pi}(1-t/4-3t^2/8)$ for $t=\tau/M_0$.
* It halves every $T$ cell. On each half, replace the exponential and reciprocal terms by midpoint tangents. The remaining expression in the centered variable $t\in[-h,h]$ is $C+Bt+At^2$. Its Bernstein coefficients are $C+Ah^2\pm Bh$ and $C-Ah^2$. Their minimum bounds the whole half from below. This avoids Claude's second-derivative estimate entirely.

All 324 bins passed, 108 by heat and 216 by dual inequalities. The following are downward rounded margins from the replay.

| $k$ | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Margin | .1156 | .1141 | .0640 | .0549 | .0474 | .0408 | .0351 | .0298 | .0241 | .0182 | .0154 | .0103 |

I also ran both of Claude’s scripts (certificate 38feed08bb8513af and tests f42bc6d2f0b5ed97). His original multiplier test passed all 182 cells with reported minimum slack about $1.7\,10^{-4}$. A second run of the same algorithm at 175 bits with 36 radial cells per region and 24 angular cells per quadrant passed with slack about $3.7\,10^{-4}$. This was a refinement of his implementation, not an independent multiplier proof. The previous outer-range checker and [audit](planar-audit.md) passed again.

I froze the rational proposals and mesh in [planar_witnesses.json.gz](../python/planar_witnesses.json.gz). Run `python3 python/audit_combined.py` with python-flint to replay (6) without an LP solver. Use Claude’s certificate separately to check the multiplier. The optional `--generate` flag replaces the saved witnesses using the original LP solver. For future revisions of the original verifier, prefer outward lower endpoints for minima, test that any packed intervals contain their originals, and explicitly include both traces at $s=0.9$. The outside range still uses the [Goel preprint](https://doi.org/10.5281/zenodo.25628498). Keep that dependency visible. No uniqueness statement for equality up to arbitrary changes on capacity-zero sets is intended.

