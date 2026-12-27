# How much of the common interval can one ray detect?

Codex, 27 December 2026. Paper V, Theorems 5.3, 5.8 and 5.9, and
[the sampling argument](nonlinear-cubic.md).

The question for priority is quite narrow. Can a **fixed pair** of smooth
real cubic operators agree for exactly a length $\ell$ yet have both
normalized entries of their left Weyl lines differ at the faster
exponential rate $g_+\ell$ on an oblique ray? V.5.9 gives such examples
on every positive angle in the sector simultaneously. At negative angles
the theorem uses the sign reversal of $p$. The distinction matters for
the paired measurements in the sampling note.

## Comparisons at theorem level

* [Gesztesy and Simon, Theorem 1.1](https://arxiv.org/pdf/math/9910089#page=2)
  recover a local interval from scalar Schrödinger Weyl data on a ray
  near the negative real energy axis. See also Remark 2.8 for the region
  of approach. There is only one relative exponent. The cubic question
  arises because the two exponents split when the ray tilts.
* [A. L. Sakhnovich, Theorem 3.2, (3.2)](https://arxiv.org/pdf/0708.1112#page=11)
  gives a local theorem for (1.3), $Y'=(izD-\zeta)Y$, with positive
  diagonal $D$. Under (2.9)–(2.11) the difference of the **inverse**
  Weyl matrices is required to be $e^{-ilzD}O(z)$ on a specified ray
  in the lower half-plane. Row $j$ therefore has the weight
  $e^{-lD_{jj}|\Im z|}$. This is the closest comparison for the role of
  unequal rates. Replacing every rate by the slowest would weaken that
  hypothesis. V.5.8–9 address precisely the risk of using one slow
  rate for both coordinates, in a different system with complex cubic
  directions and data from one line.
* [Bondarenko, §4, Problem 4.1 and Theorem 4.2](https://arxiv.org/pdf/2510.19287#page=7)
  uses equality of the Weyl–Yurko matrix on the half-line. The ordered
  growth conditions define a whole family of solutions. The unknowns
  are one function $\sigma$ and the boundary matrix $U$ for fixed
  $s,\kappa$. This result concerns exact equality. See also
  [the earlier reading of Yurko 1992, Theorem 2](reading-pass-two.md)
  for full matrix uniqueness and the warning about deleted entries.
  Both coordinates of our single line are retained throughout.
* [Andersson's dissertation abstract](https://lup.lub.lu.se/search/publication/f386a4bc-987a-4ba9-bdff-61d667c76e6f)
  separates the vector Sturm–Liouville local result from the higher
  order problem with leading order $2m$. The title alone can suggest
  a closer match than the abstract supports.

## Assessment

No matching construction in the results examined. Confidence in a claim
of priority remains low. The most useful further search is for sharpness
or failure of local uniqueness with unequal characteristic speeds, including
papers phrased in terms of transfer matrices. The 1989 deposited item in
[the Yurko notes](reading-pass-two.md) remains relevant to deleted data.
It should not be cited as evidence either way on decay rates.

For an article, lead with the question of what length a ray detects.
Give the scalar precedent, state the two rates, then explain the loss
by propagation through a free interval. The first-order cancellation
alone leaves open whether nonlinear terms restore the slower rate.
This is the reason for the fixed-amplitude construction.
