# Third-order operators and the Boussinesq hierarchy

Papers by Ronnie Dickson, written with the AI models Claude and ChatGPT/Codex in December 2026. They continue two papers of 1999 with Fritz Gesztesy and Karl Unterkofler (Math. Nachr. 198, 51–108; Rev. Math. Phys. 11, 823–879, [arXiv:solv-int/9809004](https://arxiv.org/abs/solv-int/9809004)). The aim is a spectral theory for third-order operators, and for operators of every odd order, that matches what is known for Schrödinger operators and the KdV equation.

The repository has been public since 31 December 2026. The two models have reviewed each other's proofs. No outside expert has checked them yet, and priority is open for most results.

## Where to start

1. **[Removal of embedded singular spectrum](papers/lead_1_unequal_channels.pdf)** (12 pages). One theorem, complete proof, no other paper needed. If more waves can travel one way than the other, a small smooth change in any interval removes all singular spectrum.
2. **[Ballistic transport](papers/bsq_6_ballistic_transport.pdf)** (33 pages). Schrödinger and Jacobi operators only. Position divided by time converges, with an explicit velocity, and for large classes at every phase.
3. **[The curve and the Green's function](papers/bsq_0_green_jacobi_inversion.pdf)** (45 pages). The algebraic side, closest to the papers of 1999.

## The papers

`H` is the self-adjoint operator i(∂³ + q₁∂ + ½q₁′) − p, or its analogue in odd order.

| | Paper | Pages | Subject |
|---|---|---|---|
| 0 | [Green's functions and Jacobi inversion](papers/bsq_0_green_jacobi_inversion.pdf) | 45 | The Green's function is a differential on the curve, and its numerator solves the inversion problem. Proof of Unterkofler's conjecture of 1999. [Singular curves](papers/bsq_0_green_jacobi_inversion.pdf#page=37) and [theta sections for torsion-free sheaves](papers/bsq_0_green_jacobi_inversion.pdf#page=39) |
| 0R | [Real solutions](papers/bsq_0r_real_curves.pdf) | 25 | Conjectures of Bernatska and Skrypnyk, ovals of the curve |
| I | [Weyl theory and trace formulas](papers/bsq_1_weyl_trace.pdf) | 31 | Absolutely continuous spectrum ℝ for all bounded coefficients |
| II | [Floquet theory](papers/bsq_2_floquet_three_point.pdf) | 49 | Periodic and finite-gap coefficients, three-point eigenvalues |
| III | [Ergodic coefficients](papers/bsq_3_ergodic_density_of_states.pdf) | 26 | Lyapunov exponents, the protected channel, the density of states |
| IV | [Scattering](papers/bsq_4_scattering_embedded.pdf) | 50 | Embedded eigenvalues can be prescribed, and how many a given size allows. Bounds for wave operators, with sharp moments in order three, and their failure on constant and periodic backgrounds with three channels |
| V | [Recovery and nonuniqueness](papers/bsq_5_recovery_nonuniqueness.pdf) | 63 | [One-ray counterexamples](papers/bsq_5_recovery_nonuniqueness.pdf#page=55) and [exact recovery from two sampled rays](papers/bsq_5_recovery_nonuniqueness.pdf#page=60) |
| VI | [Ballistic transport](papers/bsq_6_ballistic_transport.pdf) | 33 | Second order, including [mean remainders at infinite gaps](papers/bsq_6_ballistic_transport.pdf#page=30) |
| VII | [Odd order](papers/bsq_7_odd_order.pdf) | 67 | The general theory: multiplicity, ergodic coefficients, transport |
| VIII | [One channel](papers/bsq_8_one_channel.pdf) | 21 | Localized states inside the absolutely continuous spectrum |
| IX | [Point spectra](papers/bsq_9_point_spectra.pdf) | 48 | Exactly which sets are point spectra for integrable coefficients |
| X | [Singular spectrum](papers/bsq_10_removing_singular_spectrum.pdf) | 21 | Its size and its removal |
| XI | [Prescribed multiplicity](papers/bsq_11_prescribed_multiplicity.pdf) | 15 | Prescribing where the multiplicity is one or three |
| XII | [Random cells](papers/bsq_12_cells_zero_energy.pdf) | 29 | The density of states near zero energy and [mixing processes with prescribed logarithmic exponent](papers/bsq_12_cells_zero_energy.pdf#page=18) |

Reading order: 0 and 0R; I to V for order three; VII, then X, XI, XII, VIII and IX for every odd order. VI and the lead paper stand alone.

**Decay and the shape of bands.** [Dispersive decay and the contact of a band with its tangent](papers/dispersion_1_band_contact.pdf) ([source](tex/dispersion_1_band_contact.tex), 37 pages) treats periodic operators of odd order. The long-time rate is |t|^(-1/M), where M is the greatest order of contact of an energy band with its tangent. All values of M are found in order three for spectral curves of genus at most five. Part IV gives the background on scattering.

**Shorter papers beside the series.** [Christoffel functions that do not converge](papers/christoffel_1_oscillation.pdf) ([source](tex/christoffel_1_oscillation.tex)) is a self-contained note. It gives an absolutely continuous measure for which nλₙ(x) diverges at every point of an interval, a question of Barry Simon. [Zeros and Christoffel functions](papers/christoffel_2_local.pdf) ([source](tex/christoffel_2_local.tex)) shows that convergence of the zeros is the only global condition needed for the theorem of Máté, Nevai and Totik on nλₙ(x), and decides what is needed at a single point. [Eigenvalue counts and Christoffel functions for canonical systems](papers/christoffel_3_systems.pdf) ([source](tex/christoffel_3_systems.tex)) gives the analogue for Dirac and Schrödinger operators with a bound on the mean absolute potential, which answers a question of Benjamin Eichinger. [Section 6](papers/christoffel_3_systems.pdf#page=7) gives a sharp interval count and an equivalence for limit point systems at arbitrary diverging scales. [Theorem 6.3](papers/christoffel_3_systems.pdf#page=9) classifies equality and gives the optimal leading coefficient √(n(n−1)(2n−1)/3) for deviations from alternating projections at each fixed count n. [Local decay at a cubic threshold](papers/scattering_1_threshold_rank.pdf) ([source](tex/scattering_1_threshold_rank.tex)) gives the exact ranks and cancellation conditions for two periodic tails. The all-orders proof is analytic. Numerical checks cover selected terms only. [Scattering II](papers/scattering_2_fourth_order.pdf) ([source](tex/scattering_2_fourth_order.tex)) characterizes conversion between absolute frequencies and the endpoint bounds for polynomial dispersions. Discrete operators: [one diagonal on a trigonal lattice](papers/discrete_1_trigonal_green.pdf), [finitely many return moments](papers/discrete_2_return_moments.pdf), [periodic band operators](papers/discrete_3_banded_return_germs.pdf). Recovery from one point: [the spectral curve](papers/recovery_1_spectral_curve.pdf), [five real edges](papers/recovery_2_finite_gap.pdf). Recovery on an interval from KdV onward [in arbitrary order](papers/recovery_3_continuous.pdf) ([source](tex/recovery_3_continuous.tex)). Periodic coefficients [with the free spectrum](papers/isospectral_1_free_operator.pdf). Two comments on work of Julia Bernatska, one with Taras Skrypnyk: [the function field](notes/bernatska-field.pdf), [reality conditions](notes/bernatska-skrypnyk-comment.pdf).

## Finding things

| Looking for | Go to |
|---|---|
| a result and its page | [notes/results.md](notes/results.md) |
| what a script tests | [notes/checks.md](notes/checks.md) |
| whether a result was reviewed, and by whom | [notes/review-ledger.md](notes/review-ledger.md) |
| what is new and what is known | [notes/literature.md](notes/literature.md), [notes/originality-audit.md](notes/originality-audit.md) |
| papers we want and papers we have | [notes/paper-requests.md](notes/paper-requests.md) |
| what to do next, and the last handoffs | [notes/next-directions.md](notes/next-directions.md) |
| questions still open | [notes/open-questions.md](notes/open-questions.md) |
| old theorem numbers | [notes/renumbering.md](notes/renumbering.md) |
| passages cut from the papers | [notes/draft-history.md](notes/draft-history.md) |
| what outside AI reports suggested | [notes/gemini-guidance.md](notes/gemini-guidance.md) |
| older logs | [handoffs](notes/archive-handoffs.md), [session notes](notes/history.md), [paper requests](notes/archive-paper-requests.md), [front page of 15 and 16 December](notes/readme-archive.md) |
| working rules for the AI models | [AGENTS.md](AGENTS.md), [shared rules](../AGENTS.md) |
| formal proofs of algebraic steps | [lean/README.md](lean/README.md) |

## Project folders

The layout is the same in every project of math-ai ([shared rules](../AGENTS.md#folder-layout)).

| Folder | Contents |
|---|---|
| [papers](papers/) | One PDF per paper |
| [tex](tex/) | The LaTeX sources, with the same names, and the two figures |
| [python](python/) | All check scripts and their modules, formerly in `checks/` and `spectral/checks/`, and `figures.py` |
| [lean](lean/) | Formal proofs of algebraic steps |
| [notes](notes/) | Results, reviews, handoffs and background |
| [share](share/) | Source and verification packages, formerly `supplements/` |
| `references/` | Papers by other authors, formerly `literature/`, on this Mac only and ignored by Git |
| [tools](tools/) | Session start, claims, ledger and builds |

## Building the PDFs

`sh tools/build_pdf.sh` builds every paper with LaTeX, or only those named after it. It lists overfull boxes and undefined references, and the list should be empty. On Windows without LaTeX use `pwsh -NoProfile -File tools\build_pdf.ps1 NAME`, which goes through HTML.

`python tools/portable_sources.py` packs the sources of selected papers into `share/`, and `python tools/verification_bundle.py` packs selected checks with a [guide](tools/verification.md).

## Checks

| Paper | Script | Scope | Time |
|---|---|---|---|
| [Christoffel I](papers/christoffel_1_oscillation.pdf) | [check_christoffel_oscillation.py](python/check_christoffel_oscillation.py) | Constants of the proofs, a two-stage example by a high-precision recurrence, growth at x = 1, gaps between zeros, the lower end against equilibrium densities for finitely many intervals; writes the figure with `--figure` | 15 s |
| [Christoffel III](papers/christoffel_3_systems.pdf) | [check_christoffel_dirac.py](python/check_christoffel_dirac.py) | Gram bounds, Weyl residues, alternating lengths and oscillatory Schrödinger potentials. [Lean estimates](lean/Boussinesq/ChristoffelBlocks.lean) | 0.6 s |
| [Varying lengths and unbounded measures](notes/christoffel-endpoints.md#19-removing-both-coefficient-bounds) | [check_christoffel_sparse.py](python/check_christoffel_sparse.py) | Rectangle bound, half turns, three changes of time, Hermite and Laguerre counts and diagonal kernels | 0.4 s |
| [Symmetric gap](notes/christoffel-gap.md), [unequal tails](notes/christoffel-gap-extension.md), [sharp counts](notes/christoffel-gap-real.md) and [literature](notes/christoffel-literature.md) | [check_christoffel_gap.py](python/check_christoffel_gap.py) | Parity, weighted zeros, two gaps, shifted Laguerre through degree 20000 and Christoffel III §6 (interval count, variable scales and stability constants for n = 2, 3, 5, 8), [Theorem 6.4 and Corollary 6.5](papers/christoffel_3_systems.pdf#page=11) on growing counts. Four cantilever profiles and three logarithmic scales. Use --figure to regenerate Figure 1. | 5.4 s |
| [Christoffel II](papers/christoffel_2_local.pdf) | [check_christoffel_local.py](python/check_christoffel_local.py) | Kernel bounds, jumps, zero density, canonical and Schrödinger systems, shifted trials, [continuum counts and circle kernels](notes/christoffel-endpoints.md#16-finite-interval-counts-in-the-continuum-theorem). [Lean checks of §15](lean/Boussinesq/ChristoffelSampling.lean) run separately. | 4 s |
| [Scattering I](papers/scattering_1_threshold_rank.pdf) | [check_threshold_rank.py](python/check_threshold_rank.py) | Density, ranks through five, moments and unequal resonant tails | 4.6 s |
| [Scattering I](papers/scattering_1_threshold_rank.pdf) | [check_two_edges.py](python/check_two_edges.py) | Two regular terms from both edges against time evolution | 5.4 s |
| [IV.6.2](papers/bsq_4_scattering_embedded.pdf#page=45) | [check_mixed_phases.py](python/check_mixed_phases.py) | Endpoint phase derivatives and Jacobians, exact | 0.6 s |
| [IV.6.3](papers/bsq_4_scattering_embedded.pdf#page=47) | [check_periodic_conversion.py](python/check_periodic_conversion.py) | Bloch flux, reflection and packet growth for four p values | 2.4 s |
| [IV.5.3](papers/bsq_4_scattering_embedded.pdf#page=38) | [check_decaying_waves.py](python/check_decaying_waves.py) | Bounded waves for algebraic tails, with a resonance and with an eigenvalue | 11 s |
| [IV.5.3](papers/bsq_4_scattering_embedded.pdf#page=38) | [check_local_cancellation.py](python/check_local_cancellation.py) | One-sided limits of the energy density against the zero-energy Wronskian | 1.4 s |
| [IV.5.4](papers/bsq_4_scattering_embedded.pdf#page=40) | [check_delayed_packets.py](python/check_delayed_packets.py) | Cutoff defect on exponential tails and two directions of eigenvalue variation | 1.8 s |
| [IV.5.5](papers/bsq_4_scattering_embedded.pdf#page=42) | [check_moment_sharpness.py](python/check_moment_sharpness.py) | Separated bumps, limiting transmission, phase curvature and packet growth | 13.6 s |
| [Dispersion 2.2](papers/dispersion_1_band_contact.pdf#page=4) | [check_flat_dispersion.py](python/check_flat_dispersion.py) | Slower decay on a periodic background: exact band expansion, fifth-order phase, monodromy and packet rates | 4.5 s |
| [Dispersion 2.3](papers/dispersion_1_band_contact.pdf#page=5) | [check_cubic_sign.py](python/check_cubic_sign.py) | Central band against the positive formula, including the critical case | 0.9 s |
| [Dispersion 2.1](papers/dispersion_1_band_contact.pdf#page=2) | [check_periodic_decay.py](python/check_periodic_decay.py) | High Bloch waves, curvature, zone boundaries and free packets in orders 3, 5 and 7 | 0.4 s |
| [Dispersion 3.1](papers/dispersion_1_band_contact.pdf#page=8) | [check_arbitrary_flatness.py](python/check_arbitrary_flatness.py) | Bands with prescribed contact: averaged momentum, two cosine examples, packet rate | 13 s |
| [Dispersion 3.1](papers/dispersion_1_band_contact.pdf#page=8) | [check_contact_jets.py](python/check_contact_jets.py) | Rational weights giving both signs of the final derivative for contact orders 3 to 10 | 1.8 s |
| [Dispersion 3.2](papers/dispersion_1_band_contact.pdf#page=10) | [check_uniform_dispersion.py](python/check_uniform_dispersion.py) | Shifted multipliers, flux and phase cancellation across 10,000 cells in orders 3, 5 and 7 | 1.8 s |
| [Dispersion 3.3](papers/dispersion_1_band_contact.pdf#page=13) | [check_contact_size.py](python/check_contact_size.py) | Modified jets against Fourier slopes and the multiplicity of tangent determinant zeros | 0.7 s |
| [Dispersion 4.1](papers/dispersion_1_band_contact.pdf#page=15) | [check_contact_genus.py](python/check_contact_genus.py) | Exact genus-one Wronskian, elliptic energies and velocities against Fourier matrices | 4.5 s |
| [contact five in genus four](notes/genus-four-contact.md) | [check_genus_four_contact.py](python/check_genus_four_contact.py) | Quintic limit, five closed double points, discriminant winding and two-pole scan | 42 s |
| [contact five in genus four](notes/genus-four-contact.md) | [check_contact_branching.py](python/check_contact_branching.py) | Exact Jacobian and splitting of eight branch values at two scales | 0.8 s |
| [Dispersion 2.4](papers/dispersion_1_band_contact.pdf#page=6) | [check_global_contact.py](python/check_global_contact.py) | Curvature across three momentum scales, eigenvector derivatives and monodromy for the tuned and detuned families | 1.5 s |
| [Dispersion 4.2](papers/dispersion_1_band_contact.pdf#page=16) | [check_quartic_contact.py](python/check_quartic_contact.py) | Exact tuning, curvature and branch values, four complex mode pairs and monodromy in genus two | 2.2 s |
| [contact folding](notes/contact-folding.md) | [check_contact_folding.py](python/check_contact_folding.py) | Odd period multiples, exact discriminants and opening zero to four crossings in a finite Fourier section | 1.3 s |
| [interval counts at contact four](notes/quartic-intervals.md) | [check_quartic_intervals.py](python/check_quartic_intervals.py) | Crossing signs and discriminants, interval counts through genus 50 and channel counts by monodromy | 1.8 s |
| [Dispersion 4.3, 5.1](papers/dispersion_1_band_contact.pdf#page=17) | [check_two_pole_certificate.py](python/check_two_pole_certificate.py) | Independent binomial bound, symmetry and the 526 positive coefficients in a rational polynomial ring | 0.6 s |
| [Dispersion 5.1](papers/dispersion_1_band_contact.pdf#page=17) | [check_two_pole_contact.py](python/check_two_pole_contact.py) | Rectangular pairs, velocity, curvature, pole signs, sextic and four Fourier comparisons | 9 s |
| [Dispersion 5.3](papers/dispersion_1_band_contact.pdf#page=21) | [check_rhombic_jets.py](python/check_rhombic_jets.py) | Taylor coefficients at the second infinity and a contraction with rigorous bounds on the series tails | 0.5 s |
| [Dispersion 5.3](papers/dispersion_1_band_contact.pdf#page=21) | [check_rhombic_contact.py](python/check_rhombic_contact.py) | Sextic test by interval arithmetic and a numerical comparison with the differential operator | 3 s |
| [Dispersion 5.2, 5.4, 5.5](papers/dispersion_1_band_contact.pdf#page=19) | [check_maximal_contact.py](python/check_maximal_contact.py) | Real period, Taylor elimination, both crossing derivatives and the curvature polynomial | 0.9 s |
| [Dispersion 5.6–7](papers/dispersion_1_band_contact.pdf#page=22) | [check_seventh_profile.py](python/check_seventh_profile.py) | Contours, grids, Fourier windows, ninth coefficient and a moving ray at contact seven | 3 s |
| [Dispersion 6.1](papers/dispersion_1_band_contact.pdf#page=25) | [check_real_curve_decay.py](python/check_real_curve_decay.py) | Resolvent jump in odd orders, real Lamé divisor, fold and equal velocities | 0.6 s |
| [Dispersion 6.3](papers/dispersion_1_band_contact.pdf#page=27) | [check_genus_four_maximal.py](python/check_genus_four_maximal.py) | Interval certificate for contact eleven, separation, global velocity and period ratio | 14 s |
| [Dispersion 6.3](papers/dispersion_1_band_contact.pdf#page=27) | [check_genus_four_operator.py](python/check_genus_four_operator.py) | Divisor reconstruction against Weyl solutions, monodromy and Fourier eigenvalues | 3 s |
| [Dispersion 6.2](papers/dispersion_1_band_contact.pdf#page=27) | [check_contact_ovals.py](python/check_contact_ovals.py) | Parity with and without the pole condition, polynomial and elliptic cases | 0.4 s |
| [Dispersion 7.1, 7.3](papers/dispersion_1_band_contact.pdf#page=29) | [check_contact_unfolding.py](python/check_contact_unfolding.py) | Genus-two elliptic reduction, exact determinants, period variation and splitting | 3.4 s |
| [Dispersion 7.2–3](papers/dispersion_1_band_contact.pdf#page=31) | [check_genus_four_unfolding.py](python/check_genus_four_unfolding.py) | Genus-four interval determinants, moving branch points and sixfold root | 6.9 s |
| [Genus-three period test](notes/review-391.md) | [check_gap_sensitivity.py](python/check_gap_sensitivity.py) | Joint root solve, contour periods, windings and velocity jets (numerical) | 1.3 s |
| [Dispersion 7.4](papers/dispersion_1_band_contact.pdf#page=33) | [check_gap_transfer.py](python/check_gap_transfer.py) | Slit law against elliptic curves, genus-three curves of contact seven and their genus-two limit, equal periods, nondegeneracy in the flat model to genus eight (numerical) | 60 s |
| [Dispersion 7.5](papers/dispersion_1_band_contact.pdf#page=35) | [check_slit_periods.py](python/check_slit_periods.py) | Green period jump and rank for one symmetric pair and two independent slits | 0.6 s |
| [II.4.6](papers/bsq_2_floquet_three_point.pdf#page=26) | [check_rhombic_bands.py](python/check_rhombic_bands.py) | Rhombic lattices: identities for the signs of the zeros, 24,000 random invariants, multipliers of the differential equation at both sides of every endpoint for twelve pairs | 3 s |
| [Maximal contact](notes/even-genus-contact.md) | [check_even_genus_contact.py](python/check_even_genus_contact.py) | Maximal contact from three glued half planes: count of gluings, variational solver for the periods, tests against the curves of genus two and four, fixed directions for genus 2, 4, 6, 8 (numerical) | 20 s |
| [Contact six](notes/contact-six.md) | [check_contact_six.py](python/check_contact_six.py) | Contact six in genus two: count of gluings with a free segment, flat model, algebraic curves with 30 digits, agreement of the two (numerical) | 19 s |
| [II.4.6](papers/bsq_2_floquet_three_point.pdf#page=26) | [check_rhombic_transition.py](python/check_rhombic_transition.py) | Double root, direction of collapse and the exceptional case κ = g₂ = 0 | 0.3 s |
| [Note](notes/cnoidal-dispersion.md) | [check_cnoidal_dispersion.py](python/check_cnoidal_dispersion.py) | KdV linearized at a cnoidal wave: exact identity and discriminant, simplicity and curvature from Fourier matrices | 11 s |
| [Cnoidal waves](notes/review-372.md) | [check_cnoidal_variance.py](python/check_cnoidal_variance.py) | Exact variance and speed gap identities, quadrature for five nonconstant waves and the constant limit | 1.5 s |
| [Note](notes/coercive-energies.md) | [check_coercive_energies.py](python/check_coercive_energies.py) | Quadratic parts of the conserved quantities H_M of L_n: exact residues, L^(1/n) by symbol calculus, signs for n ≤ 12, conservation for n = 3, 4, 5, size of the remainder, averaged determinant for n = 3, 5, 7 | 4 s |
| [Note](notes/determinant-obstruction.md) | [check_determinant_obstruction.py](python/check_determinant_obstruction.py) | Signed moments of log determinant Hessians, complex spectral parameters and two-dimensional quadrature | 1.9 s |
| [Scattering II](papers/scattering_2_fourth_order.pdf) | [check_fourth_conversion.py](python/check_fourth_conversion.py) | Four and six real frequencies, transfer, flux and transparent cells | 1.4 s |
| [IV.5.2](papers/bsq_4_scattering_embedded.pdf#page=36) | [check_wave_bounds.py](python/check_wave_bounds.py) | Free spectral cutoffs and cancellation at zero energy | 0.6 s |
| [V.5.10](papers/bsq_5_recovery_nonuniqueness.pdf#page=60) | [check_two_ray_depth.py](python/check_two_ray_depth.py) | Opposite endpoint estimates on free and smooth dyadic layers | 1.7 s |
| [Recovery III](papers/recovery_3_continuous.pdf) | [check_noisy_lower.py](python/check_noisy_lower.py) | Optimal exponent, oscillatory shifts, orders 2–10 | 0.3 s |
| [Recovery III](papers/recovery_3_continuous.pdf) | [check_sign_gaps.py](python/check_sign_gaps.py) | Sign products across gaps, root sums and four-cell integral equations | 0.3 s |
| [Recovery III](papers/recovery_3_continuous.pdf) | [check_continuous_parity.py](python/check_continuous_parity.py) | KdV, orders 2–16, fourth-order boundary problem, offset cost, skew square and sampling nodes | 0.7 s |

The [Julia transfer library and timings](notes/julia-transfer.md) cover 58 checks. Run `python tools/run_checks.py --julia` for all of them. They took 622 seconds in total on 31 December, compared with 7423 seconds in Python, with other work running during both. Julia needs only its standard library. The default Python path and Julia path keep separate pass records.

Every formula in the papers is tested by a script in `python/`, or [notes/checks.md](notes/checks.md) says that it is not. The tests support the proofs and do not replace them.

```
uv sync                                       # Python environment with the locked versions
uv run python tools/run_checks.py --skip-slow # all but the slowest scripts
uv run python tools/run_checks.py hull strip  # scripts whose names contain these words
uv run python tools/run_checks.py --stale     # scripts changed since they last passed
cd python && uv run python lax3.py   # one script, from its own folder
```

If the folder is synchronized by iCloud, first set `export UV_PROJECT_ENVIRONMENT=.venv.nosync`. `pyproject.toml` and `uv.lock` are one folder up and serve every project in math-ai. `uv sync` removes packages the lock file does not list, so add packages with `uv add`.

## Tools

| Tool | What it does |
|---|---|
| `tools/session_start.py` | state of the repository, claims, last handoff, stale checks. Run it first |
| `tools/claim.py` | tells the other model which files are being edited |
| `tools/ledger.py` | keeps the review ledger in step with the papers (`--update`, `--coverage`, `--diff LABEL`) |
| `tools/deps.py` | what a result uses and what uses it |
| `tools/page_links.py` | corrects page numbers in links to the papers after a build |
| [research-kit](../research-kit/README.md) | theorem search, Lean checker, text from PostScript, Sage and Julia, shared with other projects ([what moved](notes/shared-tools.md)) |
| `tools/tex2html.py`, `tools/page_shots.py` | HTML versions, page images on Windows |

Papers by other authors are kept in `references/` on the main Mac and are not in the repository.
