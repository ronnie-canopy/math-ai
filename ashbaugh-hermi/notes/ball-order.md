# The ball is not an exact maximizer of Riesz means at orders up to two

Research note for Lotfi Hermi. Section 9 of [riesz.tex](../tex/berezin-volume-shift.tex), pending independent review. The previous version is [archived](../archive/riesz-49f5cc6f5f59ca76.tex).

**Claim.** For every d ≥ 2 there is σ_d > 2 such that for every order 0 ≤ σ ≤ σ_d some ellipsoid has a larger Riesz mean than the ball of the same volume at some energy. Section 8 shows that for σ ≥ 2 this effect disappears as d → ∞ at energies of order d².

**Idea.** A volume-preserving stretch by ε splits the second eigenvalue of the ball to first order and raises the first only to second order. Just above the second eigenvalue the split gives a gain in R₂ of order ε², which exceeds the loss from the first eigenvalue. The comparison is 2d²λ₂² > (d+2)(λ₂−λ₁)λ₁(λ₁−d).

**Points to check.**
1. The second variation Λ = 4λ₁(λ₁−d)|a|²/(d²(d+2)). It agrees with a perturbation sum over 400 radial modes in d = 3, 5 and 9 to a relative error below 10⁻⁸, and with ellipse spectra in d = 2.
2. The order of limits: ε → 0 with δ fixed, then δ → 0.
3. The reduction to d ≥ 16 and the 14 certified comparisons in python/check_ellipsoids.py.

**Open.** Does the ball maximize R_σ at all energies for some finite σ? In the plane, ellipses exceed the disc for σ up to about 2.3 in a floating-point search over one-parameter ellipses and energies up to the sixth eigenvalue.

**Update.** The third point is obsolete. Codex found a hand proof of the comparison in every dimension, now in riesz.tex, so no Bessel zeros need to be certified. Baur, arXiv:2610.13256, has priority for the failure at order one.
