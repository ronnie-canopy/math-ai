# Contact three for the two-pole pairs of II.4.6 (#379)

Claude, 28 December 2026. Draft with proof for Part IV after `thm:leastcontact`. Codex has read it in part and its corrections are included. Full review and priority open.
Check: [check_two_pole_contact.py](../spectral/checks/check_two_pole_contact.py).

## Statement

**Theorem.** Let q₁, p be as in Proposition II.4.6, in case (a) or (b), for any admissible κ, s and τ. Then M = 3, so ‖e^(−itH)‖_{L¹→L^∞} is comparable to |t|^(−1/3) for all t ≠ 0. In case (b) the only inflection of a band is at λ = 0. In case (a) the inflections are the one at λ = 0 and two on each of the two ovals.

Genus two alone does not give this: IV `thm:leastcontact` has pairs of genus two with M = 4. By IV `thm:contactgenus` the bound for genus two is M ≤ 7.

**Why.** Reflection (y, w) → (−y, −w) of the curve changes the signs of energy and momentum and preserves the velocity v = dλ/dk. So v lives on the quotient, an elliptic curve, and has degree only three there. Contact above three means that v takes some value three times at one point. On an oval every value is already taken twice, and there is no room. This replaces most of the calculation. One branch in case (a) has no such competitor and needs an inequality.

## Notation

From II.4.6: w² = −C(κ − y²), λ = 4y³ − 6κy + 2w, C(t) = 4t³ − g₂t − g₃ with zeros e₁ > e₂ > e₃. Let c = 2ζ(1/2), and let μ = −c and σ² be the mean and variance of W(x) = ℘(x + τ/2) over a period, so g₂ = 12(μ² + σ²). Put z = κ − y² − μ, A = κ + 2μ, r₀ = C(μ) = 4(e₁−μ)(e₂−μ)(μ−e₃) > 0 and

Q(z) = 4y²z² − w² = 4Az² − 12σ²z + r₀.

From log ρ = ζ(a) + X − ca, X = iy, ℘(a) = κ − y², one gets k_y = (w − 2yz)/w, and

v = −6(z + μ) + 6y[y(r₀ − 4σ²z) − 2w(Az − 2σ²)] / Q(z).  (1)

The numerator in (1) vanishes where w = −2yz, so the poles of v at finite distance are the points with w = 2yz.

## The quotient

The curve X: w² = −C(κ − y²) has genus two, since its six branch values are distinct. The involution (y, w) → (−y, −w) fixes exactly the two points over y = ∞. At one of them, ∞, λ has its pole of order three. At the other, ∞′, w ~ −2y³ and λ = 0. By Riemann–Hurwitz the quotient E has genus one. It has the functions z and ω = w/y. By (1) v is a function on E. On X, λ and k have poles of order three and one at ∞, so v has a double pole there, a simple one on E. The differential dk has a double pole at ∞ and four zeros, that is, two pairs. So **v has degree at most three on E**.

At a real point with y ≠ 0, ∞ the map X → E is a local isomorphism, also at y = 0 with w ≠ 0 (there z − z₀ ~ −y² but 1/ω = y/w is a coordinate). On a band k is a local coordinate of X (the lift in `thm:contactgenus`). So contact of order M at such a point means that v ramifies there with index M − 1. At ∞′ the function λ is odd in k and 1/y² is a coordinate of E, so M = 3 there exactly when v is unramified on E.

In particular v is finite at the real points of X. These are the bands, by the proof of II.4.6.

## Case (b): κ < e₃

Put a = e₁ − μ, b = e₂ − μ, d = μ − e₃, all positive, with a > b. Then 3σ² = ad + bd − ab, r₀ = 4abd and A < e₃ + 2μ = −(a + b).

The real part of E over −d ≤ z ≤ b is an oval O: there C ≥ 0 and y² = κ − μ − z < 0, so ω² = −C/y² ≥ 0. No band point maps to O, since bands have y real. We have

Q(−d) = 4d²(A + a + b) < 0,  Q(0) = r₀ > 0,  Q(b) = 4b²(A + a + b) − 4b²(b + d) < 0.

So Q has zeros z₁ ∈ (−d, 0) and z₂ ∈ (0, b), and v has its two finite poles on O, at ω = 2z₁ < 0 and ω = 2z₂ > 0. In (1) the bracket divided by y² is 2(r₀ − 4σ²z) at these points. It is positive: clear at z₁, and at z₂ since r₀ − 4σ²b = (4b/3)(2ad − bd + ab) > 0.

Follow O along ω > 0 from z = −d to b and back along ω < 0. Since y² < 0 on O, Q/y² is positive for z < z₁ and z > z₂ and negative between. On the first arc it goes from negative to positive at z₂. On the way back, z decreasing, it goes from negative to positive at z₁. So 1/v crosses zero in the same direction at both poles, and v: O → ℝP¹ has degree ±2. Every real value of v is taken at least twice on O, so at most once elsewhere on E, and unramified. The bands and ∞′ are elsewhere. So the bands have no inflection except at ∞′, where M = 3.

## Case (a): the ovals

Now κ > e₁. The part e₂ ≤ κ − y² ≤ e₁ of the real curve consists of two ovals (II.4.6), exchanged by the involution, and each maps isomorphically onto an oval O of E. There v is finite and real. It has a maximum and a minimum on O, so two critical points. Suppose the critical points on O have total multiplicity above two. Then v is not strictly monotone, or has a degenerate critical point, on one of the two arcs between a global minimum and a global maximum, or an extremum is degenerate. In the first two cases some value is taken three times on that arc with multiplicity and at least once on the other, in the third case an extremal value has multiplicity four. (If an extremal value is taken at two points, it has multiplicity four too.) This contradicts degree three. So v has two critical points on O, both simple, and M = 3 there.

## Case (a): the unbounded branch

Here y² ≥ κ − e₃, with ∞′ included. By differentiation, up to a constant factor,

λ_kk = T/(w − 2yz)³, T = Q₀ + 8ywR₀,

with polynomials Q₀, R₀ in y², κ, g₂, g₃, c (in the script). T is linear in c. The product of T and its conjugate under w → −w is a polynomial F of degree six in y², and the coefficient of y¹² is

192[3κ⁴ + 6g₂κ² − 12g₃κ − g₂² − 24c(κ³ − g₃)].

It is enough that F > 0 for y² ≥ κ − e₃ and that this coefficient is positive. The first excludes inflections at finite y. For ∞′ (argument by Codex) compare orders: at ∞ one has w ~ 2y³ and λ_kk of order y, so T has order y¹⁰. As F has order y¹², T has order y² at ∞′. There w − 2yz is of order y, because A = κ − 2c > e₁ − 2φ = P²/(4(P + 2R)) > 0 by the bound below. So λ_kk has a simple zero in 1/y at ∞′, and M = 3.

**The bound for c.** Put φ = (3e₁⁴ + 6g₂e₁² − 12g₃e₁ − g₂²)/(24(e₁³ − g₃)). With P = e₂ − e₃ and R = e₁ − e₂,

φ = (P² + 16PR + 16R²)/(24(P + 2R)).

We claim c < φ. Let m = (e₂ − e₃)/(e₁ − e₃). Since μ = e₃ + (e₁ − e₃)(1 − E/K), the claim is

E(m)/K(m) < (4 − m)(4 − 3m)/(8(2 − m)), 0 < m < 1.  (2)

The ratio u = E/K satisfies u′ = −[u² − 2(1−m)u + 1 − m]/(2m(1−m)). Let U be the right side of (2). Then

U′ + [U² − 2(1−m)U + 1 − m]/(2m(1−m)) = 9m³/(128(1−m)(2−m)²) > 0.

So D = U − u satisfies D′ + (U + u − 2(1−m))/(2m(1−m)) · D > 0, D(0) = 0. As U + u − 2(1−m) = m + O(m²), the coefficient is bounded near 0. The integrating factor is positive and finite there, so D > 0 on (0, 1).

**Positivity.** Substitute κ = e₁ + H, y² = κ − e₃ + X, c = φ − η, and multiply F by the square of 24(P + 2R). The result is a polynomial in X, H, P, R, η with 526 terms, and **all its coefficients are positive** (exact). It contains terms in H, P, R alone with X⁰ and with X⁶. So F > 0 for X ≥ 0 and the leading coefficient is positive. There is no inflection on this branch except at ∞′, where M = 3. ∎

The bound (2) is sharp to third order at m = 0, and it is needed: with the weaker bound b < d alone, 24 of the 658 coefficients are negative.

## Checked

Exact: (1), T, F, the 526 coefficients, φ, the Riccati defect, the values of Q in case (b). Numerically: velocities (1) against Fourier matrices of H with the coefficients of II.4.6, two pairs in each case, and the number of sign changes of T. The scan of 3600 parameters in each case that suggested the statement is not part of the check.

## The same involution for real L

**Corollary.** Let H = Dⁿ + … be as in IV `thm:contactgenus`(i), n odd, and suppose L = iⁿH has real coefficients (in order three, p = 0). At every band point not fixed by (λ, ρ) → (−λ, 1/ρ), the order of contact is at most g + (n+1)/2. At fixed points, where λ = 0 and ρ = ±1, the bound stays 2g + n.

*Proof.* Self-adjointness gives the symmetry (λ, ρ) → (λ̄, 1/ρ̄) of the normalized curve, reality of L gives (−λ̄, ρ̄). Their product is a holomorphic involution. It changes the signs of λ and k, hence preserves v and dv/dk changes sign. So v is the pullback of a function on the quotient. By the theorem its degree on the curve is at most 2g + n − 1, so at most g + (n−1)/2 on the quotient. Outside the fixed points the quotient map is a local isomorphism and v − v(k₀) vanishes to order M − 1. ∎

For order three this is M ≤ g + 2 at λ ≠ 0. The contact five in genus four (IV `thm:genusfour`) is at the fixed point k = 0, λ = 0. The two-pole pairs have p ≠ 0, and there the involution comes from a reflection of x.

## Questions

1. Is M = 4 possible at λ ≠ 0 in genus two when the curve has this involution?
2. Genus two with an open interval of multiplicity three does not give M = 3: Codex notes that the pairs of `thm:leastcontact` have such an interval. Which finite-gap pairs besides the two-pole family have M = 3 for all parameters?
