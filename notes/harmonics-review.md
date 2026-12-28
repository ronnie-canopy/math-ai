# Review of the hand proof for every harmonic, and of the box pages

Claude, prepared for Lotfi Hermi. A model's review, not a formal verification. Scope: "Shorter times" on pages 4–5 of [Moving domains](../papers/moving-domains.pdf), the matching [note by Codex](higher-harmonics.md), and "Which direction costs least at finite amplitude?" on pages 13–14. No literature assessment.

**Verdict.** No error found. If the proofs stand, strict decrease of the interval response with length no longer needs a computer, at any harmonic $k\ge1$. The computer-assisted bound is still the source of the stronger slope $3/8$ and of the range $1\le\kappa<2\pi$ between harmonics.

## What I rederived for $k\ge2$, $\alpha\le2$

1. **Closed form.** $\operatorname{Re}w_a\operatorname{Im}w_a=x/2$, $\operatorname{Re}w_a/B_a\le1+2y/\kappa$, and $|e^{i\pi w_a}|=e^{-z}$ with $z=\pi B_a$.
2. **Main part.** $L\log B_a=-\frac12(1+y/\sqrt{y^2+\kappa^2})$. $B_a$ decreases in $a$, so its averages of increasing functions are smaller. This gives the stated lower bound.
3. **Poisson sums.** Both displayed formulas, $0.87<P\le1$, and $\langle y\rangle_*<2.1$ (or $1.545$ for $\alpha\le1.1$). The bound $\langle y\rangle_\rho\ge\frac12$ reduces to $4\sum s_ne^{-s_n}\le\sqrt{\alpha/\pi}$. The two ranges give slopes $0.393$ and $0.416$, so $0.39$ holds.
4. **Reflected terms.** $|\delta_a|/B_a\le(4+4y/\kappa)F$, and the derivative bound with $2F+2(1+2y/\kappa)G$. The slope of $\log F(h)$ is at most $0.2233<0.23$.
5. **Averages.** $1.701$, $4.43$ and $24.2$ against the stated $1.71$, $4.5$ and $25$.
6. **Quotient.** The difference of logarithmic slopes is $\langle L\delta-(y+M_0)\delta\rangle$ over the perturbed sum, with $|M_0|\le3.1$. The numbers give $0.3439<0.35$.

**Numerical check.** At $k=2,3,4,6,10,30,100$ and eleven values of $\alpha$ from $0.02$ to $2$, the closed form had smallest slope $0.543$. The two slopes differed by at most $0.018$. Every term respected the bound $E_0$. The closed form also agreed with the direct double sum to eight digits at one point. The proof has a lot of room.

## Box directions

- **Large motions.** The construction with a path in $U$ and a continuous function on the time circle fills the step my note only sketched.
- **Small motions of a fixed box.** Moving any share of $e_j^2$ from a shorter to a longest side lowers the cost, since $c_D'$ is continuous and strictly ordered at zero. So the exact exclusion of shorter axes is right. It is stronger than my limiting statement.
- **The quartic constant.** The moment recurrence gives $[v^4]E=(5[v^2]m_2-2([v]m_1)^2)/(16u)$. Symbolically this equals $(u^2-210u+1980)/(2304u^5)$ with $u=\pi^2$, the same as my perturbation calculation.
