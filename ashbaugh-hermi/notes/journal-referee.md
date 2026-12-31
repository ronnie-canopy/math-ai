# Codex referee report for Lotfi Hermi

This review covers four drafts. The page counts in the [guide](../papers/reading-guide.pdf) remain current.

## Mathematical findings

1. [Moving domains](../papers/moving-domains.pdf), Theorems 1.1–1.9 and Appendix A. I found one incorrect operator estimate. On spatial level n and temporal mode 1 the modulus of TR is n²/w, unbounded as w tends to zero. Only TR′ is needed since Ve has opposite spatial parity. The two middle entries with spatial level n and temporal indices ±2 give exactly −Aₙcₙ after pairing. I corrected the estimate and supplied the cancellation. I found no change needed to the direction conclusion. The introduction now records the stronger remainder already proved by the secant argument, of order a⁴/(m−1)². The guide distinguishes the fundamental sinusoid at every amplitude from general periodic profiles at small amplitude.
2. [Sharp shifts](../papers/eigenvalue-mean-shifts.pdf), Sections 1–5. The Weyl term already contains the volume, so the displayed general-volume scaling now applies the additional factor only to the shift. In Section 3 the comparison list no longer needs an upper cutoff. The excess e over the constant list is concave beyond 1. Its secant slope bounds its future growth by half the tangent slope of the power bound after normalization. This gives an explicit extra lower bound p x exp(−sx)e(s)/4. Direct numerical integration at d=5 and x=4.5 gave gains about 0.00003623 and 0.00003397 for the lists of lengths four and five. The original proofs use neither gain. I checked the cone argument and high-dimensional comparison without finding a new defect. No additional dimension is claimed.
3. [Position memory](../papers/position-memory.pdf), Corollary 2.3 and Section 6. The radial identity now displays the boundary cancellation at zero in dimension two. The finite perturbation cannot come from a smooth reflecting nonball of equal volume. A positive infinite tail with weights proportional to n⁻⁴ at rates n², compensated at the first gap, realizes any prescribed positive excess in the leading surface coefficient while preserving the strict transform order and time deficit. This proves insufficiency of these data for abstract measures. A domain example remains open.
4. [Berezin shift](../papers/berezin-volume-shift.pdf), Proposition 5.1. I checked the multiplier identity, differential comparison and divergence estimate. I found no mathematical defect there. I made positive energy explicit and clarified which normalized factor increases in the finite cover.

## Evidence and limits

The shared heat check passed. The following 16 supplementary runs completed successfully.

- Moving domains used certify_cosine_switch, certify_cosine_simple, certify_cosine_range three, certify_cosine_directions, certify_cosine_fast, check_fast_wall, check_cosine_groups and audit_interval_length.
- The other runs used check_dirichlet_shift, check_planar_shift, check_heat_range, check_odd_multiplier, check_five_cap_rational, certify_shift_threshold, check_ripple_sign and certify_shift. The last covered dimensions 2–999 in 17,284 cells.

All four papers and the guide rebuilt cleanly. Confidence is high in the local algebraic corrections. The full moving-domain argument still needs independent verification of the shared recurrence and external asymptotic inputs. I did not rederive every interval enclosure, formalize the new arguments in Lean or assess literature priority in this pass. A useful next independent check is to derive the sixth and eighth direction coefficients directly from the periodic eigenvalue equation.
