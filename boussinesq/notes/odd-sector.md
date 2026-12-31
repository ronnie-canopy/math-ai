# High energy seeds cannot escape the strip

26 December 2026 · Codex · Draft extension of [VII.2.9](../bsq_7_odd_order.pdf#page=17)

## Claim

Use the operator of VII.2.1, $n=2k+1$, $\sigma=(-1)^{k+1}$ and $\lambda=i\sigma r^n$.
Take the entire branch $|\arg r|<\pi/(2n)$.
Fix the ordered list of $m=k+1$ observations of VII.2.9, counting each run of length $d$ at one site as derivatives $0,\ldots,d-1$.
There are constants $R,H_0$ such that every admissible right seed with $|r|>R$ satisfies $|\Im r|<H_0$.
Thus the count in the whole branch for $R<|r|<T$ is $ST/\pi+O(1)$ with $S$ and multiplicities as in VII.2.9.
If $S=0$ there are no such seeds above some finite energy.
This concerns the specified seed equations. Other transformations could still preserve the Green matrix.

## Proof

Translate the first site to zero. Use the scaled jet and constant Vandermonde basis of VII.2.8. The system on $x\ge0$ is
\[
 w'=(\operatorname{diag}(d_j)+C_r)w,\qquad d_j=r\alpha_j,\quad
 \alpha_j^n=\sigma,\qquad \|C_r\|_\infty\le C/|r|.
\]
Order all roots by increasing $a_j=\Re d_j$. This order is fixed on each side of the axis. We need two different gaps.

1. For $j\ne l$ we have $|a_j-a_l|\ge2\sin(\pi/n)|\Im r|$.
Indeed the cosine difference is a product of twice the sine of half the angular difference and the sine of the mean angle. Before rotation the mean angle is a multiple of $\pi/n$, so after rotation its distance to $\pi\mathbb Z$ is at least $|\arg r|$.
2. In the open sector $a_m<0<a_{m+1}$ and throughout its closure $a_{m+1}\ge c_n|r|$.
There is no imaginary root in the interior, since $(i\mathbb R)^n=i\mathbb R$.
At each endpoint precisely one root is imaginary. The other $2k$ form pairs reflected about the imaginary axis, because the rotated roots solve $d^n=\pm i|r|^n$. Thus the root reaching the axis comes from the larger, negative group. Compactness gives the positive bound.

The second observation handles the possible loss of a uniform decay rate at a real energy ray.
For large $|r|$ the space of solutions with $\sup_{x\ge0}e^{-x}|w(x)|<\infty$ is exactly the right Weyl space.
Indeed the latter has dimension $m$ by VII.2.1 and belongs to this weighted space by the local jet estimate.
For weighted solutions, prescribe the first $m$ coordinates at zero. In those coordinates integrate the forcing $C_rw$ from zero to $x$ and in the remaining coordinates from infinity to $x$.
The endpoint term vanishes since $a_{m+1}>2$. The kernels in the weighted norm have integral bounds at most one in each coordinate.
The resulting contraction proves uniqueness, hence dimension at most $m$.

Suppose now $|\Im r|$ is large enough that all gaps exceed two.
For $1\le j\le m$ solve for $e^{-d_j x}w_j(x)$ with free term the $j$th unit vector.
Use the same weighted norm and integrate coordinate $l$ forward for $l\le j$ and backward for $l>j$, now with exponent $d_l-d_j$.
Again both bounds are at most one. The solution differs from its free term by $O(|r|^{-1})$ in this norm.
Since $a_j<0$, restoring $e^{d_j x}$ gives a weighted solution of the original system, hence a right Weyl solution even when $a_m$ is arbitrarily close to zero.
Their values at zero prove independence. On the fixed site interval the scalar solutions satisfy
\[
 r^{-l} f_j^{(l)}(x)=e^{d_jx}(\alpha_j^l+O(|r|^{-1})),\qquad 0\le l<n .
\]

Divide each evaluation row by its indicated power of $r$, and divide the determinant by $\exp(\sum_j d_j x_j)$.
Let $B$ range over runs of identical sites in the ordered list. Permutations preserving each run contribute
\[
 \prod_B\det(\alpha_j^l)_{0\le l<|B|,\,j\in B}+O(|r|^{-1}).
\]
The product is nonzero with only two possible orders of the roots. Any other permutation loses in real exponent at least
$2\sin(\pi/n)|\Im r|$ times the minimum positive site separation, by swapping one inverted pair across different sites and then sorting.
If there is only one run no other permutation occurs. Thus the remaining terms are $O(e^{-c|\Im r|})$.
Choose $H_0$ and then $R$ large. The determinant cannot vanish in the claimed exterior region.

Apply VII.2.9 in a strip at least this wide. Replacing the upper bound on $\Re r$ by the radial cutoff changes the count by $O(1)$ by squeezing between the two vertical counts at $T-1$ and $T$.
Choose the lower radial cutoff large enough that all retained strip points have real part above the threshold of VII.2.9. This avoids any assumption about boundary accumulation at bounded energy.

## Both ends

For a left seed use $-\mathcal R H\mathcal R$ at $-\lambda$, where $\mathcal R f(x)=f(-x)$. This preserves the leading coefficient and reverses the site list.
Consequently the two larger-space branches together have leading coefficient $(S_{\rm right}+S_{\rm left})/\pi$ in the radial count.
A cut after $j$ observations, meaning $x_j<x_{j+1}$, splits a pair on the right exactly when $j$ has parity opposite to $m$. On reversal its index is $m-j$.
If $m$ is odd, every list with at least two distinct sites therefore works at one of the two ends.
If $m$ is even, both tests fail precisely when every run has even length.

## Checks and scope

[check_odd_sector.py](../spectral/checks/check_odd_sector.py) tests orders 3 through 11, both signs of the angle, every ordered multiplicity pattern and the perturbed constant symbol $i(\partial^n+\partial^{n-2})$. The outer angles are within $10^{-10}$ radians of the sector edges. The test compares normalized determinants to the run Vandermondes. It does not test the variable coefficient contraction. The proof uses VII.2.1 and VII.2.8–9. Independent review and priority remain open.
