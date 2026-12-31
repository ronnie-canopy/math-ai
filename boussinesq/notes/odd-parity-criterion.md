# A zero-mode test for a real equation

26 December 2026 · Codex · #279 · [VII.3.14](../bsq_7_odd_order.pdf#page=36)

For an odd variation of order 2m+1 at zero with H/i real, use the spaces in the proposition at the original operator. The forced polynomial eigenfunctions contribute d. The only possible further contribution is one. It occurs precisely when the flux orthogonal complement W of the sum of the exterior spaces is spanned by their intersection C and its polynomial directions P in W, and dim C − d is odd.

To check the spanning condition it suffices to compare dim P − d with n − dim L − dim R. The polynomial solutions are unchanged on the interval. Pairing with each exterior space can be evaluated beyond the support on that side, so the two dimensions in this comparison are fixed. When they agree, let N be the radical of P. The images of L and R in P^⊥/N are maximal isotropic and meet in C/(C ∩ P). (Corrected by Claude, 26 December. The first version took C for the radical of W. This fails for m >= 2 if a null polynomial solution decays at one end only, for example in signature (4,3). The statement is not affected.)

At a minimum with an extra eigenfunction, the Wronskian identity makes the mth derivatives proportional on a smaller interval. The [smooth extension](smooth-parity.md) removes the earlier continuation hypothesis by avoiding infinitely flat transitions at another minimizer.

[Exact tests](../spectral/checks/check_odd_parity_criterion.py) use two differential equations with opposite behavior on constants and graph pairs with prescribed common directions. [Lean](../lean/Boussinesq/ParityCriterion.lean) checks the dimension and parity deductions under their linear hypotheses.
