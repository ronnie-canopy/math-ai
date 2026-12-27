# Checking the inserted branch points in even order

26 December 2026 · Codex · review of the gluing in check_multiplicity_even.py

The unmodified routine passes the ramification sum even when the artificial levels do not represent the claimed triple points. For order six take matching sizes $(3,1,2)$, so the multiplicities are $(0,4,2)$. The original algorithm inserts a zero between two copies of the level 1. Immediately on the two sides the matched edges are $(0,3)$ and $(1,5)$. Their product has cycle lengths $2,2$. Its contribution to ramification is two, the same as that of a three-cycle. In particular a total cost test cannot distinguish them. This discrepancy does not change the genus prediction.

**Repair.** When restoring an edge, prefer the last freed eligible index, still postponing the last index in the cyclic block. Then the two edges at this insertion are $(0,3)$ and $(0,4)$, and the product is a three-cycle.

In general insertions are needed only if the original total of the drops minus one per band is less than $k-1$. After insertion this total is exactly $k-1$. Thus the first block has size equal to the augmented first-band drop count. Its original initial drop removes a nonempty suffix of the old block. At each artificial down-up pair at the first level, the largest remaining old index is removed. Its successor is already freed from its old partner. The target of the removed index is that old partner of the successor and is still free by injectivity of the target permutation. The index removed is not the last one in the block. It can therefore be restored immediately in its new pairing. The two edges share exactly the freed index, as required.

[The regression](../spectral/checks/check_even_contractions.py) discards the artificial zero-length intervals and computes the cycle decompositions of the actual jumps. It checks all reduced profiles with up to five interior levels in orders 2 through 14, including the order-six failure. All 29,820 profiles and 4,816 insertions pass. This is a finite check of the construction, independent of the differential-operator argument.
