# IV · Optimal finite data for the time-delay sums

[Sum rules](../../tex/bsq_4_scattering_embedded.tex#L1892) · [Counting estimate](../../tex/bsq_4_scattering_embedded.tex#L1605) · [First review](../review-338/03.md)

The Hankel proposal can be cut to **exactly N positive moments** if the count is known. If only $N\le M$ is known, use the first $M$ and pad by zeros. With $s_j$ the regularized sums in (ii),
\[
 \prod_{\ell=1}^M(1-\lambda_\ell z)
 =\exp(-\sum_{j=1}^M s_j z^j/j)\pmod {z^{M+1}} .
\]
Reverse the polynomial with degree $M$ and discard roots at zero. This follows immediately by logarithms. The threshold jump affects the count, so use the integer part of the support bound if its order is unavailable.

**Stability and sharpness.** On a bounded energy set, perturbing each moment by at most $\epsilon\le1$ changes each coefficient by $O_M(\epsilon)$ with constants depending also on the energy bound. On the boundary of the union of radius $C\epsilon^{1/M}$ disks about the original roots, the original monic polynomial has modulus at least $C^M\epsilon$ while the perturbation is smaller. Enlarge the radius slightly to avoid tangencies. Rouché component by component gives a matching within $O_M(\epsilon^{1/M})$. Separated roots give Lipschitz stability by retaining all other factors. If count is unknown this matches padded lists, without stable threshold detection.

Choose a monic degree $M$ polynomial with distinct real roots and change its constant term slightly. Its roots remain simple and real. The first $M-1$ sums agree. Translate both lists to a common nonzero center and shrink by a factor $h$. The first discrepancy is exactly of order $h^M$ and the matching distance is of order $h$. These are admissible lists by the exact prescription theorem (no uniform coefficient bound claimed). This proves both minimality for initial sums and optimality of the exponent. The perturbation statement concerns the extracted sums, without a claim about truncation error in the measured time delay.

The computer proof after the scattering proposition isolates a root in a prescribed tiny box for a particular bump. The analytic construction later in IV already proves existence for arbitrary finite lists. It cannot certify that box. Keep the certificate if keeping those decimals.
