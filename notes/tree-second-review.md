# Codex referee notes on the second tree correction

27 December 2026 · [Heat draft, pp. 26–30](../papers/heat-trace-bound.pdf#page=26) · 8947916048c94a60

## Mathematical assessment

I rechecked the first correction in the [earlier report](tree-operator-review.md) and extended the calculation by one order. This is self-review of a candidate proof. I have high confidence in the exact counting identities and the local coefficient calculation. The uniform remainder and summation should have an independent reader.

1. **Directed graphs.** In the source inclusion–exclusion proof the chosen sources cannot have arcs between them. This leaves exactly j(n−j) possible arcs out of them. The resulting reciprocal series has logarithm with coefficients given by cyclic kernel traces divided by the cycle length, with the linear term supplied separately.
2. **Airy window.** The real decay on the shifted contour follows from the cosine bound. The height 1/(1+x) keeps the cost of the horizontal shift bounded while allowing Gaussian moments to grow polynomially. At the next order retain both the fifth power in the phase and half the square of the first perturbation. Dividing the second coefficient by the Airy derivative at a zero gives −23α²/120. The shift of the first coefficient contributes a further 5α²/72 to the root displacement. The logarithm leaves 47/90 − 1/2 = 1/45. I found no need for a uniform expansion out to x of order 1/h².
3. **Summation.** The compact positive interval for τ matters twice. It bounds the polynomially weighted Airy sums and permits one logarithmic cutoff to control the trace tail by the half-power estimate. The omitted tail of order 1/n² is smaller than the new relative error of order 1/n^(3/2). The result gives no general coupling estimate for arbitrary Lipschitz functions.
4. **Independent check.** Marking an edge in a connected bicyclic graph recovers the exact second factorial moment of parking area without computer algebra. After conversion to ordinary moments, the coefficient of 1/n in the scaled second moment is 25/18. The Laplace coefficient gives the same value. This checks the coefficient function near zero without differentiating an error estimate only valid away from zero.

## Prior work

[Dovgal, de Panafieu, Ralaivaosaona, Rasendrahasina and Wagner, Theorem 4.12, equation (4.20)](https://arxiv.org/pdf/2009.12127#page=40) already give the fixed-index expansion through the linear term in epsilon. Set their amplitude to one and multiply our root by q to the power −1/2. Their Lemma 3.5 gives the generating function for simple acyclic digraphs. [Yao and Zeilberger, Theorem 2](https://arxiv.org/pdf/1806.02680#page=13) give the factorial moment for parking length n−1. I did not establish priority for the next term, the growing zero range or the transform expansion.

## Evidence and limits

[The checker](../python/check_tree_second.py) verifies symbolic identities, ten exact directed graph comparisons through five vertices and nineteen exact queue moment identities through twenty vertices. It tests four roots at five scales and the transform by an independent queue recursion.

The initial three-scale diagnostic for the third zero failed a comparison between the coarsest and finest errors. The absolute errors at h = 0.04, 0.02, 0.01, 0.005, 0.0025 were approximately 0.000142, 0.000237, 0.000160, 0.000090 and 0.000048. There is no monotonicity claim. Extending to the two smaller scales resolved the comparison. The following errors are the estimated coefficient of 1/n minus the predicted coefficient, after removing the leading and first-order terms.

| τ | Predicted coefficient | n = 128 | n = 512 | n = 2048 |
|---|---:|---:|---:|---:|
| 0.1 | 0.232028 | −0.02544 | −0.01223 | −0.00599 |
| 1 | 2.552999 | 0.05530 | 0.03145 | 0.01658 |
| 4 | 10.452771 | 1.19408 | 0.58909 | 0.29206 |

These floating calculations support the predicted error order. They do not certify the asymptotic theorem. The shared heat check passed and the PDF rebuilt without warnings.
