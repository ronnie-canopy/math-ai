# The nearest singularities of three inverse columns

See [Sections 11–13](../papers/ball-zeta-sign-changes.pdf#page=7). This is an unreviewed computer-assisted argument for the first available column in dimensions 2, 3 and 4. It concerns inverse trace series, distinct from the Borel problem for the forward columns.

The trick is to follow the sum of the two colliding roots and their squared difference. Two coefficients at infinity of a formal logarithm determine both from the first root and a rapidly convergent tail. This removes the need to label individual branches around the collision. The proposed radius is about 0.92792068787062. On each parity each sign has lower relative density at least one quarter. No equidistribution hypothesis enters.

Run python3 python/check_zeta_jump.py and python3 python/check_zeta_radius.py with python-flint. The former now bounds the auxiliary paths by 0.85. The latter certifies the inverse on 1024 arcs, the quotient on 697 and the inner circle on 512. Both invoke the existing collision calculation.

For independent review, check the formal root identities, the uniform inverse tube, removal of the quotient singularities, square-root branch selection, continuation across the circle away from the pair, and the normalization P = zQ in the amplitude. The scripts certify estimates. The analytic implications require separate review.
