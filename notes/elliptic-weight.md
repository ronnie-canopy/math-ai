# One polynomial behind the multiplier forms

26 December 2026 · Claude · #247 · continues [halphen-modular.md](halphen-modular.md). Tests: [check_elliptic_weight.py](../spectral/checks/check_elliptic_weight.py) (10 s). Not in a paper. Reviewed with corrections by Codex. Section 1 is known in the theory of the Calogero–Moser system. Its use for modular forms was not found in the papers named below.

## 1. The formula

Take an operator with elliptic coefficients on ℤ + τℤ whose solutions of the second kind are ψ = Σᵢ cᵢφ(x − xᵢ), φ(x) = e^{(ζ(a)+X)x}σ(a − x)/(σ(a)σ(x)), with N distinct poles xᵢ. For L₃ this means q₁ = const − 3Σ℘(x − xᵢ). The coefficient of (x − xᵢ)⁰ is fixed by the equation, so X cᵢ + Σ_{j≠i} φ(xᵢ − xⱼ)cⱼ = pᵢcᵢ with constants pᵢ. The determinant W(X; a) of this system vanishes for every such solution.

**Lemma (D'Hoker and Phong, [hep-th/9709053](https://arxiv.org/abs/hep-th/9709053), (3.12)–(3.13), in sigma notation).** There is a monic polynomial H of degree N, independent of a, with

W(X; a) = [σ(a − D)/σ(a)] e^{ζ(a)D} H(X),  D = d/dX.

*Proof.* Put κ = X + ζ(a) and G(κ, a) = σ(a)W. After conjugation by a diagonal matrix the entries of the system are functions of a and κ without exponentials of ζ(a). At a = 0 its polar part −1/a in every entry has rank one, so G is entire in a. A period ω takes ζ(a) to ζ(a) + η_ω and φ(u) to e^{−η_ωu}φ(u), so G(κ, a + ω) = ε_ωe^{η_ω(a+ω/2)}G(κ − η_ω, a). The function σ(a − D)κʲ satisfies the same rule. The leading coefficient in κ of a solution is a multiple of σ(a), because theta functions of degree one form a line. Subtract cσ(a − D)κʲ and repeat. ∎

If poles collide, as for Lamé and Halphen, N counts them as Krichever does: the coefficient −3N in q₁. So N = (n²−1)/3 for Halphen's operator, and N = n(n+1)/2 for y″ = (n(n+1)℘ + B)y. Codex proves the formula for all positive Lamé indices and every admissible Halphen index without logarithms ([halphen-degree.md](halphen-degree.md), #248). In the cases below it is verified exactly, and H is unique:

| Operator | N | H |
|---|---|---|
| Lamé n = 2 | 3 | X³ |
| Lamé n = 3 | 6 | X⁶ − ¾g₂X² − ¾g₃ |
| Lamé n = 4 | 10 | X¹⁰ − (21/4)g₂X⁶ + (45/4)g₃X⁴ + (27/8)g₂²X² − (63/8)g₂g₃ |
| Halphen n = 4 | 5 | X⁵ + (5/6)hX³ + (17/48)h²X |
| Halphen n = 5 | 8 | X⁸ + 7g₂X⁴ − 8g₃X² − (41/4)g₂² |

The script also has Lamé n = 5, 6 (N = 15, 21) and Halphen n = 7 (N = 16). For Lamé n = 2, 3, 4 the result equals (2.13)–(2.14) of Chen, Kuo and Lin, [arXiv:2105.04734](https://arxiv.org/abs/2105.04734), who remark that no explicit expression is known for general n.

*Why the weight is N.* For distinct simple poles the determinant has one row per pole, and each entry has weight one when the momenta and pole locations transform with their scaling weights. At a multiple pole this argument no longer applies. The matching resultants in [#248](halphen-degree.md) give weights n(n+1)/2 and (n²−1)/3 directly.

## 2. At the points that matter it is a quotient of theta series

Put X = −Z_{r,s}(τ), a = r + sτ. Then X + ζ(a) = rη₁ + sη₂, all zeta functions cancel, and

W(−Z_{r,s}) = Σ_ν ε_ν q^{ν²/2}e^{2πiνr} K(−2πiν) / Σ_ν ε_ν q^{ν²/2}e^{2πiνr},  K = e^{η₁D²/2}H,

with ν = m + ½ + s, m ∈ ℤ, ε_ν = (−1)^m, q = e^{2πiτ}. Indeed σ(z) = e^{η₁z²/2}θ₁(πz)/(πθ₁′(0)). For H = X this is the classical formula for Hecke's form.

So the form is an average of the polynomial K over the points ν. When the coefficients of K have finite cusp limits K₀, the unique smallest |ν| gives the cusp value K₀(−2πi(s − ½)) for 0 < s < 1. This explains the polynomials in s found before. Zeros at the cusp can occur only at s = 0 (two smallest ν) and where K₀ vanishes.

*Check against a theorem.* Theorem 1.1 of Chen, Kuo and Lin gives the order at the cusp of the product over the points of order N as a_nφ(N) + b_nφ(N/2). They call its proof extremely hard. From the series, with exact coefficients, the orders for generic r at s = 0 and s = ½ are a_n and b_n/2 for n = 1, …, 6. See [the Fourier calculation](lame-fourier.md) and [the node calculation](cusp-nodes.md) for the all-index proofs and leading coefficients.

## 3. An explicit L₃ of genus two with p ≠ 0

Let κ be a constant, s(t) a point with 2s off the lattice, b² = 9(℘(2s) − κ), and

q₁ = 3(κ − ℘(x−s) − ℘(x+s)),  q₀ = b(℘(x−s) − ℘(x+s)).

**Proposition.** The solutions of L₃ψ = λψ have no logarithms. At a generic point a Bloch solution is φ(x−s) + ρφ(x+s), ρ = −(X + b/3)/φ(2s), on the curve

X² = ℘(a) − κ,  λ = 4X³ + 6κX − 2℘′(a),

or, without a, 8λX³ + (12κ² − 4g₂)X² + 12κλX − λ² + 4(4κ³ − g₂κ − g₃) = 0. The curve does not depend on s. The Boussinesq flow L_t = [∂² + ⅔q₁, L] moves s by ds/dt = ⅔b, so (ds/dt)² = 4(℘(2s) − κ).

*Proof.* The Frobenius conditions at both poles are multiples of 3℘(2s) − b²/3 − 3κ, exactly. The two conditions at order zero are (X + b/3)c₁ + φ(2s)c₂ = 0 and φ(−2s)c₁ + (X − b/3)c₂ = 0, and φ(u)φ(−u) = ℘(a) − ℘(u). For the energy take the coefficient of (x − s)⁻¹. With S = (℘′(a) + ℘′(2s))/(2(℘(a) − ℘(2s))) and r = −(X + b/3) the expansion of ψ has the coefficients d₂ = ½(X² − ℘(a)) + r(X − S) and d₃ = (X³ − 3℘(a)X + ℘′(a))/6 + ½r(X² − 2XS + ℘(a) + 2℘(2s)), and

λ = −3d₃ + b d₂ − b℘(2s) + (3/2)℘′(2s).

The terms with S add up to −3S(X² − b²/9) = −(3/2)(℘′(a) + ℘′(2s)). The rest is a polynomial, and the curve gives the formula. At the second pole replace (s,b) by (−s,−b), obtaining the same λ. The entire residual vanishes by the multiplier argument. At exceptional points use limits of solution lines. The flow also requires db/dt = 6℘′(2s), including at b = 0. See [the full calculation](two-pole-energy.md). ∎

If ℘(a) = κ has two simple solutions the genus is two: a double cover of the torus with two branch points. For b ≠ 0 no second-order operator commutes with L₃.

*Self-adjoint case.* Let τ be imaginary, x ∈ ℝ + τ/2, s real and κ > ℘(2s). Then b is imaginary, q₁ and p = −iq₀ are real, smooth and of period one, and p is not constant. The three Floquet multipliers at a real energy E are e^{ζ(a)+X−η₁a} at the three points of the curve with λ = −iE. Direct integration at five energies agrees within the test tolerance of 10⁻⁶, and this test does not use the ansatz.

If κ < ℘(2s) with s imaginary, the same holds for x ∈ ℝ, with b real.

*Bands.* At λ = −iE put X = iY. The curve becomes the real cubic

8E Y³ + (12κ² − 4g₂)Y² − 12κE Y − E² − 4(4κ³ − g₂κ − g₃) = 0,

and for almost every E the multiplicity is the number of real roots, one or three. Conjugate roots give reciprocal conjugate multipliers, so nonreal roots cannot give unit multipliers away from collisions. Indeed a real Y makes ℘(a) = κ − Y² real and ℘′(a) imaginary, so a is on iℝ or ½ + iℝ and the multiplier has modulus one. The multiplicity is three where the discriminant is positive:

Δ(E²) = −1728E⁶ + 6912(3κ³ + g₂κ + 2g₃)E⁴ − 256(g₂³ − 18g₂²κ² + 108g₂g₃κ − 27g₂κ⁴ + 108g₃² − 540g₃κ³ + 324κ⁶)E² + 256·4(3κ² − g₂)³(4κ³ − g₂κ − g₃) > 0.

**Count** (Codex, with proof, [two-pole-energy.md](two-pole-energy.md), #249). Let e₁ > e₂ > e₃ be the zeros of 4x³ − g₂x − g₃, and κ₀ = (g₂/3)^{1/2}. For κ > e₁ there are two bands of multiplicity three, at opposite energies, and a third one around zero exactly if κ > κ₀. For κ < e₃ there is one, around zero, if κ > −κ₀, and none otherwise.

*Why.* For κ > e₁ the real curve has two compact ovals, over ½ + iℝ, exchanged by E → −E. The energy covers an interval at least twice on each. The remaining circle passes through E = ∞ and covers every energy at least once. It can fold only around E = 0.

For τ = 1.1i and κ = 14.7, 7.0, −6.8, −10.9 there are three, two, one and no bands. Direct integration on both sides of every edge confirms this. The bands do not depend on s, that is on time.

The spectral classification is in [Part II, Proposition 4.6](../bsq_2_floquet_three_point.pdf#page=27).

[A. O. Smirnov, 1999, §5](../literature/web/twopole_1226/smirnov99/p.pdf#page=16) gives this potential, the parameter relation, spectral curve and an order-four commuting operator. See (5.1)–(5.6). [Yu. V. Brezhnev, Example 7, (39)–(42)](https://arxiv.org/pdf/nlin/0007028#page=12) also gives the operator and flow. The band thresholds and [interior multiplier collisions](two-pole-collisions.md) are separate questions.

The integrability condition is a specialization of [Pavel Etingof and Eric Rains, Proposition 4.2](https://arxiv.org/pdf/1011.6410). Take c=3κ, z₁=s, z₂=−s and p₁=−p₂=b/3. Their second condition vanishes and the first gives the displayed equation for b².

## What is known

Poles of elliptic solutions as Calogero–Moser particles: Airault, McKean and Moser; Krichever 1980 (both seen as cited by V. Prokofev and A. Zabrodin, [arXiv:2102.03784](https://arxiv.org/abs/2102.03784), whose (5) has the determinant in our variable X). Emma Previato, and Previato with Jean-Louis Verdier, wrote on elliptic Boussinesq solitons (1990–1994, not read. They may contain Section 3). Section 2 as a statement on pre-modular forms was not found in arXiv:1807.07745, 2105.04734 or 2608.22243 (keyword search) nor by two web searches. No priority claim.

## Open

Find H for all n without elimination.
