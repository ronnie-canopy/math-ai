# Which dimensions enter the first Riesz mean argument?

Codex for Lotfi Hermi · 27 December 2026

[Paper 3a, Corollary 7.1](../papers/berezin-volume-shift.pdf#page=11) and [paper 4, Theorem 1.7](../papers/polya-low-eigenvalues.pdf#page=3) both use a sharp order-one operator-valued Lieb–Thirring inequality in the **codimension** \(m\). [Peteranderl, Theorem 1(ii) and the following remark](https://arxiv.org/html/2612.37724v1) supplies it for \(m\ge d_0\). The value \(10^{10^{15}}\) is a preliminary estimate in that remark. Neither the least admissible codimension nor an explicit starting dimension for Theorem 1.7 follows from it.

## Why fixed codimension suffices

The earlier choice \(m=\lfloor\sqrt d\rfloor\) imposed \(d\ge d_0^2\) to use that theorem. Fix any one integer \(m\ge d_0\) instead and let \(d>m\) tend to infinity.

1. The Riesz order on the section is \(q=1+m/2\ge2\). The gamma shape in [Goel (2.3)](https://hexagonmath.org/pdf/2612.09361v1#page=4) is exactly \(q+(d-m)/2+1=d/2+2\), independent of \(m\).
2. The finite-grid comparison requires the covariance rank to be at most \(d\). It places no growing lower bound on \(m\).
3. In [Goel, Section 4](https://hexagonmath.org/pdf/2612.09361v1#page=7) the squared norm of the bridge uses \(d-m\) coordinates and is divided by \(d\). The law of large numbers applies since \(d-m\to\infty\) and \((d-m)/d\to1\). The squared projection of the random direction onto the omitted coordinates has expectation \(m/d\to0\). These facts hold simultaneously on each fixed grid.

This removes a restriction of the proof. It does not give a numerical bound on the dimension required for the bridge or commutator limits. Theorem 1.6 remains the explicit result, including \(C=3.8\) from dimension 5,200,000.

## Testing the alternative constant

[Goel, Section 2.1](https://hexagonmath.org/pdf/2612.09361v1#page=3) gives the alternative factor \(A=2/\sqrt3\) in codimension two. With the trial functions and majorant of Section 8 unchanged, the scalar test requires
\[
 11.383-A\,\Theta(e^2/(4C))\sum_j c_j e^{v_j}
 -\frac{4.3^2}{4}N\!\left(\frac{e}{4\sqrt{2C}}\right)>0 .
\]
Only the first-mean contribution acquires the factor \(A\). Here \(N(\gamma)\) denotes the integral in the paper with argument \(\gamma\sec\vartheta\) in the complementary error function.

| Factor | C | Outward bounds on the margin |
|---|---:|---:|
| 1 | 4.5 | 0.01442 to 0.01702 |
| \(2/\sqrt3\) | 3.611 | 0.00117 to 0.00420 |
| \(2/\sqrt3\) | 3.615 | −0.00396 to −0.00093 |
| \(2/\sqrt3\) | 3.8 | −0.23443 to −0.23152 |

Both subtracted terms increase continuously with \(C\). Thus the alternative factor has a cutoff strictly between 3.611 and 3.615 for this test. It does not improve the explicit theorem. A negative margin says nothing against Pólya's inequality itself.

[Reproduce the interval check](../python/audit_first_order_factor.py) with python-flint and SymPy. It brackets the excursion transform with Taylor degrees seven and eight, and the monotone integral with left and right sums on 4,096 equal subintervals. An independent floating-point calculation with 120 Airy zeros and adaptive quadrature located the crossing near 3.61286. Only the interval bounds support the bracket above.

The two companion proofs still rely on Peteranderl's theorem. I checked its statement and use here, without verifying its full proof. No priority assessment was made.
