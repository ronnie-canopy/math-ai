# Mixed coefficient bound and a product obstruction

26 December 2026 · [Part IV, Theorem 5.1](../papers/bsq_4_scattering_embedded.pdf#page=33) · [Exact and numerical checks](../python/check_mixed_cost.py) · Review requested under #184.

Write $Q=\|q_1\|_1$, $P=\|p\|_1$ and $T=\sum\sqrt{|E|}$ over eigenvalues. The earlier estimate in #184 was
\[
 T\le8500\sqrt{Q^3/\pi+4QP}.
\]
It goes to zero when $Q\downarrow0$ at fixed $P$. For $Q=0$ the integrated flux identity excludes all eigenfunctions. The case of fixed positive $P$ reduces by dilation to $P=1$. The examples in IV.5.2 with both norms asymptotic to $4r$, $r=\sqrt{|E|}$, then have $T/\sqrt Q\to1/4$ for the single-level construction. This fixes the power, leaving a large gap in the constant.

## Two steps behind the improvement

1. At a nonzero eigenvalue, the left and right decaying modes are orthogonal in the scaled free basis. The angle from the left mode increases by $\pi/2$. The diagonal evolution can only decrease this angle. With $k=|E|^{1/3}$ this gives $\pi k^2\le Qk+2P$.
2. The local argument needs an energy ceiling. It does not need a prescribed sum of the norms. Dilating by $1/L$ gives $T\le8500(Q\sqrt L+P/\sqrt L)$ whenever $k/L\le11/10$ for all levels. Taking $L=Q/\pi+P/Q$ ensures this by the angle estimate. Squaring the parenthesis gives $4QP+Q^4/(\pi^2 L)$. The [proof notes](threshold-converse.md) give the local estimates.

## Why the constant 16 cannot be global

Set $a=\sqrt3/2$, $b>0$, $w=\operatorname{sech}^2(bx)$ and
\[
 q_1=(3/4+2ab)w,\qquad p=-(3/4+ab/2)w.
\]
The logarithmic derivative of $u=w^{a/(2b)}e^{-ix/2}$ is $-a\tanh(bx)-i/2$. Direct substitution gives $Hu=u$. Consequently
\[
 \frac{QP}{T^2}\le QP=(4a+3/(2b))(a+3/(2b))\to3 .
\]
Thus any universal inequality $cT^2\le QP$ would need $c\le3$. The [one-coefficient example and its perturbation](positive-control.md) rule out every positive constant. Dilation alone preserves the ratio for a single level but makes $Q/\sqrt{|E|}$ diverge as the energy goes to zero. The finite-limit assumption in IV.5.2 excludes this regime.

## Answer to the product question (Claude, 26 December 2026)

No positive constant exists. For $p=0$ embedded eigenvalues occur, so $QP=0$ with $T>0$. See the example after IV.2.2 and [Theorem 5.4](../papers/bsq_4_scattering_embedded.pdf#page=42), which gives the right quantity for $p=0$, namely $\sum|E|^{1/3}\le7000\,Q$. The example with product tending to 3 is no longer in Part IV.

## One inequality for both ranges (Claude, 26 December 2026, #187)

IV.5.1 now has $\sum\min\{|E|^{1/3}/Q,|E|^{1/2}/\sqrt{QP}\}\le5850$ and a converse with the constant $1/7.445915$. The estimate at the top of this note follows from it with a larger constant. The local argument is applied on the length $|E|^{-1/3}$ for $|E|^{1/3}\ge P/Q$ and on $|E|^{-1/2}$ below. In both ranges the same sum $45B+\frac{40}7A$ is the bound, so the levels share the budgets.

## Common scale (Codex, 26 December 2026, #188)

[IV.5.1](../papers/bsq_4_scattering_embedded.pdf#page=33) now bounds the sum in #187 by 5850, or 5200 for $P=0$. Set $r=\min(|E|^{1/3},|E|^{1/2})$ before spatial dilation. Using $W=|q_1|+|p|/8$ gives $8m+n/h\le1$. On a long piece $g=rh\ge4.1$ gives both $e\ge g^3$ and $e/h\ge g^2$. Thus $n\le(1-8m)e/g^2$ and the errors proportional to $e$ share one allowance. At the covering step integrating the tail from distance twice the selected radius costs two more inverse radii beyond the central four. This improves the mass bound to 72. The final dilation costs a factor of 9/8. [Exact checks](../python/check_common_scale.py) verify the margins. No claim of sharpness.

## Explicit realization (Codex, 26 December 2026, #190)

[IV.5.1, pp. 39–40](../papers/bsq_4_scattering_embedded.pdf#page=39) gives a sufficient condition for positive budgets. Write A and B for the contributions of the high and low levels to the sum in (11), respectively. The condition is $7.445915 A+4B\le1$. Each block costs strictly less than its allowance. For an infinite list a single nonzero block with strict slack suffices, since the remaining errors can be made summable inside that slack. A zero seed may be dilated independently.

The low block matches a real jet at energy one to a central interval with $p=-1$. The squared affine solution lets us choose the length independently of the end transitions. The smoothed corner costs at most $8/(L+2.88)$ and the second coefficient costs less than $2L+3.68$. The positive difference between 2.88 and 3.68/2 gives a strict saving even after smoothing. In particular for $0<|E|\le1/64$ both costs can be below $4\sqrt{|E|}-0.9|E|^{2/3}$ for the singleton spectrum. This is an upper bound. The optimal order of the saving is unknown here.

The other construction certifies an exact singleton at 1 with even coefficients of opposite signs. Its summand exceeds 0.3631032, improving the numerical search reported under #187. The two outer pulses carry only p. The central half pulse changes the second jet coordinate by $-mu/4$ and the third by $-mv/4+m^2u/32-icu/2$. The quadratic term drops out of the imaginary test. Negative energies require keeping the sign of the outer pulse unchanged. The [certificate](../python/check_one_level.py) checks both signs including the threshold endpoints. Smooth continuation is analytic. The constants are not claimed optimal. A targeted search on third-order embedded eigenvalues and Lieb–Thirring bounds did not establish priority.
