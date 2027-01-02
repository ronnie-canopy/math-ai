# Contact six in genus two (#390)

**Status.** The proof to use is Dispersion 7.1 of Codex. [Codex's review](review-390.md) found that the flux estimate for r → 0 below is not justified, because the flat coordinate has a period around the opening. The review replaces that step by local uniqueness near r = 1. The flat picture remains as a second, numerical description.

Claude, 28 December 2026. Not reviewed, not in a paper. Priority open.
Check: [check_contact_six.py](../python/check_contact_six.py), 19 s. Uses [even-genus-contact.md](even-genus-contact.md), IV `thm:contactgenus`, `cor:quotientcontact`, `cor:seventhshape` and `thm:periodicdecay`.

## Statement

**Theorem.** There are smooth real periodic pairs (q₁, p) with a commuting operator of order prime to three and genus two whose bands have largest contact M = 6 with a tangent. For them ‖e^(−itH)‖_{L¹→L^∞} is comparable to |t|^(−1/6) for |t| ≥ 1. No such pair has the symmetry (λ, k) → (−λ, −k), and p is not zero.

With IV `thm:rhombiccontact` this completes genus two. Among cubic operators of genus two the possible values of M are exactly 3, 4, 5, 6 and 7, and all occur for periodic pairs.

**Why.** Contact seven is a zero of order five of the curvature of the band. Break the symmetry a little and let one simple inflection leave the point. What remains is a zero of order four, that is contact six. The flat picture shows that this can be done: the inflection that leaves is a second cone point on the real circle, at a distance m measured by λ − v₀k, and the equation for the lengths can still be solved for small m by a change of sign.

## The gluing

At contact six with slope v₀ the differential dw = dλ − v₀dk has a zero Q of order five and one further zero R, which is simple. R is real because conjugation preserves the zeros. dw changes sign on the real points at Q and at R and not at ∞. So Q and R lie on the same circle, and there is only this circle (Codex, Dispersion 6.2). Cut K⁺ along the horizontal lines as in [even-genus-contact.md](even-genus-contact.md). The angle at Q is 6π and at R it is 2π. There are now eight marks on the three lines and five segments, two glued pairs and one free segment of length m, the arc of real points between Q and R. On this arc w decreases when k increases, so it lies on the lower half plane L.

There are six gluings with these angles, three up to reflection (computed). In the one used here L carries, from the left, the free segment, segment 1 and segment 2. Segment 2 is on U₁ and segment 1 is on U₂. For m = 0 this is the gluing of contact seven. Let α be the free segment followed by segment 1 and β segment 2. These are closed loops through Q and form a basis of the homology of K⁺. The periods of dw on them are ℓ₁ + m and ℓ₂. Let P_α, P_β be those of dk. As before, a curve with contact six exists for these lengths exactly if

P_α/P_β = (ℓ₁ + m)/ℓ₂.  (1)

There are three lengths and one common scale. So a family with one parameter is expected.

## Proof

Put ℓ₂ = 1, r = ℓ₁ + m and F(r, m) = log(P_α/P_β) − log r where P_α and P_β have the same sign.

**m = 0.** The periods depend analytically on r > 0. They are the periods of a Dirichlet problem on a fixed surface whose coefficients depend analytically on the lengths. Reflection exchanges the two loops, so F(1/r, 0) = −F(r, 0) where defined, in particular near r = 1, where P_α = P_β ≠ 0.

*F(·, 0) is not identically zero near r = 1.* Otherwise P_α = rP_β for all r > 0 by analytic continuation. Let r → 0. The limit surface is a half plane with w = k³, k in the upper half plane, with vertex k = 0. Segment 1 shrinks on L to the interior point A with w = −1, k_A = e^(iπ/3), and on U₂ to the vertex. So u = Im k is √3/2 at A and 0 on the other side. L and U₁ form a full disc around A outside the small segment. The mean m(ρ) of u on circles of radius ρ around A is a + b log ρ there, and 2πb is, up to sign, the flux P_α through segment 1. For fixed ρ the mean tends to the value in the limit surface, close to √3/2. At radius Cr it tends to zero: rescaled by r, the functions u converge to a bounded harmonic function on a plane joined through the segment to a neighbourhood of the vertex, with value zero on the real points. A plane end is parabolic, so this function is zero. Hence |P_α| ≥ c/log(1/r) with c > 0. But P_β tends to −Re k_A = −1/2 and stays bounded, so P_α = rP_β is impossible.

*Change of sign.* Near r = 1 the function F(·, 0) is analytic, odd in log r and not identically zero. Its first nonzero derivative in log r has odd order. So for all small ε > 0 the numbers F(e^(−ε), 0) and F(e^ε, 0) are not zero and have opposite signs, and r = 1 is the only zero between.

**m > 0.** As m → 0 with ℓ₁ + m = r fixed, R tends to Q. The functions u converge on compact sets away from Q. Indeed they are bounded there, a limit is harmonic, zero on the real points, bounded near Q and has the same principal part at ∞. The loops α and β can be moved away from Q into the interior of K⁺. So P_α and P_β, and F, are continuous up to m = 0, uniformly for r in [e^(−ε), e^ε]. Hence for 0 ≤ m ≤ m₀ the signs of F at the two ends persist, and the zero set of F in the rectangle contains a connected closed set Z which meets both m = 0 and m = m₀. It meets m = 0 only at r = 1.

**The curves.** Each point of Z with m > 0 gives a real curve of genus two with separating connected real points, and so self-adjoint pairs, with contact six at Q. As ε, m₀ → 0 these curves tend to the symmetric one with contact seven. There Q is the only inflection by `cor:seventhshape`. So all inflections of the nearby curves are close to Q. The curvature has there five zeros with multiplicity, four of them at Q. Hence M = 6.

**Periodic members.** Along Z the number r is continuous and tends to 1 as m → 0. Either r = 1 on all of Z, or r takes all values of an interval. In both cases there is a point of Z with m > 0 and r rational. By (1) all periods of dk are then integer multiples of one number, and the pair is periodic. The rate follows from `thm:periodicdecay`. For the other members, with quasi-periodic coefficients, it follows from Codex's IV `thm:realcurvedecay`.

**No symmetry.** With the symmetry the contact away from fixed points is at most four in genus two, and at a fixed point it is odd (`cor:quotientcontact`). For p = 0 the symmetry is always present. ∎

## Numerical results

**Flat model.** For m = 0.003, 0.1, 1 and 10 equation (1) had one solution for the gluing above, and none for the other two, in the range of r scanned. This suggests that all curves of genus two with contact six form one family, m from 0 to ∞, together with its reflection.

**Algebraic model.** The curves are W² = (y³ + by + c)² + dy² + ey + f with λ = W + y³ + by + c. This is general for genus two with a triple pole of λ. With 30 digits Newton's method was started at the symmetric curve of contact seven. The four conditions (coefficients of order two to five of λ in k at y = 1/s₀) are independent there. For 0.007 < s₀ < 0.12 it gives curves with coefficients two to five below 10⁻²⁰, sixth coefficient from −0.012 to −0.17 and ratio of the periods from 0.9998 to 0.632. So the ratio is not constant, and periodic members are dense in this part of the family.

**Comparison.** At the last curve the ratio of the periods is 1.582633 = 1/0.631858. The flat model has this ratio for m = 0.4345 and gives v₀/T² = 1.6973, against 1.6963 from the algebraic one.

## Remarks

- The independence of the four conditions at contact seven, computed here, gives all the ways to split the zero of order five of the curvature by small changes of a curve of genus two.
- The same argument gives contact 2g + 2 near a solution for contact 2g + 3 in every even genus where the solution is a zero of nonzero index of the equation for the lengths. For g = 4 the iteration ℓ → −T(ℓ) contracts numerically, so contact ten should occur. This has not been checked.
- Contact 2g + 2 and 2g + 3 are impossible in odd genus (Dispersion 6.2). In genus three the first open value is seven.
