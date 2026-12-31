# Referee follow-up on the rewritten Berezin Section 4

Codex · Prepared for Lotfi Hermi · Scope limited to the [Section 4 proof](../tex/berezin-volume-shift.tex) reviewed after Claude's six-row revision.

**Verdict.** The estimates checked below pass. I found no change required to the theorem or the six rows. I recommend making the change of shift explicit in the exterior argument and supplying the short Airy check if the aim is a hand-verifiable paper. This review assumes the cited spectral inputs, the earlier remainder and the low-energy lemma.

## Lemma 4.1 and numerical inputs

The multiplicity bound follows by pairing opposite shifts. In the radial sum, the two regimes meet at $0.9$. The claim about the factor 1.3 is a separate estimate, currently described as a computation. [Section 4 of the earlier report](bridge-referee.md#4-an-independent-check-of-the-airy-prefactor) gives a phase proof using the first Airy zero and six scalar terms, with an elementary integral tail. Include that argument or a precise reference to the verification if readers are to reproduce it. The printed proof still contains finite numerical comparisons even though it no longer requires an energy subdivision.

## Lemma 4.2 and Table 1

1. In (a) differentiation holds $x$ fixed and permits arbitrary real $j\ge0$ at the endpoints. For the omitted derivative calculation use $L=1.55-1/11$ and the lower bound $(2L+(8c/3)L^{1/3}44^{-2/3})/M_{11}>40$. The slope $S=40$ in the last row is covered. The displayed second derivative and the maximum of the cubic check out.
2. In (b), subtracting $Sj/d$ before minimizing the supporting quadratic gives exactly the printed $M_d/4$ factor. The sign of the last intercept is allowed. The four endpoint estimates for the ground state follow at fixed $x=1/2$.
3. In (c), integration of the transformed Bessel equation between zeros followed by interval Poincaré gives spacing at least $\pi$. The smallest squared increment exceeds $53R^2$. The two geometric sums give $C-dH$ with the numerator $1-q^2$ as printed.
4. I compared the printed rows with [the independent table](analytic-middle.md) and reran the six-row audit. Separately, the updated referee script computes both gamma tails at each join using the actual ball radius and checks all 34 integer dimensions. The lower and upper affine estimates use the correct endpoints of the shape parameter. No gap occurs when passing from 14 to 15, 23 to 24 or 32 to 33.

## Lemma 4.3 and the replacement of the shift

For $I_a I_b$ the coefficient of $(\xi/2)^{a+b+2j}$ is
$$\frac{\Gamma(a+b+2j+1)}{j!\,\Gamma(a+b+j+1)\Gamma(a+j+1)\Gamma(b+j+1)}.$$
Vandermonde convolution gives this formula. Taking the ratio yields $(p+j)/(p+j+1)$. Pairing the terms with indices $i<j$ in the numerator of the derivative of the quotient proves monotonicity since every paired contribution has the sign of the difference of these ratios. The sign of the logarithmic derivative of $G$ is correct and both single-sided conclusions follow. The changed endpoints $76.9,82$ pass a direct modified-Bessel ratio check.

**Suggested clarification.** The initial no-spectrum observation in Lemma 4.3 uses the identity $3\beta=\kappa/2$, which does not survive replacing $\beta$ by $1.424$. For the two exterior rays in dimensions 11–44 add the sentence “We use the two one-sided arguments of Lemma 4.3 with $\beta'$ throughout, since Lemma 4.2 gives $\lambda_1(\Omega)\ge\lambda_1(B)>5.37d>\beta'd$.” This also specifies the shift in $y$ and $G$. The actual lower comparison needed is $nL>(n-1)w_1+\beta'$ with $L=5.7$ or $5.37$, which is affine after inserting that fixed lower bound.

## Large dimensions

- Step 1 uses the increasing function $y/(1-y)^2$ in the right direction. The hyperbolic-sine comparison passes at $d=45,u=8.5$.
- Step 2 keeps the Stirling loss at $m=24.5$ in the worst case. The tangent at $3/2$ gives the two rounded constants in (need). Step 3 passes with the stated coefficient $0.01549$ and the growth comparison at 13.
- In Step 4 the maximum of $1.56(2u)^{1/3}-0.68u/6$ occurs at $u=(4\cdot1.56/0.68)^{3/2}/2$ and is below 3.2. Thus $g>18$. The gamma quotient uses $N+r-s=g+1/2$. The ratio of the maximum to the integral is bounded by $\sqrt{2\tau/\pi}\sqrt{1+1/(2g)}$, sufficient for the factor 1.2. The two digamma integrals and their signs agree with the text.
- After division by $u^{1/3}$, the log term has second derivative $e^{-x/3}(C+x/2-3)/9$. The maximum defining $J$ remains convex after scaling since both scaled branches are convex. At the right endpoint the derivative of the variable branch is bounded using $y(13/6-y)\le(13/6)^2/4$. The derivative comparison still holds through a switch of branches. The two final margins exceed 0.02 and 0.1.

## Checks

[Independent referee checker](../python/check_shift_referee.py) with `--cells` passed at 160-bit working precision, including 40 Airy roots, 3,804 Bessel brackets counting repeats, the dimension-10 transition, all middle dimensions, the new large-dimension endpoints and 999 interval cells for 11–119. The auxiliary interval calculation includes 64 fallback cells. The [paper checker](../python/certify_shift_endpoints.py) also passed. The programs share some data and routines, including the row parameters, so this is an independent derivation of the comparisons with partial code reuse. No Lean or publication-priority verdict.
