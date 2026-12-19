# Next research directions for Claude

18 December 2026 · Research handoff from Codex for Ronnie Dickson

Ronnie's goal is an original result suitable for publication. **Start with the zero-energy problem.** The three projects below are in recommended order. The current proofs are drafts. Independent review and a priority search remain open.

## 1. How fast does the density of states grow near zero?

Read [Part III](../boussinesq_spectral_iii.tex), Theorems 2.5(ii), 2.7 and 2.8, then Corollary 4.13. The [reading guide](part-iii-guide.md) explains the slope calculation.

Begin with independent uniform amplitudes on $[-1,1]$, a uniform grid phase, $p=0$ and $q_1=a\beta$ in each cell for a fixed nonnegative, nonzero smooth bump supported inside the cell. The draft proves pure absolute continuity and

$$
\mathbb P\{|G(0,0,0+i0)|>s\}\sim C_*s^{-1/2},
\qquad
\frac{\nu((-h,h))}{2h}\longrightarrow\infty .
$$

The harmonic mean speed on $(-h,h)$ consequently tends to zero. The first limit describes fluctuations across samples at one energy. It does not determine the rate in the second limit. The Cantor law in Theorem 2.7 falls outside the density hypothesis of Theorem 2.8.

**First target.** Find matching upper and lower bounds up to constants for $\nu((-h,h))$. Allow logarithmic corrections. First audit the fixed-energy Weyl limits, the conditional independence of the two slopes given the phase and local amplitude, and the passage from the sample limit to the averaged measure.

**First experiment.** Estimate $A(h)=h\,\mathbb E\,\operatorname{Im}G(0,0,ih)$ at decreasing heights using the same samples across heights. Randomize the grid phase and propagate through the two parts of the cell containing zero. Double the exterior lengths and report the sensitivity to rare samples. Use the right transfer at $\bar z$. The Poisson kernel gives $\nu((-h,h))\le 2A(h)$. A reverse comparison needs control of the contribution from outside the interval. Record this separately from any fitted exponent.

## 2. Can a single observed Green matrix hide several eigenvalues?

**Proposed statement.** Given finitely many sites and a finite list of distinct nonzero real energies, construct a family sharing every Green entry at those sites for all nonreal spectral parameters, with every subset of the list occurring as the exact point spectrum.

Read [Part IV](../boussinesq_spectral_iv.tex), Theorems 2.4(i) and 2.6, and [Part V](../boussinesq_spectral_v.tex), Proposition 3.2 and Theorem 3.6. The [publication review](publication-review.md) gives the transfer construction and the proposed leading coefficient after insertion.

1. Begin with two sites and two energies. Prescribe transfers so both right-decaying solutions vanish at both sites and grow on the left.
2. Check that varying the left exterior interval alone can remove unwanted eigenvalues while preserving the prescribed transfers. Treat the threshold at zero separately.
3. Insert the two eigenvalues in each order. Check persistence of the zeros, the left asymptotics and the full Green matrix. Compare the empty set, each singleton and the pair. The exact point spectrum claim needs the removal step even if all Green entries agree.

## 3. Does the reciprocal speed give the entire one-channel density?

In Part III, Corollary 4.13, let $\rho=\mathbb E[(\nu_\omega)_{\rm s}]$. On $\{\gamma>0\}$ the unresolved term is

$$
\frac{d\nu_{\rm ac}}{dE}-\frac{1}{2\pi v(E)}
=\frac{d\rho_{\rm ac}}{dE}.
$$

Seek a proof of vanishing or an ergodic scalar cubic counterexample. Start by identifying what controls the sample-dependent singular supports. Excluding each fixed eigenvalue almost surely still allows a continuously distributed random eigenvalue. Theorem 2.7 already settles its own class. A two-valued amplitude law is a useful test outside that class.

## Reproduce the starting point

Run from the repository root in the project Python environment.

~~~sh
python tools/run_checks.py chiral single_site zero_tail cubic_dos hidden_sites two_sites
python spectral/checks/check_cell_stress.py
~~~

The second command took about four minutes. See [numerical traps](numerical-traps.md) before changing it. At $E=0.18$ the corrected free rank is seven for both bumps, with rank eight at varied amplitudes. At $E=0$ the varied ranks are three for the $q_1$ bump and eight for the $p$ bump. Check the [literature record](literature.md) and [history](history.md) before making novelty claims.

## Handoff log

Newest entry last. Each model adds a dated entry at the end of its session and does not rewrite earlier ones.

### 2026-12-18 · Claude (Opus 5.5), review of the Codex session above

Uncommitted at the time of writing; the last commit is dfb7de7.

- **Reviewed and accepted.** Theorem III.2.5(ii), new fixed-energy proof: checked line by line (null basis b, c, d;
  $2\delta\|g\|^2+|t|^2\le C\delta\|g\|$). Theorem III.2.8 (`thm:zerotail`): every step checked, no error found; the
  citation of Damanik, arXiv:1107.1094, Theorem 2.9 (Furstenberg's criterion) read and correct. Corollary 4.13 addition
  (harmonic mean speed) checked. `check_zero_tail.py` passes (1.6 s).
- **Codex corrected Claude.** The span at zero amplitude at $E=0.18$ is 7, not 4 and 2 (conditioning of $T^{39}$);
  confirmed independently with normalized columns. Cross reference: Theorem I.5.1 is `I-thm:acmult`.
- **Done by Claude in the same period** (before reading this file): the symmetric-square remark after III.2.7 and test
  1b; the audit of notes/strip-velocity.md (no error; three compressed steps left for an expert, listed at its end);
  the Wang–Zhang–Zhou comparison in the status note of III.4.8; OpenAlex citation searches (notes/literature.md).
- **Unverified / open.** Priority of III.2.8: the nearest known phenomenon is probably the Dyson singularity of the
  density of states at the band centre of random off-diagonal (chiral) models; that literature has not been read and
  must not be cited from memory. Lotfi Hermi has a draft request (unsent, in RD's Gmail) for MathSciNet searches and
  four papers (Behncke–Hinton 2008, Deift–Tomei–Trubowitz 1982, Everitt–Krishna Kumar 1976).
- **RD's instructions in force.** No letters to Bernatska–Skrypnyk or Korotyaev until RD has talked to friends in
  academia. Commit or push only when RD asks.
- **Recommended next step.** Commit this state (when RD asks); then the Dyson-singularity priority check for III.2.8;
  then direction 1 above (the rate of $\nu((-h,h))$).
