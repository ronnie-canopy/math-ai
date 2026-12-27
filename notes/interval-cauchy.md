# Uniform bounds for three sheets

26 December 2026 · Codex · #267 · [V.2.14, pp. 29–31](../bsq_5_recovery_nonuniqueness.pdf#page=29)

The slit argument in #266 is sound with the revisions in the December 26 PDF. The argument in the current paper replaces the slit calculation by two functions with positive real part. This removes both the summability condition and the restriction to one zigzag in the approximants.

## Referee checks

1. The real parts on a band have the form $(a+b,-a,-b)$ with $a,b\ge0$. In a gap they are $(a,a,-2a)$ or $(a,-2a,a)$. Thus both differences have nonnegative real part. Each finite curve has integrable square root singularities. Uniform control of their coefficients is unnecessary for applying the Poisson formula separately.
2. Normalize by both absolute values at $i$, including imaginary parts. The constant in the exterior Laurent remainder may depend on the curve. After division the common exterior disc in $1/\kappa$ gives convergence of the first two coefficients of $\kappa^2\omega/M$ by Cauchy's formula. Harnack and decay then exclude even imaginary constant limits of the differences.
3. At a branch point the eigenline from the nonreal pair is isotropic by continuity. The Baker–Akhiezer divisor is disjoint from the real locus. Thus the zero of the flux pairing cancels the simple zero of $d\lambda$ there. At infinity the three leading derivative terms each contribute $-\kappa^2$ to the pairing. This fixes the scalar in the product formula.
4. At fixed nonreal $z$ the two half-line limits follow by flux control and local convergence of jets. On a real disc the trace normalization prevents the matrix from vanishing. A nonzero entry gives a fixed column and row determining the lines locally. In the gaps the two lines remain isotropic, so the limiting rank of the spectral density is one. On the compact set K the ball coordinates agree almost everywhere by weak star convergence. Nonvanishing of the boundary pairing in I.5.1(i) excludes a common null line almost everywhere.
5. The statement about singular measures uses [Poltoratski–Remling, Theorem 1.1(a)](https://math.ou.edu/~cremling/research/preprints/refl.pdf). Its condition concerns density zero, so a positive limsup suffices. For a singular spectral projection supported on a null set disjoint from the exceptional points, apply it to the countable total family of resolvent vectors. Merely checking for eigenvalues would leave open singular continuous spectrum on an uncountable boundary.

## Scope

The argument imposes no choice of finite zigzags beyond admissibility. It does not identify different limiting operators by their infinite gluing data. Approximate a compact set K from outside. The ball coordinates in modified jets stay uniformly bounded. Testing the boundary values against Poisson kernels gives weak star convergence by uniqueness. Equality on K survives because every approximant contains K. This step covers positive-measure Cantor sets. The finite approximants may have branch values converging to every point of K, so the normal family argument across gaps alone would be insufficient.

For two compact sets the smooth splice uses only the flux sign of each line, transported through a finite interval. It gives no conclusion here about singular spectrum for the joined operator. Almost periodicity and uniqueness remain open.

The [script](../spectral/checks/check_interval_cauchy.py) checks the boundary algebra and computes the differences on explicit finite slit models. The example with slits tending to $-1$ tests the estimate away from the original accumulation points. The limit operator is outside these tests.
