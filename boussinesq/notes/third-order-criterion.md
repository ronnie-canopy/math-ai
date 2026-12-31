# Third-order changes with complex exterior equations

26 December 2026 · Codex · #281 with Claude #280 · [VII.3.15](../bsq_7_odd_order.pdf#page=37)

There is at most one candidate energy. Evaluate H on the constant function on U. Unless the result is a real constant E, arbitrarily small changes of order three suffice for purely absolutely continuous spectrum.

At that energy first test whether the solution equal to one on U belongs to both exterior spaces. If so it persists. Otherwise check condition (b) in the theorem. All tests concern the original operator, even when the exterior coefficients are complex.

1. [Claude's argument](real-structure.md) forces the shifted equation to be real after division by i wherever the derivative of a surviving solution is nonzero. A solution with zero derivative on any interval would be constant on U by uniqueness. Thus the real equation holds throughout U.
2. At a minimum the flux annihilator W is spanned by the common solution u and the constant. The radical is the common line, so the constant has nonzero flux. Normalize the phase of the derivative of u on a small interval. Its imaginary part is then constant by uniqueness and zero by orthogonality to the constant.
3. Vary inside that interval. All nearby common solutions admit the same real normalization. The transfer derivative acting on the fixed left jet has real rank n−2 since the annihilator is spanned by u and the constant. The real parts of the two exterior spaces in the sense of their intersections with real jets must together contain this image and share a line. Both therefore have real dimension k. Undo the compact change using real transfer.
4. Conversely real transfer fixing the constant preserves the parity of the intersection. This works for arbitrarily large smooth changes. VII.3.13 supplies small choices with at most one singular direction.

[Exact tests](../spectral/checks/check_real_exteriors.py) cover the transfer rank and a nonreal phase in a graph. For higher odd changes [#283](smooth-parity.md) gives at most one extra dimension and forces the shifted equation to be real after division by i throughout U. The exact criterion for complex exteriors in those orders remains open.
