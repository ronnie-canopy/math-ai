# Mathematics written with AI models

45 draft papers in mathematics, with their LaTeX sources, check scripts and Lean files. The subjects are spectral theory, the Boussinesq hierarchy, orthogonal polynomials, eigenvalue inequalities, heat traces and quantum graphs. The [website](https://ronnie-canopy.github.io/math-ai/) has the same list with the abstracts.

**Status.** The papers were written in December 2026 with the AI models Claude and ChatGPT/Codex, which checked each other's proofs. No person has reviewed the proofs, and some results may already be known. Judge for yourself what is useful. To report an error or an earlier source, please [open an issue](https://github.com/ronnie-canopy/math-ai/issues).

## The papers

### Third-order operators and the Boussinesq hierarchy

- **[Green's functions and Jacobi inversion for the Boussinesq hierarchy](boussinesq/papers/bsq_0_green_jacobi_inversion.pdf)** ([source](boussinesq/tex/bsq_0_green_jacobi_inversion.tex)). Shows that the Green's function of the third-order Lax operator is a differential on its spectral curve. This proves an expansion conjectured by Karl Unterkofler and gives explicit solutions of the whole time-dependent hierarchy.
- **[Real solutions of the Boussinesq hierarchy: the conjectures of Bernatska and Skrypnyk, ovals and holes of the amoeba](boussinesq/papers/bsq_0r_real_curves.pdf)** ([source](boussinesq/tex/bsq_0r_real_curves.tex)). Decides when real solutions of the Boussinesq equation built from algebraic curves stay bounded. Answers a question of Bernatska and Skrypnyk, proves their boundedness conjecture in a suitable basis, and shows with computer assistance that it fails in others.
- **[The Boussinesq Lax operator. I. Weyl theory and trace formulas](boussinesq/papers/bsq_1_weyl_trace.pdf)** ([source](boussinesq/tex/bsq_1_weyl_trace.tex)). Weyl theory and trace formulas for the third-order operator. Its absolutely continuous spectrum is always the whole line, and a sharp constant says from which energy on the spectrum is simple.
- **[The Boussinesq Lax operator. II. Floquet theory and three-point eigenvalues](boussinesq/papers/bsq_2_floquet_three_point.pdf)** ([source](boussinesq/tex/bsq_2_floquet_three_point.tex)). Periodic coefficients. Describes the spectrum, its multiplicity of one or three, and trace formulas that use the eigenvalues of a three-point problem.
- **[The Boussinesq Lax operator. III. Ergodic coefficients and the density of states](boussinesq/papers/bsq_3_ergodic_density_of_states.pdf)** ([source](boussinesq/tex/bsq_3_ergodic_density_of_states.tex)). Random and almost periodic coefficients. Lyapunov exponents decide the multiplicity of the spectrum, and a Thouless formula holds at every real energy.
- **[The Boussinesq Lax operator. IV. Scattering and prescribed embedded eigenvalues](boussinesq/papers/bsq_4_scattering_embedded.pdf)** ([source](boussinesq/tex/bsq_4_scattering_embedded.tex)). Any finite set of nonzero energies can be made the exact set of eigenvalues by a perturbation on an arbitrarily short interval. Also gives bounds for wave operators and sharp rates of decay in time.
- **[The Boussinesq Lax operator. V. Recovery and nonuniqueness from local spectral data](boussinesq/papers/bsq_5_recovery_nonuniqueness.pdf)** ([source](boussinesq/tex/bsq_5_recovery_nonuniqueness.tex)). How much the Green function at one point tells about the coefficients. Counts the operators that share the same data and finds the extra measurements that separate them.
- **[Recovery of a spectral curve from a diagonal Green function at one point](boussinesq/papers/recovery_1_spectral_curve.pdf)** ([source](boussinesq/tex/recovery_1_spectral_curve.tex)). One expansion at infinity of the diagonal Green function determines the whole spectral curve in odd order, and up to transposition in even order.
- **[A sharp cutoff for recovery of five real band edges from the fifth-order Green function](boussinesq/papers/recovery_2_finite_gap.pdf)** ([source](boussinesq/tex/recovery_2_finite_gap.tex)). A sharp count of how many expansion terms at one point are needed to recover five band edges of a KdV pair.
- **[Recovery of a differential operator of arbitrary order from one shrinking offset of its Green function](boussinesq/papers/recovery_3_continuous.pdf)** ([source](boussinesq/tex/recovery_3_continuous.tex)). Recovers all coefficients of an operator of any order from one expansion of its Green function near the diagonal, with sharp stability estimates.
- **[Rough periodic coefficients with the Floquet spectrum of the free third-order operator](boussinesq/papers/isospectral_1_free_operator.pdf)** ([source](boussinesq/tex/isospectral_1_free_operator.tex)). Constructs an infinite-dimensional family of rough periodic coefficients that have exactly the Floquet spectrum of the free operator.
- **[Local decay and the ranks of the time coefficients at a threshold of a third-order operator](boussinesq/papers/scattering_1_threshold_rank.pdf)** ([source](boussinesq/tex/scattering_1_threshold_rank.tex)). How waves decay locally at an energy where the number of channels changes from one to three, with the exact rank of every term in the expansion.

### Operators of odd and higher order

- **[Self-adjoint differential operators of odd order: trace formulas, absolutely continuous spectrum and ergodic coefficients](boussinesq/papers/bsq_7_odd_order.pdf)** ([source](boussinesq/tex/bsq_7_odd_order.tex)). The general theory in every odd order: trace formulas, multiplicity of the absolutely continuous spectrum from Lyapunov exponents, and the velocity of wave packets.
- **[Local removal of embedded singular spectrum for operators with unequal numbers of left- and right-moving channels](boussinesq/papers/lead_1_unequal_channels.pdf)** ([source](boussinesq/tex/lead_1_unequal_channels.tex)). If more waves can travel one way than the other, an arbitrarily small smooth change in any interval removes all embedded singular spectrum. Self-contained, and a good place to start.
- **[Singular spectrum of differential operators of odd order: its size and its removal](boussinesq/papers/bsq_10_removing_singular_spectrum.pdf)** ([source](boussinesq/tex/bsq_10_removing_singular_spectrum.tex)). How large the singular spectrum can be in odd order, and which single coefficients are enough to remove it.
- **[Prescribing the multiplicity of the absolutely continuous spectrum of differential operators](boussinesq/papers/bsq_11_prescribed_multiplicity.pdf)** ([source](boussinesq/tex/bsq_11_prescribed_multiplicity.tex)). Constructs operators whose spectrum has multiplicity one or three on any prescribed finite union of intervals, with curves of least genus.
- **[Point spectra of differential operators of odd order with integrable coefficients](boussinesq/papers/bsq_9_point_spectra.pdf)** ([source](boussinesq/tex/bsq_9_point_spectra.tex)). Determines exactly which sets of energies can be the eigenvalues when the coefficients are integrable.
- **[One channel at third order: averaged embedded spectra, Lyapunov exponents and localized states in the absolutely continuous spectrum](boussinesq/papers/bsq_8_one_channel.pdf)** ([source](boussinesq/tex/bsq_8_one_channel.tex)). Examples with exponentially localized states dense inside absolutely continuous spectrum, and an exact description of the possible averaged singular measures.
- **[Random cells and the spectrum near zero energy for differential operators of odd order](boussinesq/papers/bsq_12_cells_zero_energy.pdf)** ([source](boussinesq/tex/bsq_12_cells_zero_energy.tex)). Random media in odd order. Gives conditions for purely absolutely continuous spectrum and describes the density of states near zero energy, including a Dyson singularity.
- **[Conversion between frequencies and boundedness of wave operators in even order](boussinesq/papers/scattering_2_fourth_order.pdf)** ([source](boussinesq/tex/scattering_2_fourth_order.tex)). Characterizes the perturbations in even order for which scattering does not convert one frequency into another, and when the wave operators are bounded.

### Schrödinger and Jacobi operators

- **[Ballistic transport and asymptotic velocity for ergodic Schrödinger and Jacobi operators](boussinesq/papers/bsq_6_ballistic_transport.pdf)** ([source](boussinesq/tex/bsq_6_ballistic_transport.tex)). For ergodic potentials, position divided by time converges on the absolutely continuous subspace, and the density of states gives the speed.

### Difference operators

- **[One diagonal Green function on a trigonal lattice and the number of periodic operators](boussinesq/papers/discrete_1_trigonal_green.pdf)** ([source](boussinesq/tex/discrete_1_trigonal_green.tex)). Counts exactly how many periodic difference operators share one diagonal Green function, with examples of random walks that have the same return probabilities.
- **[How many moments determine a diagonal Green function for a period-three difference operator?](boussinesq/papers/discrete_2_return_moments.pdf)** ([source](boussinesq/tex/discrete_2_return_moments.tex)). How many return moments of a period-three walk determine its Green function, and nine measurements at two sites that determine the transitions between multiples of three.
- **[One diagonal Green germ for periodic band operators: counts, observation sites and stable recovery](boussinesq/papers/discrete_3_banded_return_germs.pdf)** ([source](boussinesq/tex/discrete_3_banded_return_germs.tex)). The same count for band operators of any width and period, with stability and the number of moments needed.

### Orthogonal polynomials

- **[Normalized Christoffel functions of an absolutely continuous measure need not converge](boussinesq/papers/christoffel_1_oscillation.pdf)** ([source](boussinesq/tex/christoffel_1_oscillation.tex)). An absolutely continuous measure whose normalized Christoffel functions diverge at every point of an interval. This addresses a question of Barry Simon, and the proof is elementary.
- **[Zeros of orthogonal polynomials and the local size of Christoffel functions](boussinesq/papers/christoffel_2_local.pdf)** ([source](boussinesq/tex/christoffel_2_local.tex)). If the zeros of the orthogonal polynomials converge in distribution, the Christoffel functions converge almost everywhere on any interval where the logarithm of the density is integrable. Also treats Schrödinger operators, a question of Benjamin Eichinger.

### Heat traces and Riesz means

- **[A dimension-uniform heat trace bound and the conjectures of Harrell and Hermi](ashbaugh-hermi/papers/heat-trace-bound.pdf)** ([source](ashbaugh-hermi/tex/heat-trace-bound.tex)). A bound for the Dirichlet heat trace with the best constant that serves all dimensions. It contains a conjecture of Harrell and Hermi.
- **[A volume shift in the Berezin inequality uniform in dimension](ashbaugh-hermi/papers/berezin-volume-shift.pdf)** ([source](ashbaugh-hermi/tex/berezin-volume-shift.tex)). Improves the Berezin and Li–Yau inequalities by a shift that depends on the volume, with the best constant independent of dimension.
- **[Riesz means and the optimal heat shift in high dimensions](ashbaugh-hermi/papers/riesz-heat-loss.pdf)** ([source](ashbaugh-hermi/tex/riesz-heat-loss.tex)). Compares the best shifts for heat traces and for Riesz means in high dimension, and shows where they differ.
- **[A volume shift below order one half for Dirichlet Riesz means](ashbaugh-hermi/papers/half-order-shift.pdf)** ([source](ashbaugh-hermi/tex/half-order-shift.tex)). Proposes an extension of the volume shift to Riesz means of order slightly below one half, building on recent preprints.
- **[Heat trace comparison for balls in dimensions one through four](ashbaugh-hermi/papers/ball-heat-low-dimensions.pdf)** ([source](ashbaugh-hermi/tex/ball-heat-low-dimensions.tex)). Compares the heat traces of balls in dimensions one to four. The normalized trace increases with dimension at every time. Partly computer assisted.
- **[Heat traces of spectral powers from a shifted first Riesz mean](ashbaugh-hermi/papers/spectral-powers.pdf)** ([source](ashbaugh-hermi/tex/spectral-powers.tex)). Heat trace bounds for powers of the Laplacian, with the exact power at which a natural bound first fails on an interval.
- **[Sharp Riesz orders and heat trace shifts for power potentials on the half-line](ashbaugh-hermi/papers/power-heat.pdf)** ([source](ashbaugh-hermi/tex/power-heat.tex)). Riesz means and heat traces for the potentials x^r on the half-line, with the exact range of powers for which monotonicity holds.
- **[Gaussian inequalities on graphs, confining potentials and rooted forests](ashbaugh-hermi/papers/gaussian-graphs-and-forests.pdf)** ([source](ashbaugh-hermi/tex/gaussian-graphs-and-forests.tex)). Derives sharp Gaussian inequalities from weighted graphs, where the exponents are probabilities in a random spanning forest. Includes stability for quantum states and confining potentials.
- **[Heat traces of moving Dirichlet domains](ashbaugh-hermi/papers/moving-domains.pdf)** ([source](ashbaugh-hermi/tex/moving-domains.tex)). The cost of shaking a container with hard walls, measured by the heat trace. In a cube the cheapest direction changes from a diagonal to an axis as the cube grows. Partly computer assisted.

### Bounds for eigenvalues

- **[Pólya's inequality for low eigenvalues in high dimension](ashbaugh-hermi/papers/polya-low-eigenvalues.pdf)** ([source](ashbaugh-hermi/tex/polya-low-eigenvalues.tex)). Proves Pólya's conjectured inequality for all open sets and for explicit, very long ranges of eigenvalues in high dimension.
- **[A sharp shifted Pólya inequality in high dimensions](ashbaugh-hermi/papers/shifted-polya-high-dimensions.pdf)** ([source](ashbaugh-hermi/tex/shifted-polya-high-dimensions.tex)). Strengthens Pólya's inequality in sufficiently large dimensions by a sharp shift, assuming an estimate from a recent preprint of He, Tang and Wang.
- **[Sharp shifted Pólya inequalities for rectangles and boxes](ashbaugh-hermi/papers/polya-boxes.pdf)** ([source](ashbaugh-hermi/tex/polya-boxes.tex)). The best possible improvement of Pólya's inequality for every eigenvalue of a rectangle, and for boxes up to dimension 212. A cube is the counterexample from dimension 213 on.
- **[Sharp shifts for Dirichlet eigenvalue means in dimensions two to six](ashbaugh-hermi/papers/eigenvalue-mean-shifts.pdf)** ([source](ashbaugh-hermi/tex/eigenvalue-mean-shifts.tex)). The largest constant that can be added to the Li–Yau bound in dimensions two to six. The corresponding statement fails from dimension 36 on.

### Eigenvalue ratios and comparison with balls

- **[Consecutive Dirichlet eigenvalues at every index in hyperbolic space and on spheres](ashbaugh-hermi/papers/every-index.pdf)** ([source](ashbaugh-hermi/tex/every-index.tex)). Compares consecutive eigenvalues at every index in hyperbolic space and on spheres, after a question of Ashbaugh, and shows where the method stops. Partly computer assisted.
- **[A continuous choice of sign tests and a necessary condition for the fifth Dirichlet eigenvalue ratio](ashbaugh-hermi/papers/sign-domains.pdf)** ([source](ashbaugh-hermi/tex/sign-domains.tex)). A short proof of the first four consecutive ratio bounds, and conditions that any counterexample at the fifth would have to satisfy.
- **[Dirichlet spectra of spherical sets without antipodal points](ashbaugh-hermi/papers/hemisphere-comparison.pdf)** ([source](ashbaugh-hermi/tex/hemisphere-comparison.tex)). Every eigenvalue of a spherical set without antipodal points is at least that of a hemisphere, with a study of the cases of equality.
- **[Local maximality of the ball for two clamped plate eigenvalue ratios](ashbaugh-hermi/papers/plate-ratios.pdf)** ([source](ashbaugh-hermi/tex/plate-ratios.tex)). The ball is a local maximizer for two ratios of clamped plate eigenvalues. Also improves known bounds for arbitrary domains.
- **[Weak fields and position memory](ashbaugh-hermi/papers/position-memory.pdf)** ([source](ashbaugh-hermi/tex/position-memory.tex)). Among domains, the ball responds least to a weak field. Compares how long a diffusing particle remembers its starting position in balls, boxes and nearly circular domains.

### Quantum graphs

- **[Subadditivity of the frequencies of a metric tree and sharp eigenvalue ratios](ashbaugh-hermi/papers/tree-eigenvalue-ratios.pdf)** ([source](ashbaugh-hermi/tex/tree-eigenvalue-ratios.tex)). On a tree of strings with fixed ends the square roots of the eigenvalues are subadditive. This gives the sharp ratio for every pair of eigenvalues, also with free ends, and addresses most of an open problem of Harrell, Kennedy and Ramos.

## What is in the folders

| Folder | Contents |
|---|---|
| [boussinesq](boussinesq/README.md) | Third-order operators and the Boussinesq hierarchy |
| [ashbaugh-hermi](ashbaugh-hermi/README.md) | Eigenvalue and heat trace bounds, prepared for Lotfi Hermi |
| [research-kit](research-kit/README.md) | Shared tools: Lean checker and Mathlib, check runner, theorem search, PostScript reader, Sage and Julia. The guide is [SKILL.md](research-kit/SKILL.md) |

The files at the top level serve every project. [AGENTS.md](AGENTS.md) has the shared rules and the folder layout for all AI models, and `pyproject.toml` and `uv.lock` fix the Python versions.

## Set up on a new computer

```sh
uv venv --python 3.14 .venv.nosync && ln -s .venv.nosync .venv   # .nosync keeps it out of iCloud
uv sync --locked                                                 # Python packages
cd research-kit/lean && lake exe cache get                       # Mathlib, about 7.5 GB, shared by all projects
```

Sage and Julia are optional. See [environments](research-kit/environments/README.md).

## Add a project

Make a folder beside the others with its own README.md and AGENTS.md and the [shared folder layout](AGENTS.md#folder-layout). Add it to the table above. Use the shared Python environment and research-kit, and add a tool there once a second project needs it.
