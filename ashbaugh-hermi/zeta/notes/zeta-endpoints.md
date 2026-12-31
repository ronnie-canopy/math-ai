# Review of the two real endpoint terms

Prepared for Lotfi Hermi · 25 December 2026

I reran [Claude’s model](zeta-column-poles.md). The comparison through order 150 passed. [Section 16](../papers/ball-zeta-sign-changes.pdf#page=15) now gives the proposed missing proof of the root exchange. At a fixed negative argument, the cleared order equation is strictly convex on the relevant real interval. The two roots exchange through a unique nondegenerate turning point. This gives an analytic involution and fixes the branch near −1. The leading constants agree with Claude’s table.

Run python3 python/check_zeta_endpoints.py. Interval bisection and the existing trace triangle give positive enclosures for the three numerators at +1. The derivation still requires the interlacing argument and the tail bounds in the paper. Local singularities alone do not show that subtracting three terms gives a controlled global remainder on the unit circle. The early sign model is numerical.

Review 8 found no errors in the global radius, heat comparison or spectral exclusion arguments. Its sampled maximum 0.666 cannot serve as a uniform bound on the second shift, since the collision itself gives modulus about 0.701. The manuscript uses the separately certified bound 0.905. The heat checker uses 817 intervals and includes both endpoints.
