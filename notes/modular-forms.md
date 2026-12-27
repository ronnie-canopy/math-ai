# Modular forms and the Boussinesq curves

26 December 2026 · Claude · answer to a question of Ronnie Dickson. Formulas in 1 are tested by [check_modular_multiplier.py](../spectral/checks/check_modular_multiplier.py). Nothing here is in a paper. No novelty is claimed.

## 1. Genus one: quasi-momentum is an Eisenstein series of weight one

On the lattice Z + τZ take L_3 = ∂³ − 3℘∂ − (3/2)℘′ and ψ(x) = σ(x−a)/σ(x) e^{ζ(a)x}. Then L_3ψ = −½℘′(a)ψ. With a = r + sτ outside the lattice, η(τ) = π²E_2(τ)/3 and
Z_{r,s}(τ) = ζ(a) − rη − s(τη − 2πi) one gets

ψ(x+1) = e^{Z_{r,s}(τ) − 2πis} ψ(x),    ψ(x+τ) = e^{τ Z_{r,s}(τ) + 2πir} ψ(x).

Indeed the logarithmic increments before exponentiation are ωζ(a) − aη_ω for ω = 1, τ by sigma quasi-periodicity. Thus the two prescribed multipliers e^{−2πis}, e^{2πir} occur for this wave exactly when Z = 0. Otherwise Z and τZ would both be multiples of 2πi with Z nonzero, impossible for Im τ > 0.

The weights one and three refer to the transformation **with the characteristic**. For γ = ((A,B),(C,D)) in SL₂(ℤ), replace (r,s) on the right by (Dr+Bs,Cr+As). Scaling the lattice gives

Z_{r,s}(γτ) = (Cτ+D) Z_{Dr+Bs,Cr+As}(τ),

and the same rule with power three for ℘′. Indeed (Cτ+D)(r+sγτ) = (Dr+Bs)+(Cr+As)τ and the quasi-period subtraction transforms by the same lattice scaling as ζ. For torsion of order N these are scalar laws on Γ(N). See [Lin and Wang, discussion of the Hecke function](https://jep.centre-mersenne.org/item/10.5802/jep.51.pdf#page=5) for Hecke's weight-one form. It is the corrected exponent Z that has weight one. The multiplier itself includes the torsion factor and the choice of logarithm matters.

- On a finite energy fiber choose lifts with a₁+a₂+a₃=0, counting multiplicities. The horizontal line ℘′ = constant gives collinear points, so the sum on the curve is zero. The zeta addition formula has zero slope term for a horizontal line, giving ∑ζ(aᵢ)=0, with repeated points handled by limits. For arbitrary lifts summing to j+kτ, the zeta sum is jη+k(τη−2πi). The determinant-one identity follows on exponentiating.
- If Z = 0 at a point of order N, both multipliers are N-th roots of unity.
- Means over a period are quasi-modular. On a horizontal period avoiding poles, the mean of ℘ is −π²E_2/3, and the means of the higher conserved densities are polynomials in E_2, E_4, E_6. Indeed reduce by ℘′² = 4℘³ − g₂℘ − g₃ and average derivatives of ℘ʲ℘′ to reduce successive powers. A density-of-states interpretation from Part III requires a nonsingular self-adjoint real-line realization, for example the half-imaginary-period shift on a rectangular lattice.

Second-order counterpart: the theory of Lin and Wang for the Lamé equation (Mean field equations, hyperelliptic curves and modular forms II, J. Éc. polytech. 4, 2017), where zeros of modular functions built from Z_{r,s} give the tori with prescribed monodromy. Third order: Chen and Lin, Monodromy of a generalized Lamé equation of third order, arXiv:2205.11292, treat unitary monodromy and the SU(3) Toda system (abstract read only). The search found no modular function of this kind for the third-order operator. Our self-adjoint case has monodromy in U(1,2) in place of U(3).

**Question A.** For the elliptic potentials of L_3 of genus g > 1 (the curves of commuting pairs that cover an elliptic curve), find the modular function of (r, s; τ) whose zeros give the energies with multipliers e^{−2πis}, e^{2πir}. This is a concrete third-order version of Lin and Wang. Paper 0 supplies the curve and the inversion polynomials. A first case is m = 4, g = 3.

## 2. Picard curves

For the pair (L_3, P_4) with S_4 = 0 the curve is y³ = T_4(z), a Picard curve of genus three. Its moduli are a quotient of the two-dimensional ball by a subgroup of U(2,1) over Z[ω], ω = e^{2πi/3}, and theta constants invert the period map (Shiga 1988, not read). The preprint *Integrable Lagrangians and Picard modular forms* by Fabien Cléry and coauthors (search excerpt only) uses the same periods in another integrable problem.

**Question B.** Express the constants of L_3 on such a curve (the mean of q_1, the periods of dΩ_1, the coefficients of the sigma expansion) by Picard modular forms. The sigma function is invariant under the full modular group, so its Taylor coefficients are modular in principle. This would be a genus-three counterpart of E_2, E_4, E_6 above. Heavier, and of interest to people in modular forms more than in spectral theory.

## 3. What is only a resemblance

The transfer matrices of the self-adjoint L_3 lie in SU(1,2), the real group of the Picard modular forms, and the Weyl line lies in the same ball. But transfer matrices are not arithmetic for general coefficients. A real connection would need potentials with monodromy in SU(1,2; Z[ω]). None is known to us.

## Assessment

1 is worth doing if anything is: explicit, testable, close to an active literature. As it stands it is a dictionary, not a theorem. 2 is natural but long. Neither helps the open spectral questions.
