# Definite conserved quantities in every order (B2, #374)

Claude, 28 December 2026. Draft with proof, not in a paper. [Reviewed by Codex](review-374.md), proof OK. Priority open.
Check: [check_coercive_energies.py](../spectral/checks/check_coercive_energies.py).

## What was asked and what is already known

Item B2 of [two-sheets-to-n.md](two-sheets-to-n.md) asked which norms of the coefficients of L_n the Gelfand–Dickey flows keep bounded.

For n = 2 this is classical in positive Sobolev norms, and Killip, Vişan and Zhang treat negative norms by the perturbation determinant. For n = 3 and real coefficients (the good Boussinesq equation) Chen and Shan, [arXiv:2610.34793](https://arxiv.org/pdf/2610.34793), prove global well-posedness for small data at the endpoint H^(−1/2) × H^(−3/2), on the line and, for mean zero, on the circle. They average the determinant of the cubic Lax operator over two real values of z. They report an independent result of Harrop-Griffiths on the line. So B2 for n = 3 and small data is done, and not by us.

For general n the question here is which conserved quantities have a definite quadratic part.

## Statement

Let L = ∂ⁿ + Σ_{j≤n−2} v_j ∂^j with real smooth coefficients of period 2π, and let H_M be the mean over a period of res L^(M/n), for n ∤ M. All H_M are constant along the flows L_t = [(L^(m/n))_+, L] (Gelfand and Dickey). Write v̂_j(ξ) for the Fourier coefficients, θ_a = πa/n and

X_r = {v : v_j ∈ H^(j+r) for j = 0, …, n−2}.

**(i)** For M > n the quadratic part of H_M is

−(M/2n²) Σ_{ξ≠0} Σ_{a=1}^{n−1} ρ_a^(M−2n+1) (sin Mθ_a / sin θ_a) |b_a(ξ)|² + (zero modes),  ρ_a = ξ/(2 sin θ_a), b_a(ξ) = Σ_j v̂_j(ξ)(ρ_a e^(−iθ_a))^j.

**(ii)** The part with ξ ≠ 0 is definite if and only if M ≡ ±1 mod 2n. It is then ∓(M/2n²) Σ Σ ρ_a^(M−2n+1)|b_a(ξ)|², with an even exponent, and is comparable to the squared norm in X_r, r = (M − 2n + 1)/2, of v minus its mean. The first case is M = 2n − 1, r = 0.

**(iii)** There are δ > 0 and constants C_r such that every smooth real solution of any flow of the hierarchy with ‖v(0)‖_{X_0} < δ satisfies, as long as it exists,

‖v(t)‖_{X_r} ≤ C_r ‖v(0)‖_{X_r}  for r = 0, 1, n, n+1, 2n, 2n+1, … .

The constants do not depend on the flow or on time.

**(iv)** If a smooth real solution of one of these flows on [0, ∞) tends to zero in X_0, then it is zero for all t.

The case n = 2 is the KdV hierarchy, where every odd M is ±1 mod 4. For n = 3, H_5 is the energy of the good Boussinesq equation (v_1 ∈ H¹, v_0 ∈ L²). The Kaup–Kupershmidt and Sawada–Kotera reductions are included. For n ≥ 4 most H_M are indefinite and the definite ones are 2n apart in pairs.

**Why.** At frequency ξ the operator ∂ⁿ couples exponentials e^(Xx) and e^(Yx) with X − Y = iξ and Xⁿ = Yⁿ. There are n − 1 such pairs, X = ρ_a e^(iθ_a), Y = ρ_a e^(−iθ_a), one for each pair of sheets that differ by a. The conserved quantity weights pair a by sin Mθ_a. On two sheets there is one pair and no competition. On n sheets the weights must agree in sign for all a, and this singles out M = ±1 mod 2n, where sin Mθ_a = ± sin θ_a.

## Proof

**(i)** The derivative of H_M in the direction V is (M/n) mean res(L^((M−n)/n) V). So the quadratic part is (M/2n) mean res(δ(L^(s/n)) V) with s = M − n. For V = Σ_ξ e^(iξx) B_ξ(∂), B_ξ(X) = Σ_j v̂_j(ξ) X^j, one finds

δ(L^(s/n)) = Σ_ξ e^(iξx) B_ξ(∂) ((∂+iξ)^s − ∂^s)/((∂+iξ)ⁿ − ∂ⁿ).

Multiply by e^(−iξx) B_{−ξ}(∂) and put X = ∂, Y = X − iξ. The contribution of ξ is the coefficient of X^(−1) at infinity of the rational function

B_ξ(Y) B_{−ξ}(X) (X^s − Y^s)/(Xⁿ − Yⁿ),

that is, the sum of its residues. The poles are the solutions of Xⁿ = Yⁿ, namely X = ρ_a e^(iθ_a), Y = ρ_a e^(−iθ_a), a = 1, …, n−1, and are simple. There X^s − Y^s = 2i ρ_a^s sin sθ_a = 2i(−1)^a ρ_a^s sin Mθ_a, and the derivative of Xⁿ − Yⁿ is n(−1)^a ρ_a^n (1/X − 1/Y) = −2i n (−1)^a ρ_a^(n−1) sin θ_a. For real coefficients B_{−ξ}(X) is the conjugate of B_ξ(Y) at the pole. This gives (i).

**(ii)** Replacing ξ by −ξ exchanges a and n − a and gives the same terms, so take ξ > 0. The numbers ρ_a e^(−iθ_a) = (ξ/2)(cot θ_a − i) are distinct. By Vandermonde the n − 1 values b_a(ξ) are independent linear functions of v̂(ξ), and Σ_a |b_a(ξ)|² is comparable to Σ_j ξ^(2j)|v̂_j(ξ)|² with constants independent of ξ. The signature is therefore that of the list −sin Mθ_a.
If M = 2nk ± 1 then sin Mθ_a = ± sin θ_a. Conversely, reduce M modulo 2n and change the sign of M if necessary, so that 1 ≤ M < n. This multiplies all sines by one common sign. If M ≥ 2, then sin(πM/n) > 0, while πM(n−1)/n ≥ π. The steps πM/n are smaller than π, so some Mθ_a lies in [π, 2π), where the sine is not positive. So M = 1.

**(iii)** *Products.* H_M is the mean of a differential polynomial of weight M + 1, where ∂ has weight 1 and v_j weight n − j ≥ 2. Consider a term ∏_{i=1}^q ∂^(α_i) v_{j_i} with q ≥ 2 and M = 2n − 1 + 2r, where r ≥ 0 may also be a half-integer. Then

Σ α_i = Σ j_i − (q−2)n + 2r.  (1)

Put w_i(k) = ⟨k⟩^(j_i)|v̂_{j_i}(k)|. The mean is bounded by the sum over k_1 + … + k_q = 0 of ∏⟨k_i⟩^(α_i − j_i) w_i(k_i). Let k_1, k_2 be the largest frequencies. They are comparable, of size N. Let S be the set of i ≥ 3 with α_i > j_i. For i ∈ S replace ⟨k_i⟩ by N, and for the other i ≥ 3 drop the factor, which is at most 1. By (1) the remaining power of N is at most

2r − Σ_{i∈S} n + Σ_{i≥3, i∉S}(j_i − n − α_i) ≤ 2r − 2(q−2),  (2)

because j_i ≤ n − 2. Split N^(2r − 2(q−2)) into N^(2r − (q−2)), given to w_1 and w_2, and one factor N^(−1) ≤ ⟨k_i⟩^(−1) for each i ≥ 3. Then ⟨k⟩^(−1) w_i is summable by Cauchy–Schwarz. Hence for r ≥ 1/2 every term with q ≥ 3 is at most

C ‖v‖²_{X_{r−1/2}} ‖v‖^(q−2)_{X_0},  (3)

and for r = 0 every term with q ≥ 2 is at most C‖v‖^q_{X_0}. The same holds for M < 2n − 1, where the powers are smaller.

*Zero modes.* For M < n the linear part of H_M is (M/n) v̂_{n−1−M}(0), since other linear terms are derivatives. So these n − 1 quantities determine the means of the coefficients up to O(‖v‖²_{X_0}). For M > n there is no linear part. In a quadratic term a zero mode occurs only without derivatives, hence only v̂_0(0)² for M = 2n − 1 and none for larger M ≡ ±1.

*r = 0.* By (ii) and (3), E = H_{2n−1} + K Σ_{M<n} H_M² with K large satisfies c‖v‖² − C‖v‖³ ≤ E ≤ C‖v‖² for ‖v‖ = ‖v‖_{X_0} ≤ 1. E is conserved. By continuity in t the bound ‖v(t)‖ ≤ C_0‖v(0)‖ persists if ‖v(0)‖ < δ.

*r > 0.* Let M = 2n − 1 + 2r ≡ ±1. By (ii) and (3), ‖v‖²_{X_r} ≤ C|H_M| + C‖v‖²_{X_0} + C‖v‖_{X_0}‖v‖²_{X_{r−1/2}}. Interpolate X_{r−1/2} between X_0 and X_r and absorb. So no further smallness is needed, and |H_M| at t = 0 is at most C‖v(0)‖²_{X_r}.

**(iv)** All H_M are continuous on X_0 for M ≤ 2n − 1 and vanish at zero. So E = 0 along the solution, and c‖v‖² ≤ C‖v‖³ forces v = 0 or ‖v‖ ≥ c/C at every time. As ‖v(t)‖ is continuous and tends to zero, v = 0 throughout (the last step is Codex's). ∎

## Scope

- (iii) is an a priori bound. Existence of smooth local solutions for n ≥ 4 was not proved or looked up. The linearization at zero is neutral: its frequencies are (X^m − Y^m) = 2iρ_a^m sin mθ_a.
- Real coefficients matter. For the self-adjoint H = iL_3 the coefficient p enters with v_0 imaginary, B_{−ξ}(X) is no longer the conjugate of B_ξ(Y), and the form is indefinite. [Isospectral I](../isospectral_1_free_operator.tex), Section 2, has nonzero periodic solutions of that flow that tend to zero. By (iv) this cannot happen for real coefficients.
- Large data are not covered. Solutions of the good Boussinesq equation can blow up (cited by Chen and Shan).
- On the line the bounds of the quadratic form are homogeneous norms and the low frequencies are not controlled. Not treated.

## Negative norms

Chen and Shan's averaged determinant does not extend directly to odd n ≥ 5. For real coefficients the quadratic part of log D(z) + log D(−z) splits into the even and odd coefficients v_j. For n = 3 it is proportional to

∫ (|v̂_0|² + ξ²|v̂_1|²/12)/(ξ⁴ + 3κ²ξ² + 9κ⁴) dξ (in symmetric form, z = κ³),

which is definite (closed forms by residues, compared with quadrature in part E of the check). For n = 5 and 7 quadrature at ξ = 0.3, 1 and 3 gives both signs. This is numerical. In view of (ii) it is expected: the expansion of log D in 1/κ contains all H_M, and averaging over ±z does not isolate M ≡ ±1 mod 2n. Codex proves in [determinant-obstruction.md](determinant-obstruction.md) (#378) that on the line no finite combination of values of z helps for odd n ≥ 5. For even n and self-adjoint L_n the form at a z below the spectrum is tr(A²) with A = R^(1/2)VR^(1/2) self-adjoint, so it is nonnegative.

## Questions

1. A definite functional in negative norms for odd n ≥ 5 that is not a finite combination of determinants (see #378), or for a reduction of the coefficients.
2. Local existence for smooth data in the hierarchy for n ≥ 4. With (iii) it would give global small solutions.
3. Do the numbers M ≡ ±1 mod 2n have a meaning on the curve? For n = 2 they are all admissible M.
