# Numerical and practical traps met in this project

Collected on 2026-12-16 from the session notes (`notes/history.md`), where each was first recorded. Read this before writing
a new check script. Add a trap here when a check fails for a reason that is not the mathematics.

## Branches and roots

- `zeta_+` is the cube root of `-i lambda` with `|arg| <= pi/6` (`lax3.zeta_plus`). On the real axis `K = -i zeta_+` is
  `|lambda|^(1/3) e^(-2 pi i/3)` for `lambda > 0` and `|lambda|^(1/3) e^(-i pi/3)` for `lambda < 0`.
- Principal logarithms of a closed-form `D(lambda)` jump where the argument crosses the negative axis, which need not be at
  an eigenvalue (the soliton: at `+-lambda_b`). Fix the branch by continuity from infinity, and test that `xi_K` jumps only
  where it should.
- Pick the growing Floquet solution by `argmax(abs(multiplier))`, never by `abs(multiplier) > 1`: near the real axis one
  multiplier is within rounding error of the unit circle.

## Precision near real zeros and in cancellations

- A zero that is real in exact arithmetic (the soliton's `k_1^3`) is off the axis by about 1e-20 at 20 digits, so
  `Im D'/D` carries a spurious Lorentzian of mass `pi` there. Integrate with a small gap around the point when the integrand
  is bounded there; do not subtract `1/(t - lambda_b)` (cancellation at nodes 1e-20 from it).
- `R^j xi_K(R)` and similar counterterms cancel to many digits: at 20 digits `R = 1e5` already loses the answer for `j >= 3`.
- Asking for 1e-25 at `mp.dps = 20` fails: tolerances must sit below the working precision.
- Subtracting more terms of an asymptotic expansion is not always better: in `check_trace_odd.py`, part C, subtracting to
  `m = 14` was 1000 times worse than to `m = 5`.
- Compare an orbit average and a circle for the same frequency (577/408, not sqrt 2: they differ by 1e-5).

## Ill-posed numerical problems

- Solving `D = 0` over two real parameters by least squares on `(Re D, Im D)` is degenerate, because
  `Re(zeta^2 conj(beta) D) >= 0` near a zero. Solve the two real conditions of Proposition IV.2.2 instead.
- When removing an unwanted eigenvalue, prescribe the coordinate `gamma`, not the value of `D`, which is badly scaled.
- Two solutions in `N_+(lambda_0)` with very different decay rates become dependent when integrated over a long interval:
  choose `lambda_0` with similar rates, a shorter interval, or integrate in segments.
- Find decaying solutions over a long interval in segments, not from one transfer matrix.
- An eigenvalue of a long chain of copies (`check_eigen_gluing.py`): compare the line decaying at the left with the one
  decaying at the right, at one copy (each is the dominant direction of its own integration), not `D` of the whole chain.
- `green_dominant` (two dominant solutions) needs well-separated exponents: at `lambda = -1 + 0.5i` it was wrong by 1.5e-5.
  Use `green_monodromy` for periodic coefficients at small `|lambda|`.

## Moving divisors and building potentials

- Two points of a divisor that collide on the real axis stop a real integration (step-size error). Go around in the complex
  `x`-plane (half circle of radius 0.005 where two points are closer than 0.05): the coefficients are meromorphic in `x`, and
  a collision is a branch point for the points only.
- Build a quasi-periodic or finite-gap potential from a table over one period (Chebyshev), not from theta functions at every
  step of the integration.
- The background of the reflected pair is not the reflection of the background: they differ by the phase shift.

## Wave packets and circles

- Packets on a circle must start far from the support and must not wrap around (`check_wave_operators.py` failed for both
  reasons before it passed).

## Certified (ball) arithmetic

- Keep Taylor step lengths dyadic, so that the last step ends exactly at the endpoint.

## Symbolic

- sympy does not evaluate `int sech^2` over R: substitute `t = tanh`.
- sympy keeps `conjugate(Derivative(q1(x), x))` even for a real function `q1`: use real symbols for the values of
  `q_1`, `q_1,x`, `p` at a point when checking a matrix identity.

## Tools

- Run `ruff check --fix` from the repository root: run inside `python` it sorts the imports differently.
- `ruff --fix` deletes imports that a file does not use itself, including names that other scripts import from it. List such
  names in `__all__` (as in `check_boundary_xi.py`); the project's ruff settings reject `import x as x`.
- `parallel.pmap` uses every core. `tools/run_checks.py --jobs 4` with several pmap scripts oversubscribes the machine: the
  times in its table are then not comparable. Run the slow parallel scripts alone, or on the Mac mini.
- A script that rewrites a `.tex` file with `Path.write_text(..., newline="\n")` turns CRLF into LF on Windows.
- PDFs from Project Euclid cannot be fetched by `curl` or WebFetch (bot protection); Simon's papers are at
  `https://math.caltech.edu/SimonPapers/<number>.pdf` (numbers from `https://math.caltech.edu/simon/biblio.html`), arXiv PDFs at
  `https://arxiv.org/pdf/<id>`. Scanned PDFs: `gs -sDEVICE=pnggray -r300`, then `tesseract` page by page.

## Derivatives in the spectral parameter

- A difference quotient for `D'(lambda)` loses relative accuracy at large `|lambda|` (1e-8 at 5e4, from the ODE tolerance
  divided by the step). Integrate the `lambda`-derivative of the solution together with it (`check_sum_rules.d_and_derivative`):
  `L_3 psi_lambda = z psi_lambda - i psi`, with initial jets `(0, zeta', 2 zeta zeta')`, `zeta' = -i / (3 zeta^2)`.

## Searches with many workers (2026-12-16)

- numpy's BLAS starts its own threads in every `multiprocessing` worker: 10 workers on the 10-core Mac mini gave a load of 18.
  Set `OMP_NUM_THREADS=1` when running a pool.
- Least squares for curves with prescribed double points: if the positions of the points are free unknowns, the optimizer
  makes points merge (a double point counted twice satisfies the equations cheaply). Keep the points apart by constraints,
  or fix them and solve for the rest (`python/search_s_star_zero.py`).
- Rounding the coefficients of a nodal curve destroys most of its double points; only those whose equations are satisfied
  by the rounded coefficients survive (for example a point with z = 0). Certify the rounded curve, not the nodal one.
- A watcher that waits for `/usr/bin/time`'s "real" in a log fires at once if the script itself prints the word ("real
  negative roots" in `check_m_curves.py`). Wait for the script's own last line ("All curves certified") or for "Traceback".

## Exponentially small differences (2026-12-17)

- Differences of Weyl functions of size e^{-r a}: integrate psi ^ psi~ by its own equation (for 3 x 3 trace-free A,
  c = u x v satisfies c' = -A^T c), never subtract two m-functions. A very smooth perturbation (C^3 bump) makes the true
  difference at the edge of agreement of size r^{-5}, which at |zeta| = 70 is the noise level of the ODE solver: use a C^1
  bump. On iR_+ two exponents tie and each Delta m_j oscillates in |zeta|: fit many points (`check_local_bm.py`).
- The Mac mini's shell is zsh: `set -- $a` does not split `$a` into words, so a loop over "N d" pairs started nothing
  useful (2026-12-17). Write the commands out, or use `${=a}`.
- sympy with Q(sqrt(-3)) (2026-12-17, `python/check_singular.py`): `resultant` is not monic in y (build F as a product
  over the sheets); rational-function fields (`sp.field`) blow up with four exponentials and their `==` is unreliable
  (compare `.numer.is_zero`); `simplify` at algebraic points is very slow (use the irreducible factors over the field).
  Exact Taylor series at a generic point (exponentials replaced by independent rationals) took 7 s for everything.
- Conservation tests along solutions (2026-12-17, `python/check_ergodic_odd.py`): a conserved form like B(f, g)
  inherits the error of the integrator, which grows with the coefficients and their derivatives; with rtol 1e-10 it was
  1.5e-7 at x = 2.5 for the strong quasi-periodic coefficients. Before suspecting the formula, check that the error falls
  with the tolerance (here 1e-5, 1e-7, 3e-9, 2e-10 for rtol 1e-8, 1e-10, 1e-12, 1e-13).
- Weyl spaces as dominant subspaces (2026-12-17, `check_ergodic_odd.py`, `check_kotani_odd.py`): where Lyapunov exponents
  vanish at a real lam, the exponents at lam + i eps split only by O(eps) (gamma_3 - gamma_4 was about eps / 4 for n = 5), so
  subspace iteration from -L converges like exp(-eps L / 4). Orbits of length 400 at eps = 0.04 left an error of 1e-2 and
  1200 at eps = 0.01 gave an indefinite Gram matrix. Use L of order 100/eps and compare with a second start.

- Monodromy at large |lambda| (2026-12-17, check_dirichlet_trace.py): anything that cancels the dominant multiplier e^{|zeta|}
  loses digits. Compute tr M^-1 and (M^-1)_13 by integrating backward over one period, not from M. The three-point
  determinant D = m_12 (M^2)_13 - m_13 (M^2)_12 has the same problem: |N - D conj D(conj lam)| / |N| grows from 4e-10 at
  |lam| = 2047 to 7e-5 at 13110. Check such identities pointwise on the circle before trusting a moment.

- Three-point eigenvalues at large |lambda| (2026-12-17, check_threepoint_asym.py): do not take zeros of D from M^2.
  Carry the plane {u(x) = 0} forward to x+1 and the plane {u(x+2) = 0} backward to x+1, with Gram-Schmidt every 1/10;
  their intersection line (cross product of the two normals, each a bilinear cross product of the spanning jets) has
  first entry zero exactly at an eigenvalue. This works to 1e-14 relative at |lam| = 1.5e5. mpmath.findroot on D
  itself overflows; for constant coefficients solve k_a - k_b = 2 pi i n for two roots instead.

- Zeros of E_M near mu_n (2026-12-17, check_threepoint_asym.py part E): they form a near-double pair, so Newton on E_M or
  numpy eigenvalues near the coincidence give only half the digits. Use h = (r_2 - r_3)^2/(r_2 r_3) built from traces
  (pair sum tr A - 1/tau, pair product tau) and contour moments of h; symmetric functions of the pair stay accurate.
  Keep the circle well inside the region where the separated multiplier is separated (at n = +-1 it is not).
- sympy does not reliably simplify sums of exp(2 pi i k/p) to zero (check_intuition.py): replace the root of unity by a
  symbol w and reduce modulo the cyclotomic polynomial. mpmath's cbrt of a negative number is the principal complex root,
  not the real one: use sign(x) * cbrt(|x|) (check_free_xi.py, 2026-12-17).
- parallel.pmap returns np.array(list(results)): jobs that return tuples of arrays of different shapes fail with
  "inhomogeneous shape". Return one flat array and unpack it (check_weyl_split.py, 2026-12-17).
- On RD's Mac (numpy 2.5.5) np.linalg.det prints "RuntimeWarning: divide by zero / overflow / invalid value encountered
  in det" even for a random well-conditioned 200 x 200 matrix: a spurious floating-point flag from the BLAS, not a
  failure. Check the value (finite, and against a second method) rather than the warning (2026-12-17).

## Time evolution in the cubic packet check

- With box radius 12W the smallest packet in `check_velocity_audit.py` had about 9.8e-7 of its mass in the outer tenth of the box. Halving the time step can also change how far fast components reach. Use radius 32W and compare with 40W at width 64, checking time and space refinements separately. Conservation of the discrete norm alone cannot detect reflection at the box boundary.

## Continuum split-step evolution (check_continuum_velocity.py, 2026-12-18)

- A periodic potential with Fourier modes at 2 pi and 4 pi gives a slow Gaussian spectral weight of about 1e-4 near
  E = 50 and 1e-6 near E = 180, moving at speeds 15 and 27. The box must hold these speeds (here 34), or the wrapped mass
  spoils <x^2>/t^2 at the 1e-3 level; the prediction integrals must go to E = 400 for the same reason.
- A Gaussian of width 1 has almost no momentum one reciprocal vector (2 pi) away, so translating a periodic potential
  changes the asymptotic velocity by 1e-9: such a test is not pathwise. Width 0.35 makes the phases differ by 9%.
- Strang splitting is not accurate enough for <x^2> at t = 40 with kinetic energies of several hundred; the fourth-order
  Forest-Ruth composition of three Strang steps (weights w1, 1 - 2 w1, w1, w1 = 1/(2 - 2^(1/3))) is.
- The Weyl solution at E + i eps by backward propagation needs a tail of several v/eps (v up to 2 sqrt(E + 1)); multiply
  the cell matrices by pairwise reduction in chunks of 2e5 (memory), and use Richardson in eps for the window mean.
- Before asking RD to download a paper, look in references/web/: Simon, CMP 89 (1983) was already there as
  simon168/S168.pdf (fetched on 2026-12-17 from Simon's page) when RD downloaded it again on 2026-12-18.


## Velocity and the choice of transfer coordinates

For a one-period transfer matrix acting on (phi_0, phi_{−1}) with eigenvalue lambda, the ratio phi_{−1}/phi_0 is (lambda − M11)/M12. The expression (lambda − M22)/M21 gives its reciprocal. The sign of the current can be reversed by conjugating, but using the reciprocal for the same site changes the local weight. In check_speed_envelope.py this failed the independent check that Bloch speed times mean weight is one.

## Sublevel exponents on the boundary of the complex ball (2026-12-18)

The volume of {|1 - u^* zeta| <= t} on the unit sphere of C^2 is linear in t in one tangent direction and quadratic in the
other two (Koranyi geometry), so P(|1 - u^* zeta| <= t) ~ t^2 only once sqrt(t) is below the spread of zeta; above that the
log-log slope is near 1. Fixed t = 0.2 .. 0.025 gave slopes near 1, t/median = 0.08 .. 0.01 gave 1.6 to 2.2; at E = 0.18 the
slope reaches 2 only between t/median = 0.01 and 0.001 (4e6 samples). Where the product of cells contracts projectively
(E = 1, 2.5 in check_cell_stress.py) the spread is about 1e-3 and the regime starts near 1e-6, out of Monte Carlo reach.
For the realified 18 by 12 matrix of transfer derivatives the range lies in an eight-dimensional Lie algebra. Use the eighth singular value to check full rank.


## Free transfer powers and the right Weyl line

In check_cell_stress.py at $E=0.18$ the condition number of $T^{39}$ exceeds $10^{16}$. With 40 conjugates the apparent ranks were four and two. The first eight give rank seven in both examples, with seventh singular values above $0.002$ and eighth below $10^{-12}$. The six distinct off-diagonal eigenvalues and one common diagonal eigenvalue of conjugation give the algebraic ceiling. At nonreal energy use $F(\bar z)^{-1}=B_0F(z)^*B_0$ on the right. Direct backward solves at $\bar z$ check this identity independently. A convergence check as the height tends to zero can miss an error of conjugation.


## Conditional averaging near a matching amplitude

In III.2.9 the dominant amplitude window has width of order $\sqrt h$. A fixed grid can miss it entirely. The check in check_zero_average.py uses $a=a_j+\sqrt{hN(a_j)/2}\tan\theta/|\Delta'(a_j)|$ and doubles the quadrature order. The signed mean of the Green approximation error can conceal cancellation. For the integrated estimate use the mean of its absolute value, scaled by $\sqrt h$.


## Chain length at weak localization, and heavy tails of N (III.2.9, 2026-12-18)

The cubic Weyl lines in check_cell_stress.weyl_lines are pullbacks with error about $e^{-2\gamma(0)L}$. For
amplitudes uniform on $[-0.5,1.5]$ the second-order exponent is $\gamma(0)=0.010$. With $L=300$ cells per side
($2\gamma L=6$) the cubic Green function fell below $1/(2\Delta^2+hN)$ by 0.03 to 0.06 at $h=10^{-8}$, which looked
like a failure of Theorem III.2.9. With $L=1200$ the mean difference was $10^{-5}\pm2\cdot10^{-4}$. Compute
$\gamma(0)$ first and take $2\gamma L\ge20$. Separately, $N$ has heavy tails at the matches (99% quantile near
$5\cdot10^4$ for $[-3,3]$). On $4\cdot10^4$ samples a direct mean at $h=10^{-6}$ came out 3 standard errors above the
limit, but on $4\cdot10^5$ samples it agreed. At small heights use many samples, or compare sample by sample.

## Random draws in set order, and roots of a polynomial with a repeated factor (2026-12-18)

- `random.seed(...)` does not make a script reproducible if the random values are handed out while iterating over a
  `set` of sympy symbols. Set order follows string hashes, which change with every process (PYTHONHASHSEED).
  `python/check_nonspecial.py` drew different jets on every run for this reason. It passed for weeks and then failed in
  the baseline run of 2026-12-18. Sort the symbols by name before assigning values.
- `mp.polyroots` on a polynomial with a double root returns that root with only about half the working digits (≈1e-20
  at 40 digits). A threshold of 1e-25 then fails. Factor square-free over Q first (`Poly.sqf_list()`) and find the
  roots of each factor separately.
- The failing draw was not an error of the lemma. A double zero of the Krylov determinant Δ carried two distinct points
  of D(x) on different sheets over the same z. The test wrongly assumed one point over each zero.

## Fitting a double zero of a decaying solution (Part V, 2026-12-18)

In canonical jets with v3 nonzero, nullity forces 2 Re(v1/v3) = abs(v2/v3)^2. Fitting only v1/v3 gives a quadratic residual in two of the three real directions. Fit Im(v1/v3), Re(v2/v3), Im(v2/v3) jointly. For energies 2 and −3, first solve for 2 and −2 with p zero, where conjugation halves the fit, then use this result as the initial guess with p free. To scan for unwanted eigenvalues, normalize the three free waves to one at the matching point. The magnitudes of coefficients in a global exponential basis depend on the choice of origin.

### Part III, narrow bumps and many solitons (2026-12-18)

- For the two-bump example after III.2.8 integrate each shrinking bump in a rescaled coordinate on [0,1]. An adaptive step across the physical cell can miss a narrow support. Use the exact free transfers on the gaps.
- For III.4.14 subtract the occupation of the reference configuration before taking covariances and use shifted log weights. The bare norming constants grow rapidly with the number of sites. The check uses the direct Gram solve only on small arrays. The proof uses relative weights throughout.

## Diagonal atoms and the upper cube root (18 December 2026)

For $(H-z)^{-1}$ extract the positive mass at $E$ using $(-i\varepsilon)G(E+i\varepsilon)$. The coefficient of $1/(z-E)$ has the opposite sign. Embedded atoms need no meromorphic continuation. In III.4.15 choose the upper root of $b^3=E$ for **both** signs. Its argument changes from $2\pi/3$ for positive energy to $\pi/3$ for negative energy. At zero set $b=0$.

## Vanishing spike widths (III.4.17, 18 December 2026)

A uniform mass $m$ on a radius $h=e^{-1/m}$ has logarithmic potential $m(1-\log h)$ at its centre. In floating point the endpoints can coincide long before $h$ underflows. Keep $\log h$ for the centre, and integrate the logarithm analytically after factoring out the distance for remote points. Only the smooth remainder can safely use coincident quadrature nodes.

- (Claude, 2026-12-19) Lyapunov certificates by SDP: A M + M^* A > 0 fixes the inertia of A only through M. A control run on
  a single vertex of the perturbation set gave a feasible A of inertia (0, 3), not a contradiction. Require 0 in the convex hull
  of the vertex set (then the unperturbed shifted matrix fixes the inertia), or certify the inertia of A exactly.

- Half-line Weyl transformations (I.6.5). At the left truncation impose the same free jet in both integrations to test convergence independently. Transporting the transformed jet there would test only the finite-interval identity. The shift in $m_1$ involves $m_1-\bar h$, while the preserved combination is $m_2-hm_1$. Test with nonreal $h$ and at the zero of the rational factor.

- (Claude, 2026-12-19) Lifting a Lyapunov splitting to quartic forms. For X = v v^*, X' = N X + X N^*, a common quadratic
  form on Herm(3) was infeasible even where the ordinary quadratic form exists (I.4.8 at 1.405). The 1-versus-2 splitting of v
  becomes a 3-versus-6 splitting of X, and the tensor square of an inertia-(1,2) form has inertia (5,4). So the lift is not
  automatically at least as strong; do not read its infeasibility as evidence about the threshold.

- **Poisson tail near a band edge (Claude, 2026-12-19).** Comparing a boundary density nu'(E) with Im G(E + i eps)/pi:
  for the periodic third-order test of check_slope_duality.py at E = 0.6, a three-channel band edge near 0.53 made the
  value at eps = 1e-4 wrong by 0.5% (0.43672 against the limit 0.43460); eps = 1e-7 agrees to six digits. Shrink eps
  until the value stops moving before suspecting the formula.

### Growing columns in a slope calculation (19 December 2026)

For III.4.18 use a short transfer across the grid change and compare with the normalized columns. A raw long transfer loses the middle column. For III.4.19 scale the growing Floquet columns at the far end before summing the window Gram matrix. Sum inverse powers from that end and scale the flux matrix by the very same congruence. At real energy remove roundoff from the exact zero rows of the radical before comparing the inverse pencil and the Schur complement.

### Exact bounds for patchworked polynomials, 19 December 2026

In `check_amoeba.py`, adding exact dyadics with very large exponents made small cases unexpectedly slow. Replacing $2^{-d}$ by the upper bound $2^{-\min(d,160)}$ in the positive error sum preserves the direction of every inequality. The edge and centre margins use 64 instead. Small absolute phase errors alone cannot certify absence of other preimages near a real zero. Compare to the weighted sum of one minus cosine.

- **Per-insertion offsets of a Lyapunov exponent (2026-12-19, Claude).** After double commutation on a periodic background the
  operator far to the left is an isospectral but different periodic operator. The "offset" <log|u_left/u_right|> then depends on
  how the Floquet solutions are normalized (geometric mean against mass): the two differ by 0.1-0.5 per cent, which looked like a
  discretization error. Only quantities that telescope along a chain of insertions are meaningful (explore_insertion_offset.py).

- **One-channel backgrounds (2026-12-19, Claude).** q_1 = 0.6 + 0.4 cos 2 pi x, p = 0.3 sin 2 pi x - 0.2 has a three-channel band at
  E = 0.02 to 0.4 (k = E^(1/3) from 0.3 to 0.7); a scan from E = -6 to 8 on a coarse grid missed it. For constant coefficients
  E = k^3 - c k is monotone only for c <= 0: take q_1 with negative mean when one channel at every energy is needed, and count
  the unimodular multipliers on a fine k grid before integrating over energy.

### Extra terms in a flat lower face, Paper 0, 19 December 2026

If a face is given zero height, adjoining exterior points with heights proportional to a facet excess plus the squared norm can bury the first new point. This happened at (3,1) above the pentagon in check_amoeba_orders.py. For the chosen coordinates, subtracting 12 from the exterior heights leaves them positive and puts their tangent planes strictly below the whole face. Check the inequality against the core coefficients as well as the other exterior monomials.

### Periodic cuts and finite series, 19 December 2026

- For a periodic insertion, align the two cuts by whole periods. A moving left phase can change the answer. The fit to a high-energy tail tests the example only. Changing to wave number in the constant example counts all branches without dividing by zero at a turning point.
- For the Green cubic the series of the sheet starts at order two. After truncating at order 12M−2, zero-extend the input before squaring through order 12M. The unknown terms first affect the square at order 12M+1. Rational interpolation can have free parameters when the true denominator is smaller than the degree bound. Compare reduced rational functions.

## Part IV, 19 December 2026

- In the complex-energy test for IV.4.1, obtain the other two roots by multiplying the first by cube roots of unity in the order appropriate to the real interval. Conjugating at a complex energy spoils the contour test. Divide out the free exponential before multiplying the block transfers. Check the ratio of the joined entry to the product on the circles, away from the zeros.
- NumPy reported a divide-by-zero warning in the determinant calculation in part E of `check_scattering.py` on this Mac. All 18 input matrices and outputs were finite. Repeating with `scipy.linalg.det` gave at most 6.35e-15 absolute difference and the same convergence test. The warning's origin is unresolved.

## Part V, 19 December 2026 · Slopes

- Use the zero divisor of the differential, since $d\lambda$ compensates for the projection at branch points. With $\Phi$ indexed by gaps in rows and points in columns, solve $\Phi r=e_1$ and use $r_j^2$, without conjugating. In genus four the conversion is $F=i\mathcal F_Q$ and $R=-n$ after substitution. The derivative of the original elliptic solution fixes the overall sign.
- Distinguish the real splitting involution from the extra involution at $t=0$. The latter preserves slopes by reality. Overlapping intervals test consistency with equality. Disjoint balls certify distinct slopes.

- **Smallest Floquet multiplier from the forward monodromy (Claude, 2026-12-19).** With multipliers near 1e10 the eigenvalue
  solver loses the smallest one to round-off: a K = 4 run of `search_constant_c.py` reported Λ = 4.45 (the top of its grid,
  equal to the proved constant of Theorem I.4.5) from moduli 6.1e10, 6.6e-6, 1.0, whose product is 4e5 instead of 1.
  Backward integration (the inverse monodromy) gave both rates 3.95 against μ = 1.98: no failure. Take the decaying rate from
  the largest eigenvalue of the inverse monodromy, and check that the product of the moduli is 1. Such errors only create
  false failures, so the earlier results for K ≤ 3 stand.

## VII.2.12 · High-energy current, 19 December 2026

Subtract the free velocity at the **same energy**, including the sign $(-1)^{(n+1)/2}$, from the computed current. Using the momentum of the unperturbed band in this subtraction changes the first correction. For $D^3+D$ the two comparisons give $-1$ in the limit and $+1$ exactly, respectively. Use both signs of momentum and enlarge the Fourier window to check mode selection. A finite Bloch matrix alone cannot establish equality of unbounded operator domains.

## Following the real loop in V.2.7 · 19 December 2026

- Sorting the roots afresh at every angle returns the original ordering and hides the exchange. Match each tracked root to the next sample, check bijectivity, compare the largest motion with the smallest sampled gap and repeat at finer resolution. These tests illustrate the local square-root argument. They do not certify the path between samples.
- At the real collision both conjugate pairs of roots coalesce. The discriminant in $\lambda$ vanishes to order two along $t=0$. Use the discriminant of the quartic in $\lambda^2$ to see the simple zero in $a$.
- The mixed slope can have a large gap on a datum that defeats the individual slopes. The obstruction concerns the entire loop. A different scalar can move the tie to another point of the loop.

### Repeated energy, distinct points · 19 December 2026

At a whole fibre in the numerator the elimination polynomial may have a multiple root while the points upstairs are distinct. Work in both coordinates and evaluate holomorphic monomials, with local Taylor coefficients at a multiple point. The projection alone cannot recover the divisor. In check_green_jets.py two selected columns have the same energy. A Vandermonde solve in energy, a sorted-root match, or dividing by the coefficient of eta would fail. The sign of the leading term of the companion is fixed in physical coordinates by lambda = i zeta cubed. A small interval containing zero is only a consistency check.

### Scales in the new inverse examples · 19 December 2026

The auxiliary variable x in check_many_fibres.py is the untranslated energy divided by sqrt(2). Its Taylor solver has a velocity factor 1/sqrt(2). When reusing it in check_ordinary_jets.py with the physical energy, undo that scaling in every derivative, multiplying order j by sqrt(2)^j. For real highest-weight constants use the physical determinant signs. At a multiple projected root evaluate the cubic in local coordinates. Expanded high-degree polynomials lose accuracy near the new energies, so the numerical branch diagnostic works with Y/P.

## 19 December 2026 · Finite-gap transport

For the one-gap recurrence keep the **signed** ordinate when moving to the next root. Taking another positive square root loses the sheet. The two choices at the same initial point give different velocities in the adjacent-site matrix entry. Test that entry by evolving two neighbouring unit vectors. A norm squared cannot detect a channel reversal. When using the bounded correction, freeze the row polynomial before shifting the evaluation site. Compare the integrated current with a sinc formula, which also handles zero frequency. See [the check](../python/check_finite_gap_velocity.py).

## 19 December 2026 · Integrated wave averages

The free normalized geometric sum has supremum one at every length even though its energy integral goes to zero. In Bloch coordinates the Jacobian is the speed divided by the period. Omitting it overweights almost stationary waves. Reanchoring a wave changes the phase of its square. Take the absolute value after the spatial sum and before integration. The [test](../python/check_hull_transport.py) rotates the entire block and checks all starting sites. The two-site matrix includes the factor twice the hopping, with the imaginary part of the Green matrix before division by pi.

## Velocity 9.6 · Physical momentum in a periodic cell · 19 December 2026

For a period $q$ and total twist $\theta$, distribute the phase $e^{i\theta/q}$ over the forward bonds. The derivative representing current is with respect to $k=\theta/q$. Change the total twist by $qh$ for a physical momentum step $h$. A twist on just the last bond requires a separate term for the positions inside the cell. Check derivatives of projections, since eigenvector phases can jump. For the gap estimate take long time at fixed cuts first. A mesh of narrow bands at fixed time can have $T\Delta$ arbitrarily small, leaving a zero lower bound. See [the check](../python/check_current_rates.py).

## Part II.5.5 · Resolving the small multiplier pair · 19 December 2026

Use the continuous coordinates $(y,y'/t,(y''+py)/t^2)$ for jumps in the preprint's $p$. Ordinary second derivatives jump. For positive index, multiply from right to left in space with the scalar damping $e^{-th/2}$ inside each backward exponential over a step of length $h$. The two colliding multipliers stay near unit size. Use the entire cubic discriminant, then factor the difference of cubes to compute their spectral separation. Moving the tail mass to the last box is a numerical approximation. Every finite truncation is in $L^2$ and alone cannot test the weighted summability contradiction. See [the test](../python/check_ramification_scale.py).

## Codex · 19 December 2026 · Two propagation checks

- **Qualification to the Floquet note above.** For a real energy and a periodic pair the period matrix preserves the same nonsingular Hermitian Lagrange form at both ends. Its inverse is similar to its adjoint. Thus the forward and reverse spectral radii agree, and the reverse one is the reciprocal of the smallest forward modulus. The minimum of the two rates retains any genuine shortfall in exact arithmetic. If *only* the smallest multiplier is lost, an accurate growing rate still detects a failure. There is no general one-sided guarantee for floating point, sampled M or missed intervals. The 0.05 grid can also miss short intervals. Compare both directions with the cubic roots and direct moderate transfers in [check_floquet_rates.py](../python/check_floquet_rates.py). When the first sign crosses at 1.91, the second can cross at 1.94 in the very same cell. Stop only once the **upper** end of the bracket cannot improve the current best. An apparent failure at the grid ceiling calls for a fresh calculation.
- **Three-site fitting.** A small absolute tolerance can be large compared with an exponential starting value. At −3 the identical refit gives 2.73e-6 with the old tolerance, 2.83e-8 when scaling only that tolerance and 1.73e-11 with tighter piecewise matrix products. Avoid normalizing inside an insertion without rescaling its norming parameter. See the [V.3.7 diagnosis](stress/diagnosis.md).
- **I.4.8.** Failure to find a fixed positive shift near the critical corner says nothing about a variable scalar shift. The affine choice in (8) preserves the corner test and avoids differentiating the coefficients. Its lower bound degenerates at the critical energy.

## I.4.9 and I.5.2 · Codex, 19 December 2026

- Use the sign of the effective energy λ + p in the one-sided test. On the lower tail conjugate at (−λ,−p). For reflection of a real-energy solution one must also conjugate. Propagate modified jets across coefficient jumps.
- For q₁ = 0 and p = 2 sin(2πx) at energy zero the diagonal Green function has modulus about 130. The default periodic solver gave an absolute discrepancy of 2.52e-7 in the doubled imaginary part, about 1e-9 relatively. Reintegrating the projector with rtol 4e-14 reduced the maximum absolute error below 1e-8. Keep the independent relative test of the default solver. For the step use the limiting jet at the triple root, since the three free eigenvectors coalesce.

## I.5.3 and III.2.11 · Codex, 19 December 2026

- Take the spectral separation against a real point first. The mixed Lagrange identity uses the conjugate of the other parameter. Distance into the left half-line reverses the first derivative, but the Weyl slope always uses the original spatial derivative.
- Modal coefficients in a free window near the triple root grow as the inverse square of the cubic root. The three terms cancel at small depth. In check_plateau_dos.py use a transfer Taylor series for depth times absolute wave number below 0.5, and remove the common growing factor for long propagation. The step at the marker is checked against ordinary jets. Keep the cubic Jacobian in energy quadrature.
- For a stationary point the block probability must be multiplied by occupied length and divided by mean block length. Truncating the weighted law at a finite index loses a telescoping tail that supplies the main term. Sum it before rounding.

## III.2.12–13 · Codex, 19 December 2026

The density at the label requires polynomial propagation at zero wave number. Do not evaluate a singular Vandermonde there. In the free gap with scaled jets $(k^2u,ku',u'')$ use a Taylor expansion for $kx<1/2$ and remove the common growing exponential for larger $kx$. Pair the left slopes with the reversed array for the right by reflection and conjugation. To test the Cantor endpoint, take shells by the first nonzero digit and cancel the power of four analytically. At level 1024 neither the raw shell radius nor its weight is representable in double precision. See [check_plateau_kernel.py](../python/check_plateau_kernel.py).

## III.2.14–15 · Codex, 19 December 2026

For $q_1=-1$, $p=0$, a wave number $v$ has energy $v^3+v$. Its reciprocal speed is **twice** the real part of $1/b$. The first version of the new constant test omitted this two. The paper's $D=\operatorname{Re}(1/b)/\pi$ is consistent with the Fourier density $1/(2\pi(3v^2+1))$. In the long periodic gap recover the right line from the opposite end by reflection. A mesh approximation to the first exit need not locate the exact hitting time. The estimate uses the first exit in the proof, and only the samples in [the script](../python/check_dos_capacity.py).

### 19 December 2026 · Brezhnev Example 2

Use $u=q_1$, $v=q_0+q_{1,x}/2$ and $\mu=3y$ because the commuting operator in the example is $3P_4$. Differentiate its eigenvector equation before imposing a zero. At $u=0$ avoid division by the coefficient of $y$ in the inversion polynomial. At a repeated projection count the actual eigenvectors with first entry zero. For simple projections, reduce the eigenvector equation modulo the divisor polynomial to avoid matching numerical roots. In SymPy, take the determinant of the matrix returned by `minor_submatrix(2, 0)` for the (1,3) adjugate entry. See [the exact test](../python/check_brezhnev.py).

### 19 December 2026 · Infinitesimal Boussinesq variation

For I.6.6 differentiate the normalized ratio. Eigenvector phases from separate monodromy calculations need not agree. In the self-adjoint convention use imaginary second time, so the coefficient direction is $(-2p_x,-q_{1,xxx}/6-2q_1q_{1,x}/3)$. The conjugation bar in Yurko's Theorem 2.4.1(6) disappears in the extracted text. Read the [page image](../references/requested_1219/yurko_book/yurko2002.pdf#page=203).

## 19 December 2026 · Codex · III.3.5

For a long Jordan packet the highest forward difference nearly cancels in the interior. Form differences in integers before dividing by the common norm. Compare the **squared** peak fraction with the relative defect in norm. Doubling length changes them by different factors, about 1/2 and 1/2^n respectively. For the periodic transfer use scaled jets and moderate energies. Very large energies can hide the small multipliers in roundoff even when the mathematical separation improves. See [check_quasiperiodic_ac.py](../python/check_quasiperiodic_ac.py).

## 19 December 2026 · Codex · II.4.2 and I.5.4

At an energy where all multipliers have unit modulus, a multiple root can make the log-modulus test vanish outside the set of three distinct Bloch channels. Check separation too. At zero energy on free tails the triple root in the new bump test is handled by its limiting constant jet. When testing the two ends use the right solution at the conjugate energy and reverse the sign of the flux at the left end when changing to outward distance.

## 19 December 2026 · Codex · One-channel travel times

A raw cubic transfer over a very long block overflows. For the two outer lines divide by the leading exponential in the appropriate direction before propagating, then normalize by the first jet entry. For the central phase, projective normalization alone loses a bounded endpoint contribution. The mixed Lagrange identity in [I.5.6](density-speed.md) keeps both terms. Resolve interfaces separately when integrating a long block. A midpoint value only approximates the bulk. The step packet comparison uses the speed as a multiplier on the energy amplitudes before inversion.

## 19 December 2026 · Periodic tests with both coefficients

- In [II.4.3](velocity-p.md) compute the residual after the two primitive cancellations. Keep the full convolution bandwidth, including the last modes of the squared second primitive. Remove the mean of p in the test and keep the matching energy shift in any ODE comparison. A mesh in energy can miss the entire three-channel band.
- Under the form hypothesis both real Weyl slopes can be negative. In [the gap check](../python/check_velocity_gap.py), at amplitude 0.1, m = p = E = 0 and base point 1/4 the slopes are about −0.089 and −0.211. Test their difference and the two corrected fluxes. The separate sign test from q₁ ≤ 0 would incorrectly reject this case.

- **Free propagation in scaled jets (Claude, 2026-12-19).** Scaling jets by (1, k, k^2) and propagating in the eigenbasis loses
  all digits over short distances when k = |t|^(1/3) < 1e-8: terms of size 1/k^2 cancel to O(1). In test_plateau_ergodic.py
  h = 1e-18 gave nan. Use exp(xN) entry by entry: f_0 + f_1 N + f_2 N^2 with the series f_j for |kx| <= 2, and the
  scaled exponential sum otherwise.

## 19 December 2026 · Critical periodic bands and cosine threshold

- [II.4.4](critical-band.md) scales momentum by 2π and energy by (2π)³. The periodic slope in the proof is the physical derivative divided by (2π)². Omitting this conversion changes the leading width. The displacement of the periodic eigenvalue can be much larger than the width. Bracket extrema in momentum around zero, then propagate at the resulting energies.
- [II.4.5](cosine-threshold.md) uses the unscaled angle. Near coalescence use the derivative of the continued fraction at zero. For the upper bound combine the smaller denominator with the larger numerator at every step, with the choices reversed for the lower bound. Floating-point multipliers at the triple root do not certify the threshold.

## 19 December 2026 · III.2.18, moving peaks

The peak center can be many orders of magnitude larger than the radius used in the rearrangement test. Forming the sum and subtracting the center again can give exactly zero. Keep the offset separate. For the slow example compare the transformed endpoints log₂ log₂(1/s) as integers. The lengths themselves can be too large even to store as integers. The block law is proportional to w/L, whereas the time spent on a plateau is proportional to w. See [the check](../python/check_dos_endpoint.py).

### Spectral recovery · 19 December 2026

- For the primitive comparison, match its Laurent constant on the two sides before shifting both together. Setting both polynomial constants to zero from the start can lose pairs. The sign test for the two examples uses the centered numerator coordinate w.
- For a squarefree monic quintic Q, the sum of N(y)/Q′(y) over its roots is the fourth coefficient of the remainder of N modulo Q. Reducing N/Q′ modulo Q and taking its fourth coefficient inserts the denominator twice. The exact check instead verifies the partial fraction identity.
- For the nested notes, first copy the source to tools/_build/notes/ so the build script can find it with the notes/ prefix. Keep the status environments excluded in the reading PDF.

### Discrete diagonal and return probabilities (20 December 2026)

- In the jet at n+1 the scalar site n is row 2. Use adjugate entry (2,1), hence cofactor (1,2), and a bilinear left eigenline. The zero set of the projector entry is easiest to test off the branch locus. On the curve it is the differential that stays regular through ramification.
- Count regular crossings with signs of velocities. Their magnitudes need not cancel. The symbol sin(t) + sin(2t)/4 gives velocities 3/2 and −1/2 at zero energy.
- Reduction modulo a prime tests nonvanishing. It says nothing about positivity over the reals. The real example uses rational isolating intervals separately.
- A positive Bloch solution with multiplier other than one grows at one end. Telescoping is valid on finite paths. A finite ring adds winding paths and can spoil the return comparison between multipliers. Test these moments away from boundaries. Compare kernels on the ring only within the same multiplier group.

### Finite return data (20 December 2026)

- For a cell offset j the gauge factor is B raised to j, which can be negative as an exponent. Python integer powers with negative exponents silently become floats, even for B = 1. Use a SymPy integer before taking the power. Likewise use exact zero in rational shifts. Both conversions caused false failures in check_discrete_moments.py before correction.
- In the walk reconstruction the transition 3 to 0 is the translated 0 to −3 entry. Retain the holding rates in all powers. Center only for the scalar reconstruction. The fourth-order two-site inverse uses the original generator.
- The FFT example checks a cyclic law. Follow the moving mean and translate the residue class with it. The uniform estimates on the infinite lattice require a separate proof.

## Paper 0.10.7 and VII.5.7–9 · 20 December 2026

- A spatial maximum on the square lattice saturates after one period. Use circular unions and vary the window length. The grid estimate counts thresholds on finitely many sampled phases, so very large thresholds at fixed resolution eventually give poor relative accuracy.
- In a collision the interaction factor is quadratic in the gap. At gap 1e−16 even the energies may coincide in machine precision. Form the gap and the Gram matrix at high precision and evaluate in both displaced frames. Fixed-window tests alone lose both normalized states.
- Reversing unmodified binary digits codes both −2 and 1 as 1/2. Complement the alternating digits and allow closed intervals at the finite truncation. The depth of a test cylinder is independent of the number of soliton sites.
- For wave packets divide the real wave by one unimodular factor at a common reference cell. Different local factors preserve diagonal densities but can change cross terms between cells.

## VII.5.10 · Quasiperiodic matching, 20 December 2026

- Compare the energy derivative with the norm including both exterior exponential tails. The chart at the output uses an energy-dependent basis. Holding that basis fixed misses the tails.
- Propagate in both directions one cell at a time, renormalizing the leading coordinate. Inverting the long product loses the decaying line. The ODE check uses the shifted third jet, while the independent monodromy uses the ordinary jet.
- The inner cut of an added outer interval is still an old cut. It can fail the new cut test. The script checks that failure as well as the old-level exclusion of returns.

## All-period discrete inverse, 20 December 2026

- In the basis 1, w, 1/w the cubic gives W/w² = U − w − V/w. Interchanging U and −V when shifting a solution backwards breaks the recurrence even in period two.
- At even period the extra cancellation is at the point selected by the residue. In the transfer based on the jet (1, 0, −1) in site indices this is the product of the even d's. Generic modular examples may exhibit accidental coincidences of neighbouring coefficients over small fields. Stored split examples use 1000000007.

### Separated powers and real fold signs, 20 December 2026

For check_h2_sharp.py the roots occupy very different scales. Standard joint isolation of D and Q exceeded 60 seconds in the initial N ≤ 4 run. SymPy intervals([D, Q], fast=True) uses accelerated exact isolation. Ordering the roots jointly lets us track the sign of Q at a fold by its intervening real zeros, including even multiplicities. Check gcd(D,Q) and squarefreeness of D first. A square factor in Q at L is intentional before the final small perturbation. On the negative axis the factor (1−z/L)^2 increases the magnitude. Choose L after epsilon and the shift last. The two degree-seven tests show the difference between a viable small perturbation and one that loses an oval.

## Sampling a two-point kernel near infinity · 20 December 2026

In python/check_row_kernel.py the elliptic uniformizing variable differs from kappa = z^(-1/2) beyond leading order. Include the Jacobian in the expansion. With 75-digit working precision, radius 0.08 and 80 angles the constant Fourier coefficient had an error about 3.3e−34, consistent with aliasing from the nearby pole. At 144 angles the maximum scaled error was 1.8e−62 with the same tolerance 1e−48. This is a floating-point test, without an interval error bound.

- (Claude, 2026-12-20) Counting ovals from isolating intervals of the discriminant: test the sign of D between the right end of one
  interval and the left end of the next, never at the average of the two midpoints. Unrefined intervals such as [1, 2] put that
  point beyond the next root. A wrong count of 1 instead of 2 for an m = 5 curve showed it.

- (Claude, 2026-12-25) Testing a strong limit that has no rate (VI.9.4): a fixed tolerance at the last time is arbitrary. Test that the error decreases over
  doubled times and add a control with the wrong limit (here the free speed 2 sqrt(E)), whose error must level off.

### 26 December 2026 · Radical of a whole Weyl space

When p is smaller than q, the limiting restriction of J to a p-plane can vanish identically. A relative rank threshold based on its own largest singular value can then classify a vanishing matrix as full rank at small imaginary energy. In check_index_channels.py the frame is orthonormal and J has norm one, so the absolute tolerance refers to that fixed scale.

## Narrow triangular coefficients

In check_invariant_cost.py an adaptive integrator could step over an entire narrow peak despite a cap based on the length of the full interval. Split at the start, peak and end of each triangle, including overlaps, and use a step cap on each piece. Sampling the resulting trajectory still gives only a numerical test of a supremum.

## Odd-order matching and interval proofs · 26 December 2026

* A normalized interior frame may contain a row of size exponentially small in the width. Store the prescribed identity rows exactly after a change of coordinates. A rounding error from multiplying a matrix by its inverse is amplified by the growing modes. In VII.2.19 the reflected growing coefficient also needs the phase relative to the middle oscillatory mode.
* At the order-five double level fix the three redundant parameters only after the floating-point rank-five Newton solve. Freezing them at the earlier search seed changed the square Newton problem enough to lose convergence.
* Do not take a Python maximum of overlapping real balls as an interval upper bound. Check each row separately or sum nonnegative bounds. The double-level certificate uses sums. In the weighted two-state shooting test, enclose the whole position cell at a common spectral parameter for both signs.

## Lead paper 2.1 · locally integrable potentials · 26 December 2026

For R(x)=x^(−3/4)C+xB use x=t⁴. Form R dx/dt directly as 4C+4t⁷B even at zero. For general Hermitian J the zero-energy transfer U preserves J, not necessarily the Euclidean norm. The transformed equation uses U*U, so replacing it by the identity can pass a commuting test and fail with mixing. Part E of check_dirac_wire.py uses unequal weights and a noncommuting regular term.

## 27 December 2026 · Odd density and cubic endpoint

In #297 the weight sum from m=2 through n is 1/2−2^(−n). Verify it against the finite sum. Bound the symbol on the whole frequency cell before forming the quotient. For #300 an interval determinant containing zero cannot prove semidefiniteness. Use the exact kernel vector and complementary minor. Use the refined root for monodromy, since the broad isolating interval is enough only for the signs of the other minors. For q=1−a(1+cos(2πx)) the derivative has positive sine sign.

## 27 December 2026 · Simultaneous transfer shooting (#303)

At energies −1, 0, 2 a frozen finite-difference Jacobian stalled at a full relative matrix residual of 2.44e−6. Updating the first variation with only nine directions still left a poorly conditioned square system (condition number about 5.7e7 at the failed iterate). Use 21 directions, integrate the conjugated variation with the solution and solve by least squares at each step. Retest the original target by integrating again without variations. The original 1e−7 tolerance is unchanged. These are shooting diagnostics, not a proof of reachability.

## 27 December 2026 · #305 · Interlacing

The implicit solution is guaranteed only for a sufficiently large positive multiple of the kernel vector. A trial starting with multiplier 6 failed the check. Multiplier 150 passed with the original target and accuracy requirements. Check the transfer by integrating the Gram determinant potential independently, including off the Dirichlet spectrum. The upper right entry stays invariant at every energy.

## 27 December 2026 · #307 · Small factors of the characteristic function

In the three-sample test the high spectral blocks beginning at 18 and 55 were insufficient to place the roots in the required gaps. Keeping the same data, moving the second block to 125–250 passed. Compute the small displacement as an independent factor, since adding it to an energy and subtracting the energy may round to zero. The product test checks the scaled algebra. The separate integration uses a moderate finite change of four norming constants.

## 27 December 2026 · VII.5.10

Unit multipliers may be distinct while their quotient cancels a spatial Fourier mode. Keep the off-diagonal entries of the mean Gram matrix. In check_odd_phase_velocity.py the weight has a harmonic at the distance between adjacent roots. Replacing the mean by the identity changes the scaled propagator by more than 0.06.

### Recovery III, skew square

The integral over the line of the even multiplier divided by 2π gives the half-line integral divided by π. Its coefficient is beta(3/n,3−3/n)/(nπ). Pair the two signs of the frequency before subtracting the free value and dividing by a small power.

### Recovery III · grid measurements

For separated sign profiles solve for the perturbation of the kernel and subtract those corrections directly. Subtracting order-one free diagonals can destroy the sign signal. In order eight the slower onset of the two-root approximation at h=0.105 required h=0.075 for the 0.002 tolerance. Both grid sizes then passed.

### IV.5.4 · #366

The helper solve in check_even_control.py normalizes the jet after each subinterval. For the derivative of the left decaying line use the ratio of the oscillatory and growing coordinates. Comparing an unnormalized derivative with a single normalized coordinate introduces a spurious factor. For leakage at a distant cutoff use the exact exterior eigenfunction. Continuing a numerical match into a long tail magnifies a tiny growing component.

### Dispersion 2.4, 4.2 · inflections near a collision

Energy differences lose the curvature signal near the tuned point. Use eigenvector derivatives or a Taylor recursion in a fixed gauge. In the half-period calculation center the Fourier section about the two resonant modes. Near an opened crossing a small gap can give a large third derivative at a zero of curvature. A count of sign changes cannot exclude multiple zeros.

### #378 · spectral derivatives at small frequency transfer

Direct subtraction in a residue denominator loses the small transfer. At a root r, set t = ±ξ/r and expand z((1+t)⁵ − 1) and its z derivative (1+t)⁴ − 1 before dividing. The derivative holds ξ fixed. This matters for the weighted moment integral near zero.

### #381 · contact at the second infinity

The Fourier fit to a small band alone cannot show that two coefficients vanish. Use s = 1/y, the branch W(0) = −2, and the residual after subtracting the tangent. The period-π calculation converts to period one by multiplying the slope by π² and the seventh coefficient by π⁻⁴. The radius of a certified box is meaningful only with the full center used by that calculation.

### Dispersion 5.2, 5.4–7 · periods, momentum and the propagation error

For the real half-period integral use b/(D(D+U)) instead of 1 − U/D at large r to avoid subtracting nearly equal numbers. Distinguish a rescaling of the lattice from a change of the contact parameter. In the propagation check the continuous momentum is measured from the fixed point, and a Fourier section has an arbitrary eigenvector sign. Use the product at the two positions and antisymmetrize the computed energies before subtracting the linear phase. Multiplication by a large time amplifies an apparent constant offset. An error estimate O(width) does not require a ratio of successive errors equal to the ratio of widths, since their leading coefficients can vary or vanish. In the ninth coefficient keep the term from k(s)⁷ of order s⁹.

### Interval quadrature · cells must meet exactly (#383)

In an interval integration the centre (a + b)/2 and half-length (b − a)/2 of a cell were floating-point numbers and were rounded. The cells then had gaps of 10⁻¹⁷, and the enclosure, of radius 10⁻⁴⁰, was wrong by 10⁻¹⁸. Use dyadic ends such as multiples of 2⁻³⁰. Run the same integral with two different subdivisions and require that the enclosures meet. A square root with argument near the negative axis also straddles the cut of the principal branch: use i√(−u).

### Dispersion 6.1–3 · divisor collisions and the two highest orders

For Dispersion 6.3 the growing multiplier at zero of the period-107 example is about 3.4·10¹⁹. The smaller eigenvalues of the full transfer matrix cannot be read in double precision. Compare the dominant multiplier and independently use a Hermitian Fourier section for the real branch. Match the sign of the integral to the sheet at zero before exponentiation. For a shifted divisor path the inverse cosh multiplier is smoothing, but the tanh multiplier used to compare real and imaginary parts retains a jump at the artificial seam. Smooth both sides of that diagnostic and compare two distinct displacements on an interior interval. Use the FFT period equal to the sample count times the spacing, including the additional sample on a closed finite interval.

For Dispersion 6.2 counting only the compact ovals away from infinity leaves a spurious possibility with two ovals in odd genus. The properness proof removes it. The script retains this case as a negative control.

### Dispersion 7.1–3 · periods at moving branch values

Transport the homology basis continuously. Sorting periods by absolute size at a symmetric pair can turn a nonzero derivative into a spurious cusp. In the genus-two reduction the period of x dx/Y uses the finite part at infinity. Subtract the constant term after x = ξ − r².

For the genus-four derivative set z = eᵢ(1 − s²) before differentiating. The i-th normalized factor of the discriminant is exactly s² and drops out of its logarithmic derivative. Treating it as a varying denominator at the endpoint loses the cancellation. Test the transfer of each worker's ball by parsing its decimal representation and checking containment. A small residual in a truncated power series does not certify its coefficients. Use formal Newton iteration with a unit derivative and enclosing arithmetic.

### Dispersion 7.4–5 · slit scales and Green functions

Changing the pole of a Dirichlet Green function across the integration cycle changes its conjugate period by 2π up to sign. Use transported cycles away from the energy arc, then continue the derivative. Scaling the period equations by N also requires scaling the old coordinate changes by 1/N. To test the Jacobian, eliminate the flux equations before differentiating in slit energies. The factor φ(P) then cancels. Coincident slit positions give a useful singular control.

For the genus-three model, integrate around the short oval on a fixed circle enclosing the two branch values and transport the square root continuously. Compare with the slit integral. The variable log d resolves the period derivative as the interval collapses. A rational target should be bracketed on the actual branch. In the sample, one quarter was outside the original search interval and equal periods were inside.

## Julia trial for fifth-order transfer and QR, 31 December 2026

[Recorded Python times](check-runs.json) across six scripts using the same fifth-order equation were 1296.7 s for ergodic_odd, 691.1 for kotani_odd, 243.4 for weyl_split, 108.8 for strip_odd, 92.2 for multichannel and 50.1 for window_odd. Each input hash checked against the local source and its dependencies. This sums independent elapsed times, including unrelated work and possible concurrent load. It is not a saving estimate.

I compared [step and dominant](../python/check_ergodic_odd.py) with a temporary single-thread Julia 1.13.5 implementation of the weak and strong families. Complex doubles, the SciPy DOP853 coefficients and embedded error formula, relative tolerance 1e-10 and absolute tolerance 1e-12. Julia used an initial step of magnitude 0.01 and reused stage buffers. SciPy selected its initial step automatically. No dense output. Timings on this Mac included both directions at 2.5 ± 0.04i.

- 64 independent 5 by 3 integrations of length one, starting at signed integers 0 through 15. Median Python 169 ms and warm Julia 1.64 ms. Maximum component error divided by one plus reference magnitude was 7.63e-12 or less.
- Four 128-unit trajectories, from ±128 to zero, QR after every unit, same initial frame from NumPy seed 1. Python 1.366 s and warm Julia 13.57 ms. The four Frobenius distances between the final orthogonal projectors were at most 9.62e-12. Compare projectors since column phases are arbitrary.
- A fresh Julia process took 1.47 s for compilation, file input, both comparisons and all timing repetitions. Launch once per batch. No production change. A full comparison still needs the original long lengths at epsilon 0.01, ranks, exponents, conserved forms, the reverse direction and failed-step handling. Keep algebraic controls and the Python reference. Any production runner must include Julia sources in stale checks.
- Next candidates are the third-order orbit and exponent calculations in [ergodic](../python/check_ergodic.py) and [kotani](../python/check_kotani.py), then the fixed-step loop in [qp_coexistence](../python/check_qp_coexistence.py). First profile the split between symbolic generation and numerical callbacks in compact_weyl_independent, and the time spent in FFTs and eigensolvers in continuum_velocity.

### 31 December 2026 · Codex · Origin values from power moments

In [log_periodic_controls](../python/check_christoffel_switch.py) the even Hankel system for cutoff 256 gave an indeterminate ball at 1600 and 2048 bits despite positive density. A different size even reported a singular matrix at 2048 bits. Rebuild the entries from the exact rationals inside the higher precision context. At 3072 bits the 256 case gave over 800 relative accuracy bits. Check relative accuracy before reporting any value. A smaller problem can fail at a precision where a larger case passed.

### Christoffel III, small count deficit, 1 January 2027

For the balanced rotating examples in Theorem 6.3 subtracting 2(n−1) from twice the Gram area loses the signal. Integrate the excess of the clock over the reference clock directly and subtract the anisotropy correction (λ₊−λ₋)²/(trace + 2√det) using the two Gram eigenvalues. The scaled distances can approach the limiting coefficient from either side. Compare quadrature meshes before judging the asymptotics.
