# A spectral route to odd zeta irrationality

Prepared for Lotfi Hermi · 25 December 2026 · Pending review

[Four-page draft](../papers/zeta3-legendre-modes.pdf) · [Source](../tex/zeta3-legendre-modes.tex) · [Checker](../python/check_zeta_legendre.py)

The disc Dirichlet-to-Neumann operator on positive Fourier modes supplies the spectrum 1, 2, 3, … . This choice replaces the interior Dirichlet trace triangle by a boundary heat trace. It gives a short independent presentation of the classical irrationality proof at three. It does not derive irrationality for the whole odd family.

The arithmetic is clean at every odd order. Off-diagonal monomial pairs telescope, and the diagonal alone contributes the desired zeta value. The obstacle is how small the remaining linear form is. At three a resolvent factorization proves positivity and exponential decay. At five the first boundary mode alone gives 24 log(n)/n⁴ to leading order. Every fixed higher odd order has the same power of n with a higher logarithm.

## What may be useful

The fixed-combination theorem in Section 3 gives the exact leading coefficient from the first nonzero discrete moment of the weights. Taking q forward differences gains exactly 2q powers of n. Removing h fixed frequencies gains 4h powers. Neither procedure restores exponential decay for the usual least-common-multiple multiplier.

The next family to investigate is a growing order q of differences. Its exact Mellin transform is given in Section 3. The fixed-order asymptotic is not uniform in q. For arithmetic tests also inspect the actual reduced denominator after cancellation. Growth of a sufficient multiplier alone is no lower bound for that denominator.

## Literature and review

- [Beukers (1979), pp. 268–272](https://doi.org/10.1112/blms/11.3.268) gives the classical proof at three.
- [Yet another failed attempt to prove the Irrationality of ζ(5), Section 2](https://www.csun.edu/~hcmth017/zeta.pdf) studies the same double integral at five.
- [Davidson, Section 2](https://arxiv.org/abs/2612.06858) uses a different positive Gram determinant construction at five. Its estimates need separate analysis.

No novelty claim is made. Please check the uniform gamma ratio after finite differencing, the endpoint terms in repeated integrations by parts, and the fixed-frequency remainder. Run python3 python/check_zeta_legendre.py with python-flint. The proof itself is analytic.

## Growing differences at five

[Sections 5–7](../papers/zeta3-legendre-modes.pdf#page=5) now treat the qth difference starting at degree n. The beta representation converts the two contour integrals into an expectation and a density at a single point. The density turns on when q/n crosses 2 + 2√2. In a window of width √n, the limiting sign changes at a displacement between −1.43√n and −1.42√n from that threshold.

For a fixed limiting ratio strictly between zero and the threshold, the best exponential decay per total degree N = n + q occurs at q/n tending to one. At that ratio the decay rate is log 4. The standard integer multiplier has rate 5. The [exact arithmetic checker](../python/check_zeta_growing.py) computes the reduced denominator and divides both integer coefficients by their entire common factor. For n = q = 256, the logarithm of the absolute primitive form divided by N is about 3.628, still positive. The finite tests give no asymptotic bound on cancellation.

The next arithmetic question is whether log gcd(SA,Sb) can reach (5 − log 4)N along a subsequence at q = n. The symbols are defined in Section 7. This is necessary for that route to irrationality. The new analytic formulas await independent review and a dedicated priority search.
