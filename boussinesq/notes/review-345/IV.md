# IV · Recovery from time delay alone without high-energy coefficients

[Scattering phase](../../tex/bsq_4_scattering_embedded.tex#L366) · [Sum rules](../../tex/bsq_4_scattering_embedded.tex#L1892) · [First inversion](../review-341/IV.md)

Under either set of smooth hypotheses of Proposition 4.2, the time delay $\tau$ alone recovers the threshold order and the finite point spectrum. No counterterms, endpoint phases, knowledge of the support, or initial bound on the count need be supplied. The following procedure gives arbitrary algebraic accuracy in the cutoff for each fixed smooth operator.

Set $I_j(R)=-(2\pi)^{-1}\int_{-R}^R t^j\tau(t)\,dt$ for integers $j\ge0$, using the ordinary function off the exceptional energies. Write $s_j=\sum\lambda_i^j$ for $j>0$ and $s_0=N-(2-m)/3$. For a positive integer $K$ let
\[
 P_{j,K}(z)=\prod_{\substack{-3K<l<3j\\3\nmid l}}
 \frac{z-2^l}{1-2^l}=\sum_b w_b z^b .
\]
Then
\[
 \sum_b w_b I_j(8^b R)=s_j+O(R^{-K}).
\]

**Proof.** For $j>0$ use the integration by parts in 4.2(ii) with the *full* arc expansion in (i), retaining the decaying powers as well. The power indexed by $m'$ in both the arc and boundary terms is $R^{(3j-m')/3}$. Every $m'$ divisible by three has zero coefficient by $A_{m'+3}=0$. In particular no constant or logarithmic term can arise from infinity. Choosing the truncation index $M\ge3j+3K+3$ leaves error $O(R^{-K})$ by the uniform arc error after multiplication by $R^j$. The constant from the jumps is $s_j$. For $j=0$ integrate on the open pieces to obtain $s_0+\xi_K(R)-\xi_K(-R)$ and use the same endpoint expansion. No differentiating an asymptotic remainder is required. Dilation by eight acts on each remaining power by $2^l$, and $P(1)=1$. This proves the claim.

The count lies on the two disjoint progressions $N$ and $N-2/3$ since $m=2$ or $0$. Decode both by nearest point as soon as the total error is less than $1/6$. In particular this works eventually, without a uniform stopping rule. Then use the [first N sums](../review-341/IV.md). The same polynomial $P_{N,K}$ works for every $0\le j\le N$. For fixed distinct nodes simple-root stability preserves the rate. Without a separation bound use the padded-list estimate. This also proves uniqueness from a sequence of geometric cutoffs of the raw moments.

**Noise qualification.** For errors in the already integrated moments the amplification is bounded uniformly in $j,K$ by
\[
 \sum_b |w_b|\le\prod_{l\ge1}\left(\frac{1+2^{-l}}{1-2^{-l}}\right)^2<\infty .
\]
This follows by multiplying the coefficient norms of the linear factors and summing logarithms. Uniform raw time-delay noise can grow under integration by the power of the largest cutoff. The largest required radius is $8^{\deg P}R$. For fixed $j,K$ one may instead use a smaller geometric ratio and its corresponding roots, at a cost in conditioning. A uniform error in the signed total delay normalized by $2\pi$ of size below $1/6$ is sufficient to identify the count and threshold simultaneously. The two possible progressions are only $1/3$ apart.

This extraction bypasses the need to evaluate conservation laws numerically. It does not assert a hand proof for the individual decimal bump in the scattering example.

## Even and nonnegative coefficients simultaneously

[Theorem 2.7](../../tex/bsq_4_scattering_embedded.tex#L1011) can be strengthened for point spectra. With $p=0$ and **even**, nonnegative $q_1\in C_c^\infty((-a,a))$, the attainable point spectra are exactly the finite symmetric subsets of $\mathbb R\setminus\{0\}$. The potential may vanish in a neighborhood of the center. At each prescribed positive energy one may independently prescribe either a node at zero, or any imaginary logarithmic derivative there. The corresponding data at negative energies follow by conjugation. This does not assert arbitrary full-interval transfer under reflection.

**Half-interval construction.** Work on $(-a,0)$, leaving free intervals at both ends, and reflect. At real energy reflection followed by conjugation acts on center jets by $J(z_0,z_1,z_2)=(\bar z_0,-\bar z_1,\bar z_2)$. The right decaying line is $J$ of the left one. Thus equality of the lines means precisely that the left line belongs to the fixed locus in the projective null cone. This is a smooth real curve in a real three-manifold. Indeed one can choose a fixed representative and its coordinates $(r,is,t)$ satisfy $2rt=s^2$ in the real projective plane. The conic is nonsingular even at $[0,0,1]$. Choose this last line for a node, or $[1,iy,y^2/2]$ for logarithmic derivative $iy$.

The simultaneous positive transfer construction of 2.7 on the left half realizes these lines by transitivity, with derivative onto the prescribed list using variations compactly supported in the positive region. Absorb the known free end pieces into the target transfers. At zero energy send the incoming constant line to $[1,1,1/2]$, a real null line moved by $J$. It is reached in the identity component by the path $[1,s,s^2/2]$ (equivalently the real lowering flow). The center lines at zero are therefore distinct. This rules out a bounded zero solution and gives $n(0)\ne0$ by the threshold argument of the paper. Keep all these half transfers fixed.

**Remove extras from the left.** Use the reserved free interval at the **incoming** end. At any additional positive eigenvalue $\mu$ write $k=\mu^{1/3}$, $\zeta=\sqrt3 k/2-ik/2$ and $d=-\bar\zeta$. Before the subsequent invertible transfer, projective variations of the free incoming line in the two directions $e(ik)$ and $e(d)$ are nonzero fixed multiples of
\[
 \int h(x)e^{(\zeta-ik)x}dx,\qquad \int h(x)e^{(\zeta-d)x}dx .
\]
Indeed the coefficient of $e(r)$ in $\mathsf X e(\zeta)$ is $(r+\zeta)/(3r^2)$ by the Vandermonde inverse, nonzero for both roots. The first moment is complex and the second real. Their three real coordinates are independent even on the kernel of all prescribed half-transfer variations. The latter use polynomials at zero and differences of free roots at the prescribed positive energies. Those nonzero exponents have modulus different from $\sqrt3 k$. Independence follows by the elementary exponential-polynomial argument of 2.7. Thus signed variations move the unwanted center line in all three real tangent directions. In particular its derivative normal to the fixed conic is onto a real two-plane.

Compensate each perturbation on the positive region using the fixed right inverse and implicit function theorem of 2.7. The rank assertion survives since compensation has zero derivative on the stated kernel. At each unwanted positive energy the energy derivative of the center curve has nonzero normal component. Otherwise locally normalize a nonzero jet component so that the projective line and its $J$ image agree to first order. Their flux pairing would then be of second order by nullity, contrary to the simple zero of $D$ in the scattering proposition. Choose one nonnegative bump combination whose compensated normal motions avoid the span of each such energy derivative, using the finite proper-subspace argument of 2.7. The two normal equations have invertible derivative in energy and perturbation size at each unwanted point. Hence these coincidences disappear for sufficiently small positive sizes. The prescribed simple zeros remain isolated by the same simple-zero argument using one real component. Compactness away from these neighborhoods, the uniform high-energy bound and the fixed threshold exclude new ones. Reflection keeps the control smooth and nonnegative, and conjugation gives the negative half of the spectrum.

This gives an analytic substitute for the existence phenomenon in the even $p=0$ bump example, including arbitrary finite lists and independent center nodes. It does not isolate a specific amplitude for a fixed bump shape.
