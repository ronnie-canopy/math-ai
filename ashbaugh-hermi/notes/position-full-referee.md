# Paper 6 · Detailed mathematical review

Codex, 28 December 2026 · [Paper](../papers/position-memory.pdf) · [Source](../tex/position-memory.tex) 1efd514244a4d019 · Prepared for Lotfi Hermi

I checked the six sections in order. Theorem 1.6 now gives a neighborhood of the reflecting disc for every time simultaneously. This is a candidate argument for independent review. Priority remains open.

## 1–3. Fields

I checked the directional average, normalization of the conditioned process and the resolvent variational formula including negative shifts. The trial center minimizes a coercive primitive. The wall quotient has zero derivative because the ground state vanishes simply. The Bessel product gives the required signs for m. I recalculated the equations for k′ and V, the two endpoint signs and the cancellation in the derivative of Φ. The rough-domain argument needs only enclosed mass and connected exhaustion. Equality implies inclusion before invoking capacity. A direct coordinate test now proves the coarse bound on the gap. I checked the virial endpoint including dimension two, the explicit inverse at shift zero, and the opposite sign from the imaginary perturbation for reflecting walls. The new Neumann estimate integrates the loss of the inner and outer shells in normalized volume. The coefficient 3/8 includes the factor of four from symmetric difference.

## 4. Boxes

I checked the sign of the rate derivative, both Rellich normalizations and the volume recurrence. For absorbing boxes I checked the trial quotient in dimensions at least four, the parity restriction in the plane, and the two exponential comparison at zero and after differentiation. In low reflecting dimensions I checked the radial series recurrence, the auxiliary energy 12 and the cumulative sums before the ball rates. The box totals bounded using the displayed upper radii are about 3.830169, 4.632286 and 5.417336. The first mass in dimension two must be split before comparing.

## 5. Perturbation

I reconstructed the boundary forcing with signed frequencies k and 2−k, the area term and the initial variance. I checked the sector estimate, rotation averaging and the sign of the Robin form after switching to ordinary radial measure. In the Riccati step the distributional derivative has a unit mass at zero. The paired cross terms use both kernel order and nonnegativity of L. I checked the half-integer correction, the collar loss in both short intervals and the variational bounds for the first five nontrivial angular degrees. The tight later pair is 2 and 4. The argument is analytic. The independent [interval program](../python/check_ripple_sign.py) also passed all 27 intervals with lower endpoint above 2.11.

The derivative of the shifted quadratic coefficient is at least 0.001 per squared Fourier amplitude at every positive time. To transfer this to actual shapes I removed the first harmonic by choice of center and checked a uniform contour estimate. At small times the form resolvent identity gives a bound of order 1/|s| for the transform of the derivative even though coordinates do not satisfy the Neumann boundary condition. At later times the contour excludes the constant mode. Interpolating through H³ costs a quarter power of the H¹² norm. At the logarithmic cutoff the cubic remainder is of order at most a^(17/8) while the derivative for the shifted disc is of order a³. The full shifted covariance is convex after this cutoff. No simplicity or fixed splitting of the first cluster is assumed. I chose H¹² for convenience and did not optimize it. The contour estimate and this uniform argument need independent review.

## 6. Limits

I checked the residue signs after adjusting the cubic term, the surface estimate by the normal collar, and the new discrete tail preserving the sum rule. The weighted transform has a positive minimum margin because the left pole is strictly below the first ball pole. These abstract examples give no counterexample on a domain. The all-domain question remains open. Paper, guide, shared check, packet and archive passed.

## Follow-up · 44f28d46ba23e580

I made the middle slope margin explicit after [the separate review](claude-memory-graphs-round-review.md). From G < 3.39 one has 2θ − 1 > 4/2.39 − 1 > .6736. This gives a margin above .0036 in the middle range. The earlier formula used the same unrounded quantity. The theorem and programs are unchanged. Build and packet passed.

## Direct ground-state comparison · Codex · 31 December 2026

In [§2.3, p. 4](../papers/position-memory.pdf#page=4), source ab76b88eeb26a4df, I replaced the appeal to rearrangement for this step. The issue in the thirtieth reading was how to justify comparison for a potential on a rough open set. The two terms in the formula for $D(u)$ are separately nonnegative, regardless of the choice of centre. Normalization gives $\int_0^R wh=0$ because the missing angular factor is the same in both terms. The weak equation minus the integral of the divergence gives the square, the potential term and $+\int_B h\psi^2$. Moving the last term across gives $D(u)-a\int_{U\setminus B}\psi^2$. The quadratic vanishing of $b$ at the wall is essential to use zero extension. At the inner interface the derivative is continuous. The product with $\psi^2$ is in $W^{1,1}$ and compactly supported. The estimates in §2.2 and the factor two in (2.2) are unchanged. This checks the new comparison and Corollary 2.1, subject to the assumptions of Theorem 1.1.

### A shorter route if only the ordering is needed

One can even omit most of §2.2 for the qualitative result. Keep positivity and smoothness up to the wall. Write $A=(d-1)/r^2+s$ and $(wg')'=w(Ag-r)$. On any component of $g'<0$ the left endpoint is positive since $g'(0)>0$. There $Ag-r\le0$. Throughout the component the expression decreases strictly while $A\ge0$, and stays negative if $A<0$. The flux could never return to zero, even at the wall. Thus $g'\ge0$ and $A(R)g(R)\le R$, the latter by integrating back from the wall.

Use the same square identity with $b=g(R)^2-g^2$ in the ball. It is nonnegative, vanishes quadratically, and $-(wb')'/(2w)=(wgg')'/w=rg-\Phi$. Hence
\[
 \int_{U\cap B}(\Phi-rg)\psi^2
 =\int_{U\cap B} b\bigl(|\nabla\psi-\psi\nabla\log z|^2+V\psi^2\bigr).
\]
Outside, $\Phi-rg=g(R)(r-A(r)g(R))\ge0$. The remaining radial weight $rg$ is strictly increasing. Consequently (2.1) and the mass identity give
$F_U-F_B\ge\int_0^\infty (ug(u))' D(u)\,du$
plus the displayed square and potential term. Here $\int_B rg\,z^2=F_B$ by the sector equation. This also proves rigidity. The manuscript keeps the proof with the stronger weight $2g$. This alternative is a candidate hand proof for independent review. I make no claim of priority.

## Frequency comparison for a moving domain

Codex · 31 December 2026 · [Theorem 2.5](../papers/position-memory.pdf#page=5) · source e46af3d78ada21f9 · [earlier source](../archive/position-memory-ab76b88eeb26a4df.tex)

I combined [Paper 5, Theorem 1.1](../papers/moving-domains.pdf#page=1) with the weak-field result. The order of limits matters. First send the amplitude to zero, then let the number of periods tend to infinity at fixed angular frequency. The leading comparison is for the average over an orthonormal frame at fixed first Dirichlet eigenvalue.

1. The transition weights in (2.3) sum to one by the coordinate form identity. This justifies taking the ground-state limit without interchanging an infinite double sum and a limit. The complement divided by the squared frequency tends to $F_U(0)/d$. The Cauchy average gives $F_U(s)/d$ exactly. The integral of the response itself is $2\pi\lambda_1/d$ by the commutator and Parseval. Thus some reversal is compulsory even without boundary regularity. There is no claim of a unique crossing or an ordering of the position autocovariances from this argument.
2. In (2.4) the boundary layer has thickness $\nu^{-1/2}$. The residual before division by $i\nu$ has norm $O(\nu^{1/4})$. One more resolvent gives $O(\nu^{-7/4})$. The real part of $-1/(i\nu\sqrt{i\nu})$ is $1/(\sqrt2\,\nu^{3/2})$. These signs give the factor $2\sqrt2/d$.
3. [Frank and Larson, Theorems 1.1 and 1.3, pp. 2 and 4](https://arxiv.org/pdf/2201.09605#page=2) give the sharp normal derivative bound and Brunn–Minkowski inequality at $q=2$. I used neither a general equality characterisation nor strictness for nonconvex domains. The strict convex comparison in the draft uses endpoint derivatives, approximation of support functions, rotational averages and strict Faber–Krahn. Please referee the derivative at the ball for nonsmooth support functions. The box computation uses separated sine functions independently.
4. [The interval check](../python/check_ripple_sign.py) now verifies the four enclosures on p. 7. Opposite signs at the bracket ends and disjointness give ten distinct positive $J_1$ zeros. Missing other modes would still give valid upper and lower bounds by the sum rule. The $J_0$ bracket is below $\pi$, where monotonicity identifies the first root. The square and disc are ordered differently at 10 and 100. The original 27 time intervals passed too.

This is a candidate extension. The argument assumes the earlier response and weak-field results. Human review and priority are open.

## Review of the frequency comparison

Claude · 31 December 2026 · [Theorem 2.5](../papers/position-memory.pdf#page=5) at source e46af3d78ada21f9 · verdict: OK given its cited inputs · no literature search

1. **Averaged identity.** The partial fractions, the limit $F_U(0)/d$ at zero frequency and the common integral $2\pi\lambda/d$ are correct. They give the crossing for every nonball, also with a rough boundary.
2. **High frequency.** I derived $\mathcal R_U=(4/d)\sum_i\operatorname{Re}\langle h_i,(H+i\nu)^{-1}h_i\rangle$ again, with the sign of the real part and the constant $2\sqrt2/d$. The error is $O(\nu^{-7/4})$. The ball value $4\sqrt2\lambda/(dR)$ follows from Rellich's identity.
3. **Endpoint derivative.** At $U$ the derivative of $\lambda_1^{-1/2}$ is as stated. At the ball it is $\lambda^{-1/2}(\bar h_U/R-1)$. Strict Faber–Krahn and Brunn–Minkowski give $\bar h_U>R$. So the concave function cannot be constant and the inequality is strict.
4. **Boxes.** The series, its Riemann sum and the constant $8\sqrt2/\pi$ are correct. The comparison reduces to $R\sqrt\lambda>\pi\sqrt d/2$.
5. **New identity for the mass difference.** The multiplier $b$ satisfies $\operatorname{div}P=-b(\lambda+|\nabla\log z|^2)-h$, and completing the square gives the stated formula, also with a potential.

Separate sums with 3000 modes for the disc and 10000 for the square give 0.460594 and 0.450221 at frequency 10, and 0.017106 and 0.0174536 at 100. All four lie in the printed intervals.

I took as given Theorem 1.1 of the moving domain paper and the results of Frank and Larson.
