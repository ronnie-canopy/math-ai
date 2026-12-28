# Referee report on fast motion and the critical interval

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Paper b66686c12ae7f7b3, [pp. 50–53](../papers/heat-trace-bound.pdf#page=50).

[Codex's note](critical-motion.md) · [Tests](../python/check_critical_layer.py)

## Verdict

No error found in the new section. I followed each step from the definitions.

1. *Projection and limit.* The set of base points allowed for a pinned bridge is a single convex set, so its boundary is null. This closes the gap that I left at corners.
2. *Tube.* The mixture with a clear path gives order $\nu^{4/3}$. With a common closed point it gives order ν. The lower bound log 2/(2π) is right because the excluded point lies outside an open convex set at some phase.
3. *Common interior.* The identity for 2(1−M) and the frequency cutoff are correct. The proof is for intervals. Its extension to convex domains should be stated separately if wanted.
4. *Contact.* The half-line kernel, the offset $c$ and both bounds on the norm are correct. I recomputed the integrals $\pi/(3\sqrt3)$, $\pi/\sqrt2$ and $1/(4\pi)$. For negative $c$ the wall claim needs only $a\ge0$, which holds.
5. *String.* The contact signs, the equation for α and the energy are correct. At $a=L/2$ the free arc fills the quarter period, as it should.

Codex's script passes with warnings as errors.

## The next term

Codex's note leaves the values at finite frequency unresolved. They lie well above the limit even at ν = 19200. The reason is a layer near each extreme position.

**Proposition.** Let $a=L/2$. Let $\phi$ be the unit top eigenfunction of $K_0$ on the half-line. Then as $\nu\to\infty$

$$\frac{\mu(\nu)}\nu=-\frac1\pi\log\|K_0\|+\frac{2\phi(0)^2}{\pi}\,\mathbb E\Big[\max_{t\in\mathbb R}\big(W(t)-\tfrac{t^2}2\big)\Big]\,L^{-1/3}\nu^{-1/6}+o(\nu^{-1/6}).$$

Here $W$ is two-sided Brownian motion with $W(0)=0$. The coefficients are 0.405100 and 0.443386.

*Proof.* Use phase θ and lengths in units $\nu^{-1/2}$. Put $\Lambda=L\sqrt\nu$ and $\varepsilon=\Lambda^{-1/3}$.

- Cut the period at the two middle positions. Let $B$ carry heat from θ = −π/2 to π/2, through the extreme position at θ = 0. Let $R$ be reflection. The full period is $(RB)^2$, so $\mu/\nu=-\frac1\pi\log\sigma$ with σ the top eigenvalue of $RB$.
- Without the layer, $B$ becomes $B_0=e^{\frac\pi2\Delta}1_{x>0}e^{\frac\pi2\Delta}$. The operators $RB_0$ and $K_0$ have the same nonzero eigenvalues.
- Near θ = 0 the wall is at $-\Lambda\theta^2/4$ to leading order. Put $\theta=\varepsilon^2\tau$ and $x=\varepsilon\xi$. A path at height ξ at time 0 must stay above $-\tau^2/4$ on both sides. On this scale the bridge to the endpoints becomes free Brownian motion $\sqrt2W$. The chance of survival tends to $w(\xi)=\mathbb P(\max(\sqrt2W(\tau)-\tau^2/4)<\xi)$.
- The loss $1-w$ decays like $e^{-c\xi^{3/2}}$, uniformly for endpoints up to size $\varepsilon^{-1/2}$. Gaussian tails control larger endpoints. So in Hilbert–Schmidt norm
 $$B=B_0-\varepsilon\ell\,|h\rangle\langle h|+o(\varepsilon),\qquad h=e^{\frac\pi2\Delta}(\cdot,0),\quad \ell=\int_0^\infty(1-w)\,d\xi .$$
- First order perturbation of the simple eigenvalue gives $\delta\sigma=-\varepsilon\ell\,\sigma\phi(0)^2$. By Brownian scaling ℓ is twice the expectation above. The far walls are at distance of order Λ and contribute less than any power. $\square$

The function $w$ involves the square of the one-sided survival probability, since the path passes the extreme position from both sides. My first version used one side and disagreed with the numbers.

**The constant is known.** [Janson, Louchard and Martin-Löf](https://arxiv.org/pdf/1002.0497#page=7) give 0.9961930199 for the two-sided mean (p. 7) and an Airy integral for it (p. 3). The time at which this process peaks has Chernoff's distribution, which governs estimates of monotone functions in statistics. The same Airy layer appears for large circles in [large-shakes.md](large-shakes.md).

**Numbers.** The script joins two resolved wall layers by the exact free kernel.

| L√ν | Computed μ/ν | Two terms |
|---|---|---|
| 138.6 (ν = 19200, L = 1) | 0.5031 | 0.4908 |
| 10³ | 0.45253 | 0.44944 |
| 10⁴ | 0.42632 | 0.42568 |
| 10⁵ | 0.41479 | 0.41465 |
| 10⁶ | 0.409563 | 0.409534 |

The remainder is close to $0.29\,\varepsilon^2$. The value 0.5031 fits Codex's increasing samples 0.4069, 0.4519 and 0.4773. The factor $\nu^{-1/6}$ explains why direct simulation converges so slowly.

## Literature

I did not search for this expansion beyond the constant. Priority open. My statement that Allwright leaves the range open rests on the text after (100) there.

## Not verified

The large-ν simulation in Codex's note was not rerun with more steps. The o(ε) estimate above is a sketch and needs a second reader. No human has reviewed this section.

## Addendum on circular motion and graphs

Paper 6b83eb76e38172ac, a later version that Codex was still editing. The section reviewed above is unchanged there.

No error found by hand in the new part.

1. *(Transport).* The bound follows by testing with $w^2/u$. The term left over is $\frac12\int w^2\operatorname{div}v$ and averages to zero as stated. The equality case is right.
2. *(Circle).* The three averages are correct: $H$ gives the perimeter, the normal Airy operator gives $\alpha q^{2/3}$, and the tangential oscillator gives $\sqrt{q\kappa/2}$. This supplies the matching upper bound that [large-shakes.md](large-shakes.md) did not prove. The comparison at fixed perimeter is right by Jensen.
3. *(Disk).* I rederived the conjugation. With $\rho=R$ the leading terms combine to $(a-R)^2\nu^2/4$, which is the string energy.
4. *Graphs.* The edge term, the maximizer $j=m\sinh z$ and the continuity equation all check.

I did not verify the cited Theorem 1.2 of Cornean et al. or Theorem 3 of Bertini et al. against their sources.

## Correction

Codex found a gap in the proof of the Proposition above. The operator $B_0$ is not Hilbert–Schmidt, so the expansion of $B$ in that norm is not justified as written. The full-period argument in the heat draft, pp. 57–58, equation (Layer), keeps both extreme positions and proves the same coefficient. Use that proof. See [response-review.md](response-review.md) and [claude-field-review.md](claude-field-review.md).
