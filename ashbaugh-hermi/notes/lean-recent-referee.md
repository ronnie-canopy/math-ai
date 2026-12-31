# Do the Lean hypotheses match the papers?

Codex · 28 December 2026 · Prepared for Lotfi Hermi · [Initial scope](lean-recent.md)

**Verdict.** I found no mismatch in the requested hypotheses of [Shift.lean](../lean/Shift.lean) and [Cube.lean](../lean/Cube.lean). They give conditional scalar deductions. [Bridges.lean](../lean/Bridges.lean) now checks two steps connecting them to the papers. [Multiplier.lean](../lean/Multiplier.lean) proves the comparison in [Riesz §10(b), p. 14](../papers/berezin-volume-shift.pdf#page=14) by a maximum principle. The corresponding hand proof has been added beside the integrating-factor proof.

## 1. The quantifiers in Shift.berezin

Here `berezin` is the name of an argument of `Shift.sharp_shift`, not a separate theorem. In the [sharp-shifts paper, §1](../papers/eigenvalue-mean-shifts.pdf#page=2), take $V=\omega_d$, $p=d/2$ and $P_1=4\pi^2\omega_d^{-2/p}$. The conversion of the Berezin coefficient is

$$
V L_{1,d}=\frac{\omega_d}{(4\pi)^p\Gamma(p+2)}
=\frac{1}{(p+1)P_1^p}.
$$

The comparison ball has radius one. Hence the relative deficit is exactly $2d/(d+\sqrt{d^2+48z/(d+2)})$. A second volume factor would be incorrect. The input is the full order-one estimate at every positive $z$.

Lean quantifies over every finite set of **indices**. Each term is nonnegative, so no subset costs more than the full trace. For an enumeration by natural numbers use $\mathrm{eig}(i)=\lambda_{i+1}$ with repetitions and take the first $k$ indices. Two equal eigenvalues still have distinct indices. Taking a set of distinct spectral values would lose multiplicity. The proof needs no order assumption on the abstract family because it proves the lower bound for every finite selection.

The new theorem `Bridges.berezin` assumes eigenvalues tend to infinity and the full trace estimate. It proves finite support of the positive parts at each fixed energy before comparing any finite sum with the infinite sum. This explicitly handles Lean's convention for a nonsummable series. Its conclusion matches the hypothesis after unfolding the definition of $D$. The separate files check these statements independently.

The positivity hypothesis on $A$ holds even from the order-one input alone. Take $z=P_1$ and the ball's first eigenvalue. Then $P_1-\lambda_B\le P_1(1-D(P_1))/(p+1)<P_1/(p+1)$. Also the unit ball volume is positive and $z_0>A$ is required by the proposition. Thus the hypotheses have the intended application.

## 2. Dimension-specific statements

- **Three.** $\omega_3=4\pi/3$ gives $P_1^3=81\pi^2/4$ and $\lambda_B=\pi^2$. The formal theorem proves the hand range $k\ge49$. The separate [Arb test](../python/check_dirichlet_shift.py) starts at 48. The two statements are compatible.
- **Five, index 4.** $\omega_5=8\pi^2/15$ gives $P_1^5=4^5(15/8)^4\pi^2$. The coefficient $5/7$ is $p/(p+1)$. The heat assumption is an implication under the trial upper bound for the mean. Together with $\lambda_2\le\lambda_3\le\lambda_4$ and Hong–Krahn–Szegő it yields the stated strict contradiction.
- **Five, index 5.** The heat test gives $\lambda_1>0.9M$ under the same trial assumption, and the Rayleigh quotient gives $R\ge\lambda_1$. The cone input uses the **linear** cutoff of the [alternate rational proof](low-shift-audit.md), with $L=181/46$ and $a+c/5=1/4$. It does not use the quadratic cutoff in the main table. The comparison $R+L(M-R)\ge4^{2/5}\lambda_B$ has the correct direction. The theorem checks the last step given these inputs.

## 3. The Stirling inputs and the cube

In [Boxes §6](../papers/polya-boxes.pdf#page=6), normalize the cube to side $\pi$. Define $B=4\Gamma(1+d/2)^{2/d}/(\pi d)$ and $b=b_{d,d+1}$. Write

$$
\Gamma(1+x)=\sqrt{2\pi x}(x/e)^x e^{r(x)},\qquad 0<r(x)<1/(12x).
$$

Putting $x=d/2$ gives $\log(B/B_0)=2r(d/2)/d$ with $B_0=2(\pi d)^{1/d}/(\pi e)$. Thus the strict bounds in the paper give precisely the weak assumptions `hB0` and `hB1`, with upper multiplier $\exp(1/(3d^2))$. The 3 in the denominator comes from both the half-dimension and the outer exponent.

The assumption `hb` is equation (1) of the box paper evaluated at $k=d+1$. Its left side is strictly increasing in $b$ on $(0,1)$ from zero to one. The Stirling bound gives $0<B<1$ for $d\ge213$, so the required positive root exists and is unique. The Lean theorem takes its positivity separately and needs no assumption $b<1$.

The first cube eigenvalue is $d$. Exciting any one coordinate from 1 to 2 adds 3, so $\lambda_{d+1}=d+3$. The Weyl term is $dB(d+1)^{2/d}$. The new theorem `Bridges.cube_failure` proves that the powered inequality established by `Cube.cube` is equivalent to

$$
d+3<dB(d+1)^{2/d}+(1-b)d.
$$

This is exactly strict failure of the proposed box shift. The Lean parameter $d$ is real. The spectral interpretation uses integer dimensions.

## 4. A shorter proof of the multiplier comparison

[Multiplier.comparison](../lean/Multiplier.lean) assumes continuity on the nonnegative half-line, $g(0)=1$, decay to zero at infinity, and the differential equation at every positive argument. The last assumption includes $y=1$. In the manuscript the even weight $(1-x^2)_+^{(d+3)/2}$ has Lipschitz derivative for every integer $d\ge1$. The difference representation therefore permits differentiation across 1. At infinity the compactly supported weight gives $H(y)=O(1/y)$, so $g(y)\to0$.

A positive maximum of $g-h$ is attained in the interior since the difference vanishes at both ends. Its derivative is zero there. Subtracting the supersolution inequality from the equation contradicts positivity, including when the derivative coefficient vanishes. The formal proof recomputes the supersolution remainder and uses no division by $1-y^2$.

## Checked scope

The research-kit checker passed Bridges, Cube, Heat, Moment, Multiplier, Shift and Transfer in the reviewed snapshot. It checked 31 printed declarations using only the standard axioms. I reran the independent rational cap check and the high-index interval check. The Riesz PDF rebuilt without reported warnings and the shared heat check passed.

The analytic Fourier reduction, identification of the spectral objects, Stirling remainder and heat tests are still external to these scalar Lean proofs. I did not audit additional formalizations being developed concurrently or investigate publication priority.
