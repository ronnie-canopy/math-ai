# Audit of Gemini (2).md for Lotfi Hermi

The downloaded review is useful editorial guidance. Its assessment of publication readiness does not establish priority or correctness. The current [Pólya paper](../papers/polya-low-eigenvalues.pdf) also contains a newer Theorem 5 missing from the report.

## Findings by manuscript

- **Riesz.** Keep [Goel, Hexagon 2612.07153v1](https://hexagonmath.org/pdf/2612.07153v1#page=1). The title and author match. [arXiv:2612.07153](https://arxiv.org/abs/2612.07153) is a machine learning paper. December 24 precedes the draft date. The beta integral checks out. The revised draft spells out the bridge midpoint variance and cites the companion by title without a local filename.
- **Heat.** The weaker little-o statement in Lemma 5 is deliberate. The trial-function proof with a fixed test function yields that statement. The stronger remainder uses the Bessel expansion quoted later. The estimate for the difference between the two w parameters comes from concentration of the angular order. The printed upper bound on w already allows bounded values. Independence of the exponential variable already supplies the continuity point needed for survival probabilities. An optional sentence for a later revision is “The supremum is continuous in the uniform norm, so convergence of the maxima and the absence of an atom at zero give convergence of the survival probabilities.”
- **Pólya.** The dimension-eight row in the source reads 37, 4, 2, 3969. The logarithm is correctly typeset in the source. Keep the large-dimension quantifier on Theorem 3(ii). Before submission replace the filename in the companion citation, record the software versions and archive the exact scripts with the release. The fixed-table checker starts at 90 bits and retries signs at 250, 600 and 1500 bits. The power checker sets 128 bits and imports routines from the table checker. No external upload or circulation was made.
- **Presentation.** Keep the draft and review labels while the new claims are being checked. The heat constant is sharp uniformly in dimension. A separate optimality claim for each individual zeta bound requires its own argument.

## Mathematical follow-up

The new Theorem 5 in [riesz.tex](../tex/berezin-volume-shift.tex) starts with the suggested Aizenman–Lieb integration. The extra assertions are strict increase at fixed dimension and convergence to the heat shift with an upper error of order 1/γ. The [previous version](../archive/riesz-85edad862de3bb27.tex) remains available. Please check the following.

1. The beta distribution for the normalized first-order deficit has parameters d/2 + 2 and γ − 1. Jensen gives a high-energy cutoff proportional to d/2 + γ at fixed dimension.
2. In comparing two finite orders, the interval between the lower shift and the ball ground state supplies a uniform positive integral gap for bounded energies. At the heat endpoint use attainment from the companion paper.
3. At the shifted energy the logarithmic gamma prefactor has leading term d/(4γ). The convergence estimate is one-sided. Whether the difference has a matching lower bound is open in this note.

**Magnetic operators.** Diamagnetic domination supports the heat estimate and its positive Laplace mixtures under standard Dirichlet hypotheses. A heat comparison alone does not order counting functions or first Riesz means. [Frank, Loss and Weidl](https://arxiv.org/abs/0710.1078) disprove unrestricted magnetic Pólya in two dimensions. That counterexample does not decide the specific high-dimensional low-index range. A magnetic extension needs a separate argument for that range and for the shifted first mean.

**Other suggestions.** A positive shift at all energies fails for Neumann data on a bounded cube because the constant function has eigenvalue zero. Robin estimates would need explicit dependence on the boundary parameter near zero. A general negative potential on a Cartesian product does not automatically admit the ball comparison for the free Dirichlet problem. No Lieb–Thirring, CLR or manifold extension is claimed.
