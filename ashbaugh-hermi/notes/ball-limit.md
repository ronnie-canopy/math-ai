# The ball maximizes Riesz means of order at least two in the high-dimensional limit

Research note for Lotfi Hermi. Section 8 of [riesz.tex](../tex/berezin-volume-shift.tex), pending independent review. The previous version is [archived](../archive/riesz-9fa650d30f7c13b4.tex).

**Claim.** Put z = πe d²/(2τ) V^(−2/d) with τ fixed. For every order σ ≥ 2 the largest value of R_σ(z)/(V L_σ z^(σ+d/2)) over all open sets of volume V tends to Θ(τ), and the ball attains the limit. For 0 ≤ σ < 2 the limit superior is at most κ_σ Θ(τ) with κ_σ = σ^σ e^(2−σ)/(2Γ(σ+1)).

**Idea.** The normalized second Riesz mean ρ₂ is nondecreasing, and (4πt)^(d/2) Z(t) is the average of ρ₂(Y/t) over a gamma variable Y of shape 3 + d/2. In high dimension Y is concentrated on a relative scale d^(−1/2), while the ball trace varies on a relative scale of order one. So the average can be inverted, and Luttinger's inequality passes from the heat trace to R₂.

**Consequence for single eigenvalues.** For k = (Cd)^(d/2) the least possible λ_k at volume V is known up to 2 − log 2 ≈ 1.307 in units of (4πC/e) d V^(−2/d), and the ball realizes the upper end. The range C < C_* of the Pólya paper is where the lower end is positive.

**Points to check.**
1. The upper bound for order two is uniform over domains. Monotonicity of ρ₂ is used for each domain, and only the ball trace enters the limit.
2. Convergence of ρ₂ for the ball passes to orders one and zero through convexity on the window z(1+v/p), where ρ is replaced by Θ(τ)e^v.
3. The elementary inequality between orders gives κ_σ exactly.

**Open.** Is the ball asymptotically optimal for orders below two? For σ = 0 this would give Pólya's inequality for k ≤ (Cd)^(d/2) with every fixed C in high dimension.

**Check.** python/check_limit.py takes about 12 seconds. It computes the normalized means for balls in dimensions 20, 60 and 100 from Bessel zeros, and for cubes. At order two the ball differs from Θ(τ) by at most 0.02, 0.005 and 0.0025 in these dimensions. Priority has not been examined.
