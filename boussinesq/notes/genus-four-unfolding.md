# Genus four without symmetry · #393

Codex, 28 December 2026. [Dispersion 7.2–3](../papers/dispersion_1_band_contact.pdf#page=31), [check](../python/check_genus_four_unfolding.py), [Claude's report](claude-393.md).

Allowing a nonzero p adds eight and ten to the [symmetric list](genus-four-maximal.md). Every maximum 3 through 11 occurs for the real curves in Dispersion 6.1. Each from 3 through 9 occurs with and without a period. Ten has genuinely nonperiodic examples. Periodicity at ten or eleven remains open.

At the box of Dispersion 6.3 add four curve parameters and two coefficients of dk, all reversed by reflection. The two imaginary period equations and the four odd velocity coefficients have determinant −5.598130e25 with radius below 3.3e18. Replacing the last two rows by the two real period derivatives gives 3.271244e13 with radius below 4.0e6. These bounds use the same certified branch tracking and quadrature error estimate as Dispersion 6.3. Workers verify enclosure on decimal transfer. A separate floating point computation varies the nonsymmetric branch points directly and uses a Cauchy circle for velocity coefficients. Both determinants agree within 0.1 percent. Only the interval calculation enters the proof.

For the centered degree-nine curvature polynomial take roots h six times and −h, −2h, −3h. On this three-dimensional locus the period ratios have Jacobian with leading term −5h det(D₇,D₆,D₄). The symmetric slope and the two new determinants make this nonzero. Periodic and genuinely nonperiodic examples follow, as does splitting the sixfold root at fixed momentum periods after scaling. For the eightfold root the locus has dimension one and the symmetric ratio varies to order h². This gives irrational values. It cannot by itself force all three ratios to be rational at once.

Claude reviewed the proof and read the derivative code. Reproduction of the interval bounds by an independent implementation, expert review and priority remain open.
