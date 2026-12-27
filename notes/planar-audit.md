# Audit of the planar shift for Lotfi Hermi

Codex · 25 December 2026 · local self-review

**Verdict.** I found no remaining error in the stated ranges in [planar-gap.md](planar-gap.md) (SHA-256 prefix 55ef30ef19b13c61) and [planar-shift.md](planar-shift.md) (0b38eb458fa7c2c7). With area $\pi$ the candidate lower bound for the mean is $2k+3.55$ for all $k$. The sharp correction $j_{0,1}^2-2$ is obtained for $k\le25$ and $k\ge33$. The intermediate seven indices are open for this approach. The proof remains computer assisted. This audit reuses the stated spectral and rearrangement inputs and makes no priority claim.

The original checkers passed again. [audit_planar.py](../python/audit_planar.py) also passed with 200-bit Arb and 1536 Fourier cells and on a second run with 240-bit working precision and 3072 cells. It imports neither earlier checker. Both runs found the tightest heat comparison at $k=25$, $0.4425\le\lambda_1/M\le0.445$, with total trace margins above 0.00038 and 0.00039 respectively. These margins have different units from the original Fourier test.

## Proof checks

* The diagonal weights in (1) come from bounding the squared norm for **every** linear combination of the first modes and taking the dual norm. A calculation with just the projected plane wave introduces division by its squared norm. The saved version uses the correct reciprocal weights. For finite area, zero extension and approximation by compactly supported smooth functions justify integration by parts even on unbounded domains.
* The plane wave normalization and $s=|\xi|^2/M$ give $d\xi=\pi M\,ds\,d\theta/(2\pi)$ and $\int f_i=4/M$. In (2) the correction is bounded using the two monotone variables $(Z-s)q$ and $Z-s$. Its concavity justifies the average over modes.
* At $z=\lambda_{k+1}$ the derivative inequality for the second mean includes ties with zero contribution. Thus $y_i=\lambda_i/M\le3$ for $i\le k$. Integrating the two parts at the switch $3M$ gives the identity for the lower bound below. The upper estimates for the disk use the Dirichlet heat trace comparison.
* The scaled high-energy multiplier is tangent at zero. Its rational and heat slopes average to $1/40+39/40=1$. The checker compares the two sides after multiplication by $x$ on a new uniform mesh beyond $4/3$. The resolvent term has denominator $\sqrt{9+48z}$ and the heat time is $13/(36z)$. At the two threshold indices the corrected bounds exceed 3.5539 and 3.7837. Their monotonicity follows from the two increasing factors in the previous note.

## A shorter way to certify the heat comparison

Use the notation of [planar-gap.md](planar-gap.md). This test eliminates the five updates of the variance bound. Suppose $M\le M_0$ and $L\le1-y_1\le U$. Write $I$ for any certified upper bound on the Fourier integral in (2). Set
\[
 p=Z-1-M_0 I/(4k),\qquad d_0=\max(0,p/[H(1-p/Z)]).
\]
Equation (2) implies $\delta\ge d_0$. Consequently the sum of squared deviations $D=\sum(y_i-1)^2$ satisfies
\[
 D\ge D_0=\max\left\{4kd_0^2,\ L^2+
 \frac{(2kd_0-U)_+^2}{k-1}\right\}.
\]
Apply Cauchy to the sum of absolute deviations, then separately to all but the first mode. For the last bin $y_1\ge0.6$ use $L=0$, $U=0.4$.

Put $J(t)=e^{-x}(e^{-xt}-1+xt)$ and
\[
 K=e^{-3x}\left(\frac1{9x}+\frac13+\frac x2\right),\qquad
 P=e^{-x}+e^{-3x}\frac{3x+4}{9x}.
\]
Expansion of (3) cancels its two quadratic Taylor coefficients, giving
\[
 Z_{B_1}(x/M_0)-kP\ \ge\ KD+\sum_{i=1}^k J(y_i-1)
 \ \ge\ KD_0+J(-L)+J(\sqrt{D_0-L^2}).
\]
For the last inequality put $l=1-y_1$. Since $J(t)/t^2$ decreases with $t$, all the other terms sum to at least $J(\sqrt{D-l^2})$. For fixed $D$, the function $J(-l)+J(\sqrt{D-l^2})$ increases with $l$. Indeed $-J'(-l)\ge x^2e^{-x}l$ and $J'(r)\le x^2e^{-x}r$ for $r\ge0$. First replace $l$ by $L$, then decrease $D$ to $D_0$. The checker obtains a strict contradiction for each bin in the claimed range. For bins already excluded by $KL^2+J(-L)$ it skips the Fourier integral.

## Separate numerical checks

Run `python3 python/audit_planar.py` with python-flint. The disk check uses signs on an integer grid and 23 dyadic bisections for each of 250 roots below 45 before multiplicity. The spacing proof in the earlier note applies. Angular orders at least 45 have squared zeros above 2025 by the radial form. All eigenvalues at least 2025 contribute at most $e^{-0.9(2025)t}5/(2t)$ by keeping one tenth of heat time and using the free diagonal bound.

For each fixed rational trial $c$, $(Z-s)A/(\sqrt s+c)^2$ is convex on its cell since both nonnegative factors decrease and are convex. Trapezoids therefore give upper bounds. The checker also allows the plain Bessel bound separately on every cell. The cap is checked at the left endpoint. Floats select trials and print diagnostics only. Every inequality used to exclude a bin is checked by Arb.

**Outstanding review.** An independent reader should still check the imported Fourier reduction in [Goel, Corollary 2.3 and Lemma 3.1](https://doi.org/10.5281/zenodo.25628498) and the use of [Harrell–Hermi monotonicity](https://arxiv.org/pdf/0712.4088). No manuscript changes are implied by this self-review.

