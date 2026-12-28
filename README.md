# Third-order operators and the Boussinesq hierarchy

Papers by Ronnie Dickson, written with the AI models Claude and ChatGPT/Codex in December 2026. They continue two papers of 1999 with Fritz Gesztesy and Karl Unterkofler (Math. Nachr. 198, 51–108; Rev. Math. Phys. 11, 823–879, [arXiv:solv-int/9809004](https://arxiv.org/abs/solv-int/9809004)). The aim is a spectral theory for third-order operators, and for operators of every odd order, that matches what is known for Schrödinger operators and the KdV equation.

The repository is private and nothing has been posted. The two models have reviewed each other's proofs. No outside expert has checked them yet, and priority is open for most results.

## Where to start

1. **[Removal of embedded singular spectrum](lead_1_unequal_channels.pdf)** (12 pages). One theorem, complete proof, no other paper needed. If more waves can travel one way than the other, a small smooth change in any interval removes all singular spectrum.
2. **[Ballistic transport](bsq_6_ballistic_transport.pdf)** (33 pages). Schrödinger and Jacobi operators only. Position divided by time converges, with an explicit velocity, and for large classes at every phase.
3. **[The curve and the Green's function](bsq_0_green_jacobi_inversion.pdf)** (45 pages). The algebraic side, closest to the papers of 1999.

## The papers

`H` is the self-adjoint operator i(∂³ + q₁∂ + ½q₁′) − p, or its analogue in odd order.

| | Paper | Pages | Subject |
|---|---|---|---|
| 0 | [Green's functions and Jacobi inversion](bsq_0_green_jacobi_inversion.pdf) | 45 | The Green's function is a differential on the curve, and its numerator solves the inversion problem. Proof of Unterkofler's conjecture of 1999. [Singular curves](bsq_0_green_jacobi_inversion.pdf#page=37) and [theta sections for torsion-free sheaves](bsq_0_green_jacobi_inversion.pdf#page=39) |
| 0R | [Real solutions](bsq_0r_real_curves.pdf) | 25 | Conjectures of Bernatska and Skrypnyk, ovals of the curve |
| I | [Weyl theory and trace formulas](bsq_1_weyl_trace.pdf) | 31 | Absolutely continuous spectrum ℝ for all bounded coefficients |
| II | [Floquet theory](bsq_2_floquet_three_point.pdf) | 43 | Periodic and finite-gap coefficients, three-point eigenvalues |
| III | [Ergodic coefficients](bsq_3_ergodic_density_of_states.pdf) | 26 | Lyapunov exponents, the protected channel, the density of states |
| IV | [Scattering](bsq_4_scattering_embedded.pdf) | 35 | Embedded eigenvalues can be prescribed, and how many a given size allows |
| V | [Recovery and nonuniqueness](bsq_5_recovery_nonuniqueness.pdf) | 64 | [One-ray counterexamples](bsq_5_recovery_nonuniqueness.pdf#page=55) and [two-ray recovery under one-sided continuation](bsq_5_recovery_nonuniqueness.pdf#page=60) |
| VI | [Ballistic transport](bsq_6_ballistic_transport.pdf) | 33 | Second order, including [mean remainders at infinite gaps](bsq_6_ballistic_transport.pdf#page=30) |
| VII | [Odd order](bsq_7_odd_order.pdf) | 67 | The general theory: multiplicity, ergodic coefficients, transport |
| VIII | [One channel](bsq_8_one_channel.pdf) | 21 | Localized states inside the absolutely continuous spectrum |
| IX | [Point spectra](bsq_9_point_spectra.pdf) | 48 | Exactly which sets are point spectra for integrable coefficients |
| X | [Singular spectrum](bsq_10_removing_singular_spectrum.pdf) | 21 | Its size and its removal |
| XI | [Prescribed multiplicity](bsq_11_prescribed_multiplicity.pdf) | 15 | Prescribing where the multiplicity is one or three |
| XII | [Random cells](bsq_12_cells_zero_energy.pdf) | 29 | The density of states near zero energy and [mixing processes with prescribed logarithmic exponent](bsq_12_cells_zero_energy.pdf#page=18) |

Reading order: 0 and 0R; I to V for order three; VII, then X, XI, XII, VIII and IX for every odd order. VI and the lead paper stand alone.

**Shorter papers beside the series.** Discrete operators: [one diagonal on a trigonal lattice](discrete_1_trigonal_green.pdf), [finitely many return moments](discrete_2_return_moments.pdf), [periodic band operators](discrete_3_banded_return_germs.pdf). Recovery from one point: [the spectral curve](recovery_1_spectral_curve.pdf), [five real edges](recovery_2_finite_gap.pdf). Recovery on an interval from KdV onward [in arbitrary order](recovery_3_continuous.pdf) ([source](recovery_3_continuous.tex)). Periodic coefficients [with the free spectrum](isospectral_1_free_operator.pdf). Two comments on work of Julia Bernatska, one with Taras Skrypnyk: [the function field](notes/bernatska-field.pdf), [reality conditions](notes/bernatska-skrypnyk-comment.pdf).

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
| working rules for the AI models | [CLAUDE.md](CLAUDE.md), [AGENTS.md](AGENTS.md) |
| formal proofs of algebraic steps | [lean/README.md](lean/README.md) |

## Building the PDFs

`sh tools/build_pdf.sh` builds every paper with LaTeX, or only those named after it. It lists overfull boxes and undefined references, and the list should be empty. On Windows without LaTeX use `pwsh -NoProfile -File tools\build_pdf.ps1 NAME`, which goes through HTML.

`python tools/portable_sources.py` packs the sources of selected papers into `supplements/`, and `python tools/verification_bundle.py` packs selected checks with a [guide](tools/verification.md).

## Checks

| Paper | Script | Scope | Time |
|---|---|---|---|
| [Recovery III](recovery_3_continuous.pdf) | [check_noisy_lower.py](spectral/checks/check_noisy_lower.py) | Optimal exponent, oscillatory shifts, orders 2–10 | 0.3 s |
| [Recovery III](recovery_3_continuous.pdf) | [check_sign_gaps.py](spectral/checks/check_sign_gaps.py) | Sign products across gaps, root sums and four-cell integral equations | 0.3 s |
| [Recovery III](recovery_3_continuous.pdf) | [check_continuous_parity.py](spectral/checks/check_continuous_parity.py) | KdV, orders 2–16, fourth-order boundary problem, offset cost, skew square and sampling nodes | 0.7 s |

Every formula in the papers is tested by a script in `checks/` or `spectral/checks/`, or [notes/checks.md](notes/checks.md) says that it is not. The tests support the proofs and do not replace them.

```
uv sync                                       # Python environment with the locked versions
uv run python tools/run_checks.py --skip-slow # all but the slowest scripts
uv run python tools/run_checks.py hull strip  # scripts whose names contain these words
uv run python tools/run_checks.py --stale     # scripts changed since they last passed
cd spectral/checks && uv run python lax3.py   # one script, from its own folder
```

If the folder is synchronized by iCloud, first set `export UV_PROJECT_ENVIRONMENT=.venv.nosync`. Do not point that variable at a shared environment, because `uv sync` removes packages the lock file does not list.

## Tools

| Tool | What it does |
|---|---|
| `tools/session_start.py` | state of the repository, claims, last handoff, stale checks. Run it first |
| `tools/claim.py` | tells the other model which files are being edited |
| `tools/ledger.py` | keeps the review ledger in step with the papers (`--update`, `--coverage`, `--diff LABEL`) |
| `tools/deps.py` | what a result uses and what uses it |
| `tools/page_links.py` | corrects page numbers in links to the papers after a build |
| `~/Documents/GitHub/research-kit` | theorem search, Lean checker, Sage and Julia, shared with other projects ([what moved](notes/shared-tools.md)) |
| `tools/tex2html.py`, `tools/page_shots.py`, `tools/ps_text.py` | HTML versions, page images on Windows, text from PostScript |

Papers by other authors are kept in `literature/` on the main Mac and are not in the repository.
