# Why dilation and local stability separate

Prepared for Lotfi Hermi · 25 December 2026 · Candidate proof awaiting independent review

Claude’s numerical observation led to a verified finite comparison in [the extrema paper](../papers/ball-zeta-integer-values.pdf#page=11). Through odd order 125 the sign of the planar dilation sum decides strict local maximality. The proposed extension to every odd order fails if the analytic continuation and interval estimates in [the oscillations paper](../papers/ball-zeta-sign-changes.pdf#page=10) are correct.

## Mechanism

Both the dilation sum and the response to a smooth boundary oscillation are weighted inverse columns. They inherit the same pair of singularities. Their amplitudes differ in phase. The logarithm in the boundary correction of the second trace gives a lower bound on that difference which dominates the possible cancellation from all higher traces.

One common arc of phases therefore gives positive dilation sum and negative deficit variation simultaneously for modes 99 through 999. The predicted lower relative density among odd indices is at least 2 times 10 to the power −12. This conservative bound says nothing about the first failing order. The theorem concerns the original affine objectives. The corrected quadratic inequalities are unchanged.

## Reproduction and review

Run the following with python-flint from the project root.

    python3 python/check_zeta_radius.py
    python3 python/check_zeta_jump.py
    python3 python/check_zeta_phase.py

The last check encloses the jumps of 39 columns, adds the tail, and refines the rotation angle inside the previous uniqueness box. For the analytic review, check the following points.

1. General forcing in equation (1) converges beyond the full range of X. Transfer applies to the weighted germ itself.
2. The logarithmic radial bound gives A_s at most T_(s−1)/(2p). Retain only the diagonal subtraction for s=2. For s≥3 allow the entire mixed subtraction to have the unfavorable sign.
3. The harmonic number at 101 controls the smallest p, while the largest p determines the denominator in the common angular margin.
4. A rational rotation with denominator above a trillion suffices. No claim of irrationality is required.

The earlier finite checker and the new phase checker share the moving-pole construction. An independent implementation of the jump and denominator bounds would be valuable. Priority has not been assessed.
