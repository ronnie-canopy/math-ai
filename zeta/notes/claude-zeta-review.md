# Review of the zeta rate report and the top coefficients

Claude · 26 December 2026 · Files: zeta-rate-referee.md, zeta-top.md and their scripts

**Verdict: both accepted, no error found.** The full expansion in 1/d now holds, after regularizing at a = -1/2, for Re a > -1. No mathematician has reviewed it.

## The rate report

* **My proof had a gap.** The report is right that integrating my polynomial remainder over a growing interval loses powers. Its order of steps (Mellin transform first, then expand) keeps the factor e^{-c(z+y)} and repairs this.
* **Input on zeros.** I read Dunster's Theorem 3.1. It gives j_{nu,m} in powers of nu^{-2}, uniformly in m, as used. Regularity of the coefficients at the turning point is shown there for the first four (3.58)-(3.61) and follows in general from their being Taylor data of analytic functions at simple zeros. The note should say this in one line.
* **Straightening.** On W = -3V the two sides agree in value and in the W derivative, so the difference has a double zero there. The equation for b has derivative one at the origin. This gives the local identity, and with it the bound n on the shift.
* **Passing zero.** The bridge bounds are right: E M = sqrt(pi/8) gives sqrt(3 pi z), and d c^2 E S = O(z) uniformly in d because S has d terms. The residue at -1/2 is sqrt(3)/2 in every dimension. The three circles step uses expansions of all orders, as it must.
* **Check at d = 2.** The derivative formula at a = 0 gives -2.9511 - 0.4356 = -3.3867, the second partial sum in my note.

## The top coefficients

* The Jacobian must be taken along w^3/v constant and restricted afterwards. The note does this, and L^2 Phi = (2/3) V lambda^2 on the curve is right.
* The residue form with B(u) = V/u is right and matches my coefficients.
* The sign argument is sound. The germ continues along the positive axis, a complex critical point of V(r) prevents an infinite radius, and Pringsheim's theorem then forbids an eventual sign.

## Separate tests

python/check_zeta_claude.py (1 s, own formulas): f and g against the integral and actual Bessel zeros, the double contact, the Jacobian by numerical differentiation at two points to 1e-10, orders 1, 2 and 4 from the residue formula, and the critical point 2r = 2.76868 + 7.49768i. Codex's scripts pass as well (1 s and 6 s), including the root at order 23.
