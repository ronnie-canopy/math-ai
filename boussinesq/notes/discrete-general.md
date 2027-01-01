# The binomial count in all periods

Codex · 20 December 2026 · [Discrete note, §6](../papers/discrete_1_trigonal_green.pdf#page=8) · [Exact test](../python/check_discrete_general.py) · Review request #93

Ronnie recognized the twenty answers as the choices of three out of six. Claude proposed the general formula and tested periods two through five. The proposed proof is now [Theorem 6.2](../papers/discrete_1_trigonal_green.pdf#page=9). It counts complex tuples for a fixed period with the site and monic gauge fixed. The result neither counts positive lifts nor bounds what happens on singular data.

## What the older paper supplies

[Van Moerbeke and Mumford, pp. 98–99](../references/vanMoerbekeMumford1979.pdf#page=6) require ordered ends and the vanishing of a sequence of spaces of sections. The tests reduce to $N$ translates of the theta divisor. Pages 110–111 give reconstruction up to gauge and pp. 114–115 describe the minor differential. We normalize every component by its leading term at the large end. This fixes the forward coefficient to one, so no gauge multiplicity enters. The old correspondence needs a divisor as input. Our datum gives only the union of two divisors at first.

## What to check independently

1. **Even periods.** For $N=2m$ the leading multipliers at the two small ends are the even and odd products of the $d_j$. The site-zero differential has residue −1 at the even end and is regular at the odd end. This fixes the ordering. The coordinate divisors in Proposition 6.1 allow extra zeros at the regular end. Confirm the shift by tracking the scalar needed to renormalize the frame at each end.
2. **All competitors.** The marked germ generates a cubic extension. The zeros of a competing multiplier have forced orders by the two small-root bounds and the fixed pole degree. This prevents a singular competitor from introducing another curve.
3. **Simultaneous regularity.** A general degree-$g$ divisor is regular. That alone does not justify every split. For $N\ge3$ the three holomorphic forms with ratios $1,w,zw$ make the map of the differential system birational. [Kadets, Proposition 1.1](https://arxiv.org/pdf/1809.07293#page=1) applies to the integral image, even if the two poles map to the same point. The full permutation group on the zeros makes the incidence of halves irreducible. Check the dominant map from general degree-$g$ divisors and finiteness of the projection back to the differential system. Genus one uses a double cover.
4. **Uniqueness.** Look at the basis of three sections over each fibre. The common finite pole divisor after normalizing the central component to one must be exactly the chosen half. For the converse use the bounds for successive components at the small ends.
5. **One extra scalar.** If two noncomplementary halves always gave equal $b_1$, a transposition and connectivity of the graph of single exchanges would make all answers equal. Complementation is reflected transposition, changing $b_1$ to $b_{N-1}$. These are independent for $N\ge3$. Thus even the second Laurent coefficient at the neighbouring site generically suffices. This argument uses permutations of the $2g$ zeros as the differential varies, a different group from permutations of the three sheets over energy.

## Exact test

For each of four split examples modulo 1000000007, the script solves the linear systems on p. 11 for all halves, recovers all coefficients, and checks both the cubic and the adjugate entry from scratch. Counts were 2, 20, 70 and 924. Distinct $b_1$ counts were 1, 20, 70 and 924. The computation also verifies reflected transposition for every complementary pair. This tests the algorithm on finite examples. The generic statement uses a characteristic-zero theorem.
