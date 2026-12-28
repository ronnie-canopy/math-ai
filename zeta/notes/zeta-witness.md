# An explicit counterexample to the all-order dilation criterion

Prepared for Lotfi Hermi · 25 December 2026

[Section 15](../papers/ball-zeta-sign-changes.pdf#page=13) gives a candidate proof for n = 10^32 + 528944866096479009. This is an explicit example, with no minimality assertion. The same odd order has positive dilation sum and negative deficit variations for every mode from 99 through 999. The search used a modular inverse of a rotation approximant. Verification checks the resulting angle directly.

Run python3 python/check_zeta_radius.py and python3 python/check_zeta_witness.py. The witness script invokes the phase checks. The finite-order argument also needs the paper’s two-cut contour estimate. That estimate uses the cancellation of the constant term between the banks after the leading inverse square roots are subtracted. Check the common branch sign, the trace tail and the finite error separately.

[Claude’s review 8](claude-zeta-review-8.md) checked Sections 11–13. It predates this example and does not certify the weighted phase or finite contour arguments. No priority claim.
