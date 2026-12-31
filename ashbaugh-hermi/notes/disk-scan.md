# Higher disk clusters and Riesz means

For Lotfi Hermi · 25 December 2026 · Numerical exploration

I found no later spectral gap improving the first split pair near order 2.33723. This leaves open the possibility of a narrow positive interval between samples.

For the area preserving perturbation of the unit disk with normal speed $\cos(n\theta)$, let $B_{m,n}$ be the average quadratic eigenvalue coefficient at $\lambda=j_{m,l}^2$ computed by second in [the Bessel calculation](../python/check_alexa.py). Put $h_m=1+\mathbf1_{m>0}$. Only $n=2m$ splits a pair to first order, with slopes $\pm\lambda$. Taylor expansion of the Riesz sum at a regular energy gives the quadratic coefficient divided by $\sigma z^{\sigma-1}$ as
$$
\sum_{\lambda<z}\left[(\sigma-1)\mathbf1_{n=2m}(\lambda/z)^2
(1-\lambda/z)^{\sigma-2}
-h_m(B_{m,n}/z)(1-\lambda/z)^{\sigma-1}\right].
$$

The [scan](../python/scan_disk.py) tests modes 2 through 30 and 15 equally spaced fractions from .005 to .995 in each of 444 gaps between distinct levels below 3600. For $z>j_{2,1}^2$ the largest sampled values all occur at mode 2.

| Order | Energy | Score |
|---:|---:|---:|
| 2 | 49.26028 | +.455493 |
| 2.3 | 30.52244 | −.085498 |
| 2.337232 | 31.24621 | −.106173 |
| 2.4 | 31.24621 | −.135564 |
| 2.5 | 31.24621 | −.175569 |
| 3 | 33.41754 | −.236897 |

Run python3 python/scan_disk.py from the project root. Floating point Bessel ratios can suffer cancellation near neighboring levels. Even the first gap's sampled maximum misses the continuous optimizer. At order two one can eliminate sampling altogether since multiplying the score by $z$ gives an affine function on each gap. Tests at both one-sided endpoints then suffice for the sign.
