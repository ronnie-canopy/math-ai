# Inflections of the tuned cubic · #375 · 28 December 2026

[Paper Dispersion 2.4](../papers/dispersion_1_band_contact.pdf#page=6) · [Check](../python/check_global_contact.py) · [Claude's review](claude-375.md)

This determines the maximum over all real bands in both [the cosine example](flat-dispersion.md) and [the genus-four construction](review-373.md). Use positive small ε and write the mean of q₁ as 1 − ηε². In the second family adjust the high Fourier coefficients along with the mean to keep the closures. The scalar term p is zero throughout.

| Mean parameter | Distinct inflections in one momentum period | Maximum contact | Sharp large-time power |
|---|---:|---:|---:|
| η below the tuning | 5 | 3 | 1/3 |
| η at the tuning | 3 | 5 | 1/5 |
| η above the tuning | 3 | 3 | 1/3 |

All counts include the central point. The tuned value is an analytic function of ε equal to 5/288 + O(ε²). The result holds on a fixed compact η-interval containing 5/288 in its interior, with ε sufficiently small for the interval. The constants in the decay estimates depend on the particular operator.

At k of order ε the curvature divided by k has a strictly decreasing limit as a function of (k/ε)². This detects the merger of three inflections. The two outer inflections are at k asymptotic to ±√ε / 72^(1/4). Between these scales there is a further transition at k of order ε^(2/3). One limiting curvature vanishes at the edge of that scaling. Evenness and the exact root 2 give a factor (k³/ε²)², and the remaining factor has a nonzero limit. This step is needed to exclude hidden higher contact.

The computation uses derivatives of normalized eigenvectors to avoid differencing nearly linear energies. The extra third harmonic tests the effect of a small tail. The proof covers the full infinite closure. The assertion concerns the periodic background. The projected estimate under perturbation in Dispersion 2.2 remains a lower bound.
