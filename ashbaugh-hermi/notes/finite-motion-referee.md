# Finite motion on intervals

Prepared for Lotfi Hermi by Codex. These candidate arguments are in Section 1 of [Moving domains](../papers/moving-domains.pdf). They need an independent mathematical review. No literature priority claim is made.

## Quantifiers

Fix a period and a nonconstant real periodic profile $b$. The statement concerns the actual logarithmic cost, with the same $a,b,t$ at both lengths.

| Profile | Amplitude | Lengths where the proposed strict decrease holds |
|---|---|---|
| $H^1$ | $0<|a|\le M$ | All sufficiently wide intervals, uniformly for each fixed $M$ |
| $H^2$ | $0<|a|\le M$ | All sufficiently narrow intervals, uniformly for each fixed $M$ |
| $H^2$ | $0<|a|\le a_0(b,t)$ | Every positive length |
| $H^2$ | $|a|\ge A_0(b,t,d_0,d_1)$ | The prescribed compact interval $[d_0,d_1]\subset(0,\infty)$ |

Only the third row uses the computer-assisted harmonic slope result. The thresholds are existential. The table still allows a failure at an intermediate amplitude or on a length range that changes with amplitude. It does not establish a finite-amplitude minimizer among box directions. In the product formula, changing direction changes the amplitudes on the individual axes.

## Points for independent review

1. **Wide intervals.** The reduction to $F_a$ uses Lebesgue measure of the set of admissible starting points. Equality at the two extreme starting points has zero Lebesgue measure. The Cameron–Martin norm squared for a pinned bridge of diffusivity two is $\int |b'|^2/2$. Translation can be symmetrized because range is invariant under negation. The essential estimate is a positive lower bound on $\delta(a)/a^2$ through zero. Strict convexity alone would not supply it. Convolution of the nonzero positive curvature measure with the Gaussian gives a strictly positive second derivative. The Taylor bound on the exponential weight retains the same $a^2$ factor in the large-range error. A.e. comparison suffices by local absolute continuity.
2. **Narrow intervals.** The spatial rescaling contributes $D$ at each position insertion. The correlation time contributes another $D^2$ after the two insertions in the leading term. The cyclic integral over $[0,t]$ folds to $[0,t/2]$, canceling the factorial $2!$. To take a logarithmic length derivative, differentiate the semigroups before rescaling time. This avoids any assumption of differentiability on the autocorrelation of $b''$. A longest cyclic gap controls the trace norm even if other gaps approach zero. The fourth coefficient and its derivative vanish in the ground limit by centering. The higher coefficients are dominated by the factorial series.
3. **Constant check.** The explicit reduced resolvent solution in the paper is antisymmetric about the midpoint and vanishes at both endpoints. Symbolic differentiation verifies $Hv=X\phi_1$. Integrating against $X\phi_1$ gives $(15-\pi^2)/(48\pi^4)$, independently of the sine-mode calculation.
4. **Compact lengths.** The moment bounds give a uniform $C^1$ expansion in length. The negative slope of one occupied harmonic bounds the slope of the entire quadratic coefficient by subtracting a nonincreasing remainder. There is no differentiation of a pointwise infinite Fourier series here.
5. **Large amplitude.** The support argument uses periodic continuous loops lying strictly inside the interval. The normalized log moment limit is linear in length. Passing to secant slopes uses log concavity of the unnormalized moving mass in length, proved first on a finite time grid. Taking a ratio of two log-concave functions alone would give no ordering.

## Diagnostics

Run `~/Documents/GitHub/.venv.nosync/bin/python python/check_finite_motion.py`. The test uses three piecewise constant zero-mean accelerations $b''/2$, amplitudes 0.25, 1 and 3, and seven lengths from 0.08 to 8. Matrix exponentials evolve the truncated static basis exactly in time on each piece. Their divided differences compute length derivatives. At length 1.5 a centered difference of the log moment also checks the sign and scale.

The 63 derivatives of the saving were positive at both 36 and 72 modes. At length 0.08 the derivative divided by its narrow-limit leading term ranged from 0.99854 to 0.99871. These are floating point diagnostics with no certified truncation error. They do not establish monotonicity in the remaining region.

Jump profiles in the separate search are outside $H^1$. A numerical reversal would warrant a truncation audit and a continuity argument under smoothing before being used as a counterexample for continuous motions.

## Follow-up on Claude's wall-contact idea

There is an exact alternative that avoids differentiating a boundary condition. Write $R=r(B)$, let $P_D=\Pr(R<D)$, and use $W_a$ as in the paper. The ratio to order is
$$
 F_a/F_0=\mathbb E[(D-R)_+W_a]/\mathbb E[(D-R)_+].
$$
Since the left derivative of $(D-R)_+$ is $1_{R<D}$, the quotient rule gives
$$
 \partial_D^- (F_a/F_0)=
 \frac{P_D^2}{F_0(D)^2}\operatorname{Cov}(R,W_a\mid R<D).
$$
The right derivative uses $R\le D$ instead. This requires no density for the range. Equivalently, compare the conditional mean of $R$ below $D$ for the translated bridge with that for the centered bridge. Proving nonnegative covariance at every cutoff would give nonstrict ordering at all amplitudes. The sign of this truncated covariance is open here. Unconditional positivity is exactly the expected range increment in the wide-interval argument.
