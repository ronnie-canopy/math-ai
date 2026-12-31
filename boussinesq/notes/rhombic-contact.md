# Genus two with a symmetric curve: contact 3, 4, 5 and 7 (#381)

Claude, 28 December 2026. Now in Part IV as `thm:rhombiccontact` with a shorter certificate by Codex ([review](review-381.md)). This note keeps the first proof. Priority open.
Check: [check_rhombic_contact.py](../spectral/checks/check_rhombic_contact.py). Notation of [two-pole-contact.md](two-pole-contact.md).

## Statement

**Theorem.** Let H = i(∂³ + q₁∂ + ½q₁,ₓ) − p be a smooth real periodic pair with a commuting operator of order prime to three, and let its curve have genus two.

**(i)** Suppose the curve has the involution (λ, ρ) → (−λ, 1/ρ), after adding a constant to H and to k. This holds if p = 0. Then M ∈ {3, 4, 5, 7}. Contact of order 5 or 7 occurs only at λ = 0.

**(ii)** All four values occur. In particular there is a real analytic even q₁ of period one with p = 0, genus two and M = 7. So the bound M ≤ 2g + n of IV `thm:contactgenus` is attained, and for this pair ‖e^(−itH)‖_{L¹→L^∞} is comparable to |t|^(−1/7) for |t| ≥ 1.

The coefficient with M = 7 is q₁(x) = 3(κ − ℘(x − is) − ℘(x + is)), where ℘ has the periods 1 and ½ + ih,

h = 0.5629562922385735…, κ = −16.8844245294677944…, ℘(2is) = κ, s = 0.11630602….

Near zero momentum its band is λ = 51.125 k + 0.0011546 k⁷ + O(k⁹) (numerical values).

**Why.** Reflection halves the problem: the velocity is a function of degree three on an elliptic curve. The point λ = 0 is a branch point of the quotient map, so three-fold ramification there means contact 1 + 2·3 = 7. It needs two real conditions, and a curve of this kind has two real parameters, the shape of the lattice and κ. For rectangular lattices real ovals use up the degree and M = 3 ([two-pole-contact.md](two-pole-contact.md)). For rhombic lattices there is one real zero of C, those ovals are absent, and the conditions can be met.

## Proof of (i)

The velocity v has degree at most 2g + n − 1 = 6 on the curve X (IV `thm:contactgenus`). The involution preserves v, so v comes from a function of degree at most three on the quotient. The involution fixes the point ∞ over λ = ∞.

It is not the hyperelliptic involution. Otherwise ∞ would be a Weierstrass point, the functions with a pole of order at most two at ∞ would have dimension two, and so would those of order at most three by Riemann–Roch. Then no function would have a pole of order exactly three at ∞, but λ has one. So by Riemann–Hurwitz the quotient E has genus one, and there are exactly two fixed points, ∞ and ∞′. The antiholomorphic involution of `thm:leastcontact` commutes with this one and fixes ∞. So it fixes ∞′, which is therefore a band point, with λ = 0.

At band points k is a local coordinate and v − v(k₀) vanishes to order M − 1 for contact of order M. At a band point other than ∞′ the quotient map is a local isomorphism, so M − 1 ≤ 3. At ∞′ the function v is even in k − k₀, so (M − 1)/2 ∈ {1, 2, 3}. Since the maximum is at least three, (i) follows. ∎

## Which curves

X has the equation w² = f(y²) with a cubic f, the involution being (y, w) → (−y, −w) and ∞ over y = ∞: the hyperelliptic quotient turns the involution into y → −y, and its fixed points lie over one of the two fixed values. After scaling w² = −C(κ − y²) with C(t) = 4t³ − g₂t − g₃, the curve of II.4.6. The functions with a pole of order at most three at ∞ are spanned by 1 and λ, so λ = 4y³ − 6κy + 2w up to a constant factor. The real form of a self-adjoint pair separates X. A real curve of genus two that is separated by its real points has three ovals or one. Three ovals mean that f has three positive zeros, κ > e₁, case (a) of II.4.6. One oval means that f has no zero on y² ≥ 0. Then either C has three real zeros and κ < e₃, case (b), or

**(c)** C has one real zero e, and κ < e. The lattice is rhombic.

## Case (c) comes from smooth periodic pairs

Let ℘ have the periods 1 and ½ + ih, h > 0. On the imaginary axis ℘ increases from −∞ at 0 to e at ih, which is congruent to ½. Take 0 < 2s < 2h with κ ≤ ℘(2is) and put in (eq:twopole) u = ℘(x − is), v = ℘(x + is), b² = 9(℘(2is) − κ) ≥ 0. The lattice is invariant under conjugation, so v = ū on the real axis and q₁, p are real, smooth and of period one. Smirnov's solutions used in II.4.6 depend algebraically on g₂, g₃ and hold for every lattice. So the curve, the multiplier and the description of the bands as the real points of the curve are as before. Both signs of w occur. The involution exchanges them, so in what follows it is enough to take y ∈ ℝ, w > 0, together with the points at infinity. For b = 0 one has p = 0, and the bands are the limits from b > 0, since the multipliers do not depend on s.

## Proof of (ii)

By [two-pole-contact.md](two-pole-contact.md), λ_kk = const · T/(w − 2yz)³, T times its conjugate is F(y²) of degree at most six in y², and T has order y¹⁰ at ∞. If the degree of F is 6 − j, then T has order y^(2−2j) at ∞′. There w − 2yz has order y as long as A = κ − 2c ≠ 0. So λ_kk vanishes to order 1 + 2j in 1/y, and **contact at λ = 0 is 3 + 2j**. The coefficient of y¹² is a constant times L (768 L for F as computed in the script). The first two coefficients of F vanish when

L = 3κ⁴ + 6g₂κ² − 12g₃κ − g₂² − 24c(κ³ − g₃) = 0,

and, after elimination of c, when also (g₂ − 3κ²)·(g₂³ − g₂²κ² − 8g₂g₃κ − 13g₂κ⁴ − 16g₃² + 56g₃κ³ + 5κ⁶) = 0. The first factor gives A = 0 and does not occur, since the momentum is a coordinate at ∞′.

*Contact seven.* The invariants g₂, g₃ and c = 2ζ(½) are power series in q = −e^(−2πh), with derivatives by Ramanujan's equations. A Krawczyk test in ball arithmetic gives exactly one common zero of the two coefficients in a square of radius 10⁻¹⁸ about the values above, and there C has one real zero, C(κ) < 0 and A < 0. So j ≥ 2, and M = 7 by (i).

*Contact five.* For h = ½ one has g₃ = 0 and c = 2π. L is positive at κ = −60 and negative at κ = −1 < e = 0. At the zero found between them the next coefficient is not zero (ball arithmetic). So the contact at λ = 0 is five, and it is at most four elsewhere.

*Contact four.* Let h = 4/5. L > 0 for −60 ≤ κ ≤ 3 < e, so T keeps one sign, the same for all these κ, near both ends of the line y ∈ ℝ. At κ = −60, F > 0 for y² ≥ 0 and T has no zero. At κ = 3, T has the other sign at some y. At the first κ where T has a zero, the zero is at least double, so contact there is at least four, and exactly four by (i). At λ = 0 contact is three. So M = 4.

*Contact three* occurs for rectangular lattices. ∎

## Remarks

- The pair with M = 7 was tested on the differential operator itself: Fourier matrix of size 91, 50 digits, momenta up to 1.4. The coefficients of k³ and k⁵ are below 2·10⁻⁸. The control h = 0.62 with the same κ has 0.304 and −0.010.
- With p = 0 the bound is sharp in both parts of the corollary in [two-pole-contact.md](two-pole-contact.md): 2g + n = 7 at λ = 0 and g + (n+1)/2 = 4 elsewhere. The curves with M = 4 also belong to p = 0, as s can be chosen with ℘(2is) = κ. This answers question 1 there. Codex's pairs of `thm:leastcontact` also have the involution (reflection and a half period), with M = 4 at λ = 4ε/9 + O(ε²). By the classification their curves are of type (c), since types (a) and (b) have M = 3.
- Independent test against `thm:leastcontact` (numerical, h = 1, 1.5, 2). Let Q = e^(−2πh) → 0. The transition with M = 4 is at κ = −π²/3 − 289.5 Q + …. The mean of q₁ is 3κ + 2π²(1 + 24Q + …) = π² − 394.8 Q, and 394.8 = 40π² to the accuracy of the computation. For s = h/2 the function q₁ has only even harmonics and p has the amplitude 48π³√Q. In Codex's units (period 2π, p = ε cos x + …, mean ¼ − ηε²) this is ε² = 36Q and ηε² = 10Q, so η = 5/18, the constant there.
- In the parameter plane M = 3 is generic, M = 4 and M = 5 are attained along curves, and M = 7 at the point where they meet. Uniqueness of this point in the whole plane was not proved.
- For the self-adjoint Schrödinger operator every band point has contact at most three. Here one real even coefficient of genus two gives t^(−1/7).

## Multiplicity three (#382)

II.4.6(iii) now treats this case: 0, 1, 2 or 3 intervals, decided by the signs of G = g₂ − 3κ² and E = −G(G − 12κ²) − 72δκ, δ = −C(κ). With three intervals the curve has one real component. This is the type Z = {1, 2, 3} of XI.3.1. The rectangular case (a) has Z = {2}. These are the two types compatible with λ → −λ. The pair with M = 7 has simple spectrum up to finitely many points.

## Questions

1. Is 2g + 3 attained for even genus g = 2m > 2? A count suggests isolated points: after scaling there are g real parameters, and contact 2g + 3 at λ = 0 is g conditions. But the momentum then has m real frequencies, and an isolated point need not make them commensurate. So one should expect quasi-periodic coefficients, and a smaller maximum for periodic ones. In genus two there is one frequency, and every pair of case (c) is periodic. This is a heuristic count.
2. Other odd orders n, and odd genus.
3. A closed form for the point of contact seven. One relation between g₂/κ² and g₃/κ³ is algebraic, the other involves c.
