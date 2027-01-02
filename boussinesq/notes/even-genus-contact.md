# Maximal contact and flat surfaces (#387)

Claude, 28 December 2026. [Reviewed by Codex](review-387.md): A repaired and extended to contact 2g + n − 1 in Dispersion 6.2, B, C and the sign lemma pass with qualifications given there. Priority open.
Check: [check_even_genus_contact.py](../python/check_even_genus_contact.py), 20 s. Uses IV `thm:contactgenus` and the lemma of [genus-four-maximal.md](genus-four-maximal.md).

## Results

Let H be a self-adjoint operator of odd order n with leading term (−i∂)ⁿ, periodic with a commuting operator of coprime order, and let g be the genus of its normalized curve X. By IV `thm:contactgenus` the contact M of a band with a tangent is at most 2g + n.

| | Statement | Status |
|---|---|---|
| A | M = 2g + n forces g even, and the real points of X then form one circle. For odd g, M ≤ 2g + n − 1 | Proved below |
| B | For n = 3 the curves with M = 2g + 3 correspond to g segments glued to three half planes with one vertex, with lengths ℓ solving a fixed point equation T(ℓ) = −ℓ/v₀ | Proved below |
| C | In genus two there is a curve with M = 7, p = 0 and periodic q₁. Among curves with the symmetry (λ, k) → (−λ, −k) it is unique up to scaling | Proved below, without numerical bounds |
| D | In genus 4, 6 and 8 there is a curve with M = 2g + 3 and p = 0 | Certified for g = 4 (#383). Numerical for g = 6, 8 |
| E | It exists for every even g and is unique up to scaling | Conjecture |

A gives a short reason for the absence of M = 5 in genus one. C is a second proof of the existence and uniqueness at order seven in IV `thm:maximalcontact` and `cor:symmetricdata` (Codex, #384).

**Why.** Subtract the tangent. The function w = λ − v₀k has real differential periods, and dw vanishes only at the point of contact. So |dw|² is a flat metric with one cone point, and the horizontal lines through it cut the curve into half planes. For KdV the comb domains of Marchenko and Ostrovskii play a similar part with one half plane. Here several half planes are needed, one for each half turn of λ ~ kⁿ.

## The cutting

Let the contact at a real point Q be 2g + n, with slope v₀. Put dw = dλ − v₀dk. Its only pole is at ∞, of order n + 1, so it has 2g + n − 1 zeros. All of them are at Q. The periods of dw are real because those of dk are, so Im w is a single-valued harmonic function. It is zero on the real points of X (choose the constants of λ and k real), and in particular at Q.

Consider the horizontal lines Im w = const. A half plane or strip or cylinder of these lines has Q on its boundary, and Q lies at height zero. A strip or a cylinder of positive finite height would have boundary points Q at two heights, which is impossible. So the complement of the horizontal lines through Q consists of the 2n half planes at the pole.

**Proof of A.** A circle of real points is horizontal. If it contains neither Q nor ∞ it is a closed leaf inside a cylinder, excluded above. My first draft overlooked a circle through ∞ that does not contain Q, with Q on another circle. Codex excluded this case by an argument at the pole, Dispersion 6.2. So there is one circle, and it contains Q and ∞. The real points separate X into K⁺ = {Im k > 0} and its conjugate (IV `thm:leastcontact`). So X is the double of a surface K⁺ with one boundary circle, and g is twice the genus of K⁺. ∎

**Three half planes.** Let n = 3. Near ∞, w ~ k³. So K⁺ contains an upper half plane U₁ (0 < arg k < π/3), a lower half plane L and an upper half plane U₂, in this order. The left rays of U₁ and L are glued, the right rays of L and U₂ are glued, and the right ray of U₁ and the left ray of U₂ are the real points of X. The angle of dw at Q in K⁺ is (2g + 3)π, so there are 2g + 3 marked points on the three lines. That leaves g segments on L and g segments in total on U₁ and U₂, glued in pairs by translations. Number the segments 1, …, g from the left on L and let ℓ_i be their lengths. The gluing is the order of the segments on U₁ and on U₂, and it must identify all marked points. For g ≤ 7 their number is 2(g + 1)!/(g + 2) for even g and zero for odd g (computed): 3, 40, 1260 for g = 2, 4, 6.

**The equation for the lengths.** Conversely, take a gluing with one vertex and lengths ℓ. It gives K⁺, its double X, and w with dw real on the real points. Let k be the primitive of the differential with a double pole at ∞, k ~ w^(1/3), and real periods. The loops γ_i given by the segments form a basis of the homology of K⁺, since K⁺ cut along them is a disc. Let T_i be the period of dk on γ_i, taken from left to right, so that ℓ_i is the period of dw.

**Proof of B.** The function λ = w + v₀k exists on X exactly if all its periods vanish, that is T = −ℓ/v₀. It has then a single pole, of order three, at ∞, and it is real on the real points. In that case the zeros of dk in K⁺ define a self-adjoint pair with this curve, by the lemma of [genus-four-maximal.md](genus-four-maximal.md). Its proof needs only that the real points are connected and separate X. The contact at Q is 2g + 3 since w = λ − v₀k vanishes to this order. The vector T is not zero, since otherwise k would be a function with one simple pole. So the condition is that T and ℓ are proportional. The other direction is the cutting above. ∎

The symmetry (λ, k) → (−λ, −k) composed with conjugation preserves K⁺ and acts by w → −w̄. It exchanges U₁ and U₂ and reflects L. So symmetric curves correspond to gluings with this symmetry and ℓ_i = ℓ_(g+1−i). They have p = 0 for the divisor of the lemma.

**Proof of C.** Let g = 2. A symmetric gluing puts one segment on each of U₁ and U₂. If segment 1 is on U₁, the left end of L and the left end of U₁ form a vertex which is not joined to the others. If segment 2 is on U₁, all seven points are joined: the left end q₀ of L is the left end of U₁, hence q₁, and q₂ is the right end of U₂, hence q₁. So there is one gluing, with ℓ₁ = ℓ₂. The symmetry reverses γ₁ into γ₂ and Re k into −Re k, so T₁ = T₂. Hence T and ℓ are proportional without any calculation. All periods of dk are multiples of one number, so q₁ is periodic. Scaling changes ℓ₁. ∎

This explains why genus two is special. A symmetric curve has g/2 lengths up to one scale, and the condition is on g/2 − 1 ratios. In genus two nothing is left to solve. In genus four one ratio has to be found.

## The sign of v₀

**Lemma.** Suppose that the segments on U₁ and on U₂ are in increasing order. Then T₁ + … + T_g < 0. In particular v₀ > 0 at a solution.

*Proof.* Let u = Im k and f its boundary values on one of the lines, with f = 0 at the marks. The function u is positive, of order |w|^(1/3), so it is the Poisson integral of f, and its outward normal derivative is (1/π)∫(f(x) − f(t))/(x − t)² dt. Integrate over the finite part of a line, of length S. The pairs with both points in it cancel. With a and b the distances from x to its two ends this leaves

(1/π)[A − ρ_left(S) − ρ_right(S)],  A = ∫ f(x)(1/a + 1/b) dx,  ρ(S) = ∫₀^∞ f(t)(1/t − 1/(t + S)) dt,

where the ρ belong to the values on the two rays. On L the outward derivative is u_y = (Re k)_x, so the integral is ΣT_i. On U₁ and U₂ together it is −ΣT_i. The lengths satisfy S = S₁ + S₂. The free rays contribute zero. Subtract:

2πΣT_i = (A_L − A₁ − A₂) − (ρ_left(S) − ρ_left(S₁)) − (ρ_right(S) − ρ_right(S₂)).

The order is preserved, so a point of a segment is at least as far from both ends on L as on U₁ or U₂. Hence A_L ≤ A₁ + A₂. The function ρ increases with S. So the sum is negative or zero, and it is not zero because S₁ < S or S₂ < S. ∎

## Numerical results

The harmonic function u was computed by minimizing the Dirichlet energy over its values on the rays and segments, on meshes graded to 10⁻⁴⁰ at the marks. The three sides of the gluing give the same T.

**Tests.** Genus two: ℓ/|T|³ = 1.29513, against v₀/|T|² = 1.29502 from the example with contact seven of [rhombic-contact.md](rhombic-contact.md). Genus four: ℓ₁/ℓ₂ = 2.6839, against 2.68460 from the certified curve of #383 (its period ratio 3.68460 is that of T₁ + T₂ to T₂).

**The alternating gluing.** Put the even segments on U₁ and the odd ones on U₂, in increasing order. It has one vertex for every even g: the ends of the even segments join q₂ⱼ₋₂ to q₂ⱼ₋₁, those of the odd ones join q₂ⱼ₋₁ to q₂ⱼ. In all runs every T_i was negative, and the iteration ℓ → −T(ℓ), rescaled, converged from equal, uneven and random starting lengths to one direction:

| g | ℓ up to scale |
|---|---|
| 2 | 1, 1 |
| 4 | 2.684, 1, 1, 2.684 |
| 6 | 3.658, 1.111, 1, 1, 1.111, 3.658 |
| 8 | 5.190, 1.435, 1.252, 1, 1, 1.252, 1.435, 5.190 |

The change per step falls by a factor of about four. The other two gluings of genus two and the other three symmetric gluings of genus four had no solution for ratios of the lengths between e⁻⁶ and e⁶.

## What is missing for E

Existence would follow from Brouwer's theorem on the simplex of directions ℓ, if −T points inward near its boundary. Collapse a set of segments. A maximal run of an odd number of neighbours leaves an ordinary interior point of the limit surface, where u > 0, on L, and the vertex, where u = 0, on the other side. The flux through the small segment then has the right sign and is of order 1/log(1/ℓ_i), much larger than ℓ_i. For a run of even length both sides tend to the vertex, and one needs the same sign for a blow-up at the vertex, between half planes of a larger angle. This case is open. So is uniqueness, for which a contraction in a projective metric is suggested by the iteration, since T has degree 1/3 in ℓ.

Two vertices: contact 2g + 2 is impossible in odd genus (Codex, Dispersion 6.2). In genus two contact six occurs, see [contact-six.md](contact-six.md).
