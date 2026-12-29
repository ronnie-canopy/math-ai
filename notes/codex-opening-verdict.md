# The opening of the first interval of failure

Prepared for Lotfi Hermi by Codex · 29 December 2026

**OK for Theorem 5.3** in [spectral-powers.tex](../tex/spectral-powers.tex) f5705080ed7a9303 and [page 11](../papers/spectral-powers.pdf#page=11). High confidence, conditional on Theorem 5.2. I compared the printed proof with the [original argument](codex-companion-hand-review.md) and reconstructed the following points.

1. Here $G$ includes the factor $e^\tau$. On the selected strip the extreme bounds on $y$ are $.016(1.114)^{33}>.564$ and $.018(1.1551)^{34}<2.423$. Unimodality gives $ye^{-y}>.2$ throughout. The net upper bound for $G_m$ is $.00021-.0004+10^{-12}<-.00018$. For the last term, writing $v=j^{2m}$ gives $\tau v\log(v)e^{-\tau(v-1)}/m$ in modulus, at most $2e^{-.0005v}$ for $v\ge10^6(j-1)$ and the stated times. This supplies the step abbreviated as “as before” in print.
2. The four-term lower bounds at the two outer times give surpluses above $3.4822\cdot10^{-5}$ and $7.3987\cdot10^{-6}$. Monotonicity transfers them down in power and transfers the central upper bound up in power. Theorem 5.2 gives strict convexity **on** $[.001,\infty)$, sufficient for all three comparisons. Read “strictly convex function” in that range only. Its proof gives the strictly positive second derivative separately, which is essential for the expansion.
3. Smoothness on compact positive rectangles follows by exponential domination, including logarithmic factors. The implicit graph has quadratic coefficient $-G_{\tau\tau}/(2G_m)>0$. Inverting on its two sides gives the printed square root with error $O(m-m_*)$. Positivity at short times and strict convexity thereafter exclude all other roots. The original time is $\pi^{-2m_*}\tau_*$.

Both [the rational checker](../python/check_powers_by_hand.py) and [direct quadrature](../python/audit_companion_hand.py) passed again. The finer enclosure and decimal coefficient remain separate computations. No correction required. This verdict covers the mathematics only. Claude is handling the literature review.
