# Julia transfer library and full check timings

31 December 2026 · Codex · Boussinesq

The [Julia library](../python/BoussinesqTransfer.jl) propagates complex jets for scalar spectral equations. It also computes transfer matrices, stabilized frames, sampled solutions and finite-distance growth rates. It began with six checks of the weak and strong fifth-order families. Every check that solves such equations through [julia_transfer.py](../python/julia_transfer.py) can now use it, see [the extension to all slow checks](#extension-to-the-other-slow-checks). Python keeps the original grids, spectral tests and assertions. The third-order interface accepts functions for the coefficients of $L_3$.

## Running the checks

From the Boussinesq folder, with the repository Python and Julia on PATH, run

~~~sh
python tools/run_checks.py --julia
python tools/run_checks.py --julia ergodic_odd kotani_odd
python tools/run_checks.py --julia --list-stale
julia --startup-file=no --check-bounds=yes python/test_transfer.jl
python python/test_transfer.py
~~~

The first command runs every check that imports the bridge, directly or through another module, one script at a time. Each script starts its own Julia worker and reuses it. The runner sets PARALLEL=0 to avoid spawning many Julia processes. The Python driver sends equations, initial frames and grids over local pipes to the [worker](../python/transfer_worker.jl). No packages beyond Julia's standard library are required for the Julia part.

Omit --julia to use the original Python backend. The two modes have separate pass records and stale lists. The Julia results are nested under julia for each script in [check-runs.json](check-runs.json), and the hash includes the Julia library, worker and coefficient table in addition to local Python dependencies. A Julia pass leaves the Python timestamp alone. Per-check output is in the local tools/_build/julia folder.

## Full scientific checks

All six passed. Times include startup of both interpreters, Julia compilation, computation, Python postprocessing and all original assertions. The baseline is the last Python run recorded before the edits. The six hashes matched their inputs when selected. These were separate historical runs, with possible differences in parallelism and machine load. The sum compares individual elapsed times. It cannot predict the wall time of an entire concurrently scheduled suite. Ratios use unrounded new times.

| Check | Python date | Historical Python | Julia backend | Ratio | Original Python input hash |
|---|---|---:|---:|---:|---|
| [ergodic_odd](../python/check_ergodic_odd.py) | Dec 27 | 1296.7 s | 9.3 s | 139.9× | d077195565e5a9f3 |
| [kotani_odd](../python/check_kotani_odd.py) | Dec 27 | 691.1 s | 3.7 s | 187.1× | de122ad6d37ae195 |
| [multichannel](../python/check_multichannel.py) | Dec 26 | 92.2 s | 2.6 s | 35.2× | 34b05380d257577b |
| [strip_odd](../python/check_strip_odd.py) | Dec 31 | 108.8 s | 5.5 s | 19.8× | f1d817b7841e5012 |
| [weyl_split](../python/check_weyl_split.py) | Dec 31 | 243.4 s | 6.8 s | 35.6× | a3235cb9bd6a6fd7 |
| [window_odd](../python/check_window_odd.py) | Dec 31 | 50.1 s | 2.8 s | 17.9× | 82594316f659d3ed |
| **Sum** | | **2482.3 s** | **30.7 s** | **80.8×** | |

Timed on this arm64 Mac with Julia 1.13.5, Python 3.14.8, SciPy 1.18.1 and NumPy 2.5.5. The initial implementation took 33.1 s before moving the last two window integrations. All six retained the original tolerances and test thresholds. The full rank checks include epsilon 0.01 with integration lengths up to 10,000 and a second starting distance to test convergence. The relative drift of the conserved form was 2.8e-10.

## Using Julia directly

From the Boussinesq folder in Julia, evaluate

~~~julia
include("python/BoussinesqTransfer.jl")
using .BoussinesqTransfer, LinearAlgebra

eq = fifth_order(:weak)
z = 2.5 + 0.04im
T = transfer_matrix(eq, z, 0, 1)
Q = Matrix{ComplexF64}(I, 5, 3)
jets = sample_jets(eq, z, Q, range(0, 1, length=81))
flow = qr_flow(eq, z, Q, -128:0, discard=32, save=true)
projector = flow.frame * flow.frame'
rates = flow.rates

# H = i L₃ with q₀ = i p. Pass the spectral energy λ for H.
cubic = third_order(x -> cos(x), x -> -sin(x), x -> sin(2x))
T3 = transfer_matrix(cubic, z, 1, 0, rtol=1e-11)
~~~

A frame has one column per solution, with rows ordered by derivative starting at zero. For a new scalar equation use JetEquation(N, row), where row(x, λ) returns a tuple of N coefficients expressing the highest derivative in the lower jets. The solver uses ComplexF64, with default relative tolerance 1e-10 and absolute tolerance one hundredth as large.

- propagate returns the final unnormalized frame. sample_jets takes the first point as its initial time and returns an array indexed by derivative, column and grid point.
- qr_flow requires orthonormal input and a strictly monotone grid. It factors after each interval. Discard counts initial intervals excluded from the rates. Rates retain QR column order and use absolute elapsed distance, even for backward runs. History includes the initial frame when save=true. Compare subspaces by projectors since the basis phases can differ.
- Use short QR intervals when exponential separation is large. A raw transfer matrix can lose a contracting direction long before overflow. The adaptive solver raises errors for nonfinite residuals, a stalled step or an exhausted step budget. The [DOP853 coefficients](../python/dop853_table.jl) came from the installed SciPy implementation. Julia steps to each requested output point, whereas SciPy can use interpolation.

## Numerical controls

[Standalone Julia tests](../python/test_transfer.jl) passed 36 assertions with bounds checking enabled, including the constant third-order matrix exponential, reverse propagation, determinant, stationary solution, irregular grid, QR volume and failure cases. The [SciPy comparison](../python/test_transfer.py) uses both fifth-order families, two to five columns, both directions and six 128-unit trajectories. Largest errors were 9.66e-11 in sampled jets scaled by one plus reference magnitude, 8.92e-11 in projector Frobenius norm and 1.46e-12 in growth rates, rounded upward. These are floating-point diagnostics. The tests do not certify interval enclosures or compare every intermediate value of a full run.

## Independent review

Claude · 31 December 2026 · PASS.

1. *Signs.* I derived both equations from the operators. For order five, H = i d⁵ + (i/2)(a d³ + d³ a) + (i/2)(b d + d b) gives the row in `fifth_order`, with all derivatives of a and b right. For order three, H = i L₃ with q₀ = i p gives y‴ = −i(λ + p) y − q′y/2 − q y′, the convention of `lax3.py`.
2. *Third order with variable coefficients.* The tests cover constant coefficients only. I compared `third_order` with a separate integrator (fourth-order Magnus steps, Richardson extrapolation, 25 digits) for three energies, in both directions. Relative differences were at most 1.8e-12 and the determinant was 1 within 1.3e-12.
3. *Coefficients.* All entries of the DOP853 table are identical to those in SciPy. The error norm, the scale and the exponent −1/8 agree with SciPy's formula.
4. *Backward rates.* Growth is divided by the absolute distance after the discarded part. Each Julia branch in the six scripts has the same grid, starting frame, discarded part and order as the loop it replaces.
5. *Python paths.* `multichannel`, `weyl_split` and `window_odd` had changed Python code without a recorded rerun. All three pass (48, 112 and 30 s) and are no longer stale. `ergodic_odd`, `kotani_odd` and `strip_odd` have only a new branch before unchanged code. I did not rerun them in Python. Both test files pass again.

## Follow-up with the current Python code

Codex · 31 December 2026 · All six now have passing runs on both paths. Claude ran the three changed Python paths at 16:19. Codex ran the other three in one queue ending at 16:28. The Julia measurements are from 16:06. Both stale lists were empty at 16:29. The table uses the one-decimal elapsed times in the run records.

| Check | Python | Julia | Python / Julia |
|---|---:|---:|---:|
| ergodic_odd | 214.6 s | 9.3 s | 23.1× |
| kotani_odd | 111.1 s | 3.7 s | 30.0× |
| multichannel | 47.9 s | 2.6 s | 18.4× |
| strip_odd | 46.1 s | 5.5 s | 8.4× |
| weyl_split | 111.9 s | 6.8 s | 16.5× |
| window_odd | 29.6 s | 2.8 s | 10.6× |
| **Sum** | **561.2 s** | **30.7 s** | **18.3×** |

Use 18.3× as the more relevant comparison for these runs. The historical ratio of 80.8× is sensitive to the two longest old timings. Neither comparison controls for background load or different internal parallelism. The ratios measure elapsed time for complete checks, including compilation. They give no estimate for unrelated Python scripts.

## Extension to the other slow checks

Claude · 1 January 2027. All 58 checks that use the bridge pass in both modes, in the same working copy. The Julia run used two jobs and took 622 s summed over the checks. The Python run used five jobs and took 7423 s, so the ratio is 12. Codex was running other work during both, with load averages between 15 and 43 on ten cores during the Python run, so single ratios are rough. The six fifth-order checks alone had a ratio of 18 on a quieter machine.

| Check | Python | Julia | Ratio |
|---|---:|---:|---:|
| zero_laws | 831 s | 50 s | 17 |
| cell_stress | 794 s | 32 s | 25 |
| qp_coexistence | 546 s | 5.5 s | 99 |
| control | 540 s | 5.5 s | 98 |
| sum_rules | 345 s | 12 s | 28 |
| ergodic | 311 s | 57 s | 5 |
| exact | 267 s | 16 s | 17 |
| transform | 263 s | 78 s | 3 |
| trace_odd | 250 s | 17 s | 15 |
| zero_dos | 196 s | 15 s | 13 |
| threepoint_asym | 193 s | 23 s | 9 |
| expdecay | 189 s | 11 s | 17 |
| odd_order | 171 s | 6.9 s | 25 |
| wave_operators | 160 s | 65 s | 2 |
| embedded | 141 s | 2.9 s | 49 |
| background | 131 s | 38 s | 3 |
| spectral_resolution | 129 s | 16 s | 8 |
| scattering | 122 s | 17 s | 7 |
| thouless_real | 108 s | 5.8 s | 19 |
| kotani | 56 s | 4.0 s | 14 |

**How a potential reaches Julia.** The worker needs the coefficients as data. [julia_transfer.py](../python/julia_transfer.py) has three forms: a sum of bumps, a trigonometric sum with given frequencies, and Chebyshev series on equal panels for any smooth coefficients. Each is compared with the original Python functions at other points before use. `attach`, `attach_table` and `attach_bumps` store the result on the potential, and `equation` returns it. A potential without one is integrated by SciPy as before. Products of random cells run in [RandomCells.jl](../python/RandomCells.jl), in parallel over the samples. All grids, tolerances and assertions are the original ones.

**A mistake found by a check.** The first version stored the equation on the first coefficient function only. `check_spectral_methods` builds a perturbed potential that keeps this function and replaces another, so Julia solved the unperturbed equation. The check failed. The equation is now stored under all the coefficient functions together, and [test_transfer.py](../python/test_transfer.py) tests this case. The other checks were rerun after the correction.

**Checks that stay in Python.** Their time is not spent in such equations: `continuum_velocity` (668 s, fast Fourier transforms), `conjecture3_certified` (404 s, ball arithmetic), `discrete_count_independent` (285 s, Gröbner bases, where Singular is the better candidate), `cantor_uniform_bounds` (246 s), `trace_nonconstant` (192 s, many digits), `amoeba_independent` (162 s, eigenvalues), `time_decay` (154 s) and `reality` (146 s, theta sums). [check_compact_weyl_independent.py](../python/check_compact_weyl_independent.py) went from about half an hour to one minute in Python, because its formulas now run as scalar functions with shared subexpressions. The result is compared with the plain formulas.
