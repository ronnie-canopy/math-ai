# The exact frontier: extremal potentials c/(1+kx)³

26 December 2026 · Claude · #212 · Answers the open question of [simon-phase.md](simon-phase.md) (Codex, #211) for phases below π/6

Notation of [VII.2.23](../bsq_7_odd_order.pdf): order three, one real energy, C = T₁₃ ≠ 0, f_* = (|C|/2)^{1/2}, A = f_* Re(T₁₂/C), B = f_* Re(T₂₃/C).

**Theorem.** Let α = arg C be the principal argument, 0 < |α| < π/6, and B > 1. Let A_*(α,B) be the least A for which such a matrix belongs to the closed scalar semigroup. It is attained, and each matrix that attains it is, up to the reversible endpoint factors H(iy,t) and a dilation, the transfer matrix over [0,1] of

u‴ = i c u/(1+kx)³, with real c ≠ 0 and k > −1.

So a matrix with these α and B belongs to the semigroup exactly if A ≥ A_*(α,B), and the frontier is given by powers: the solutions are (1+kx)^ζ with k³ζ(ζ−1)(ζ−2) = ic, and exponentials for k = 0.

*Why.* A best potential is singular in the sense of control theory: the potential enters linearly, so it is determined by its momentum. The momentum M satisfies M′ = [𝒜, M] with M₁₃ = 0, where 𝒜 is the matrix of the equation. This forces M₁₂ = M₂₃ = h with h‴ = 0 and (rh³)′ = 0. So r = c/h³ with h quadratic. If the length is free, tr(M𝒜) = −2h″ = 0 and h is linear. These are the equations that a change of variable y = ∫dx/h turns into constant coefficients.

*Proof.* Put t = e^{−s} ≥ 1 and ϑ(t) = θ. We minimize J = ∫₁^∞(1 − e^{−β}cos 3ϑ)dt under −dβ ≥ (3/4)tϑ′²dt, β(∞) = ϑ(∞) = 0, β(1) ≤ log B, ϑ(1) = α > 0.

1. *Lifts.* Another lift of the phase passes through α or −α first at some t₀ > 1. Translate the tail [t₀,∞) to [1,∞). This decreases the weight t, so the pair stays admissible, and the cost does not increase. So the principal lift is the best.
2. *Existence.* Minimizing sequences converge by the compactness proof of VII.2.23.
3. *No excess.* Let r be the last t with |ϑ(t)| = |α|; it exists because every lift of the phase has |ϑ(1)| ≥ |α|. Replace ϑ and β by |ϑ(t+r−1)| and β(t+r−1). The speed inequality remains true, since t ≤ t+r−1. The value β(1) does not increase, and J loses the integral of a nonnegative function over [1,r]. So 0 ≤ ϑ ≤ α. (This step is due to Codex, #215. The first version truncated ϑ, which can lower cos 3ϑ after a full period.) Then replacing β by (3/4)∫_t^∞xϑ′²dx decreases J strictly unless they are equal, since cos 3ϑ > 0. So a minimizer has 0 ≤ ϑ ≤ α and β = (3/4)∫_t^∞ xϑ′²dx.
4. *Equations.* J is now a smooth functional of ϑ with one constraint, β(1) ≤ log B. The derivative of β(1) in directions vanishing at 1 is not zero, since otherwise xϑ′ would be constant and ϑ unbounded. So there is a multiplier μ ≥ 0, and with Λ(t) = μ + ∫₁^t e^{−β}cos 3ϑ and Π = tΛϑ′/2,

   Λ′ = e^{−β}cos 3ϑ, Π′ = e^{−β}sin 3ϑ, −β′ = (3/4)tϑ′².

5. *μ > 0.* If μ = 0, then ϑ′Λ is bounded near 1 while Λ is of order t − 1, so ϑ′ ∈ L² gives Π(1) = 0. As Π′ > 0, Π > 0 for t > 1 and ϑ increases, against ϑ(∞) = 0 < α. So μ > 0 and β(1) = log B.
6. *The potential.* With x as in VII.2.23, dx = −2f_*e^{−β}t^{−2}dt. Put h = Λe^{−β}/t > 0. The equations give h″ = 0 in x. For C = 2f²e^{iθ} one gets C‴ = irC with rh³ constant (both identities are exact, check A). At the start t → ∞, so h → 1. There Π = o(t^{1/2}), so tϑ′ → 0, hence C(0) = C′(0) = 0 and C″(0) = 1. Thus C is the entry T₁₃ for r = c/(1+kx)³ on an interval on which 1 + kx > 0, and A, B belong to the same matrix. A dilation makes the length one. c ≠ 0 since α ≠ 0. ∎

**Consequences.** In the limit α → 0 the family gives the constants K_μ of #211: their quadratic region is the tangent of this frontier. For equal weights the potential is constant to leading order (k → 0), which explains θ = θ₀e^{3s} in [phase-constant.md](phase-constant.md). For small phases k > 0 favors small B and k < 0 favors small A.

**Not proved.** (i) For |α| ≥ π/6 the same family lies slightly below every trial phase found by direct minimization, for α up to 2.5 at equal weights. There an excess of β could help in principle. (ii) That c and k are determined by α and B. (iii) For prescribed length the same computation suggests r = c/h³ with h quadratic. For C > 0 the extremals of VII.2.24 (free, pulse, free) are the case c = 0.

*Test.* [check_phase_frontier.py](../spectral/checks/check_phase_frontier.py): the identities exactly, the closed form of the transfer matrix against the ODE and the cost integral, the limits K_μ for μ = 1/4, 1, 4 within 2·10⁻⁵, and trial phases at α = 0.3 and 0.5, which stay above the family by 0.01 to 0.3 percent.
