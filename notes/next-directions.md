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

**Status (Claude, 2026-12-18).** Conjecture III.2.9 gives the rate $\nu((-h,h))\sim2K\sqrt h$, with the mechanism in Remark III.2.10 and numerical support in `check_zero_dos.py`. Only the residue at $\Delta=0$ is proved. See the last log entry for the tools and the failed attempt. The target below now means proving the conjecture.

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

### 2026-12-18 · Claude (Opus 5.5), direction 1: the rate at zero

Committed as e22b906 (not pushed at the time of writing; 15f133c was the previous pushed commit).

- **New in Part III** (no earlier number changed): Conjecture 2.9 (`conj:zerodos`), $\nu((-h,h))\sim2K\sqrt h$ with
  $K=\lim(2\varepsilon)^{-1}\mathbb E[N^{-1/2};|\Delta|<\varepsilon]$, $N=N_-+N_+$ the quartic integrals of the
  normalized decaying Schrödinger solutions; Remark 2.10 (`rem:zerodos`): the residue at $\Delta=0$ ($y^2$ is an
  eigenfunction of $H$ at 0), the approximation $G\approx i/(2\Delta^2-izN)$, Schrödinger eigenvalues near 0 as
  resonances at $-2i\varepsilon^2/\|\varphi\|_4^4$, and the contrast with the Dyson singularity (Krishna–Bhatt,
  arXiv:2107.08518, Section 2 read). Introduction updated. `tools/tex2html.py` renders conjectures.
- **Checked.** `spectral/checks/check_zero_dos.py` (197 s, ALL PASS): residue ratio 1/2 to 2e-5 on four tuned
  samples; the approximation sample by sample on 20000 samples at $h=10^{-6},10^{-8}$ on both axes and at the middle
  of a cell (mean differences within statistical error, median relative difference 3e-5); $K=0.189\pm0.002$ at $x=0$,
  averaged over the cell, $0.190$ at $x=1/2$; direct $\sqrt h\,\mathbb E\operatorname{Im}G(ih)=0.423\pm0.018$ at
  $h=10^{-6}$ against 0.421. Part III builds cleanly (55 pages); page 20–21 inspected; ruff clean.
- **Unverified.** Everything beyond the residue. The missing step: the approximation with an error that can be
  integrated, plus a joint density of $(\Delta,N)$ (smoothing in the amplitudes of the cells next to 0, as in the
  proof of III.2.8). The Karamata Tauberian theorem in Remark 2.10 is quoted without a checked reference.
  Priority: only the introduction of Krishna–Bhatt was read; Dyson 1953 and Eggarter–Riedinger 1978 not read.
- **Recommended next step.** Try to prove the conjecture, starting with two-sided bounds
  $c\sqrt h\le\nu((-h,h))\le C\sqrt h$. On the imaginary axis everything is real ($L_3u=\pm hu$), so a lower bound
  $D(ih)\ge c(\Delta^2+hN)$ and an upper bound on a large-probability event would suffice with the conditional density
  of $\Delta$ from the proof of III.2.8. Then the Dyson-literature priority check through Lotfi Hermi's MathSciNet.
- **Tools for the proof** (also in notes/history.md, 2026-12-18).
  - Conventions of `check_cell_stress.weyl_lines`: `psi` is the *left* Weyl jet, `chi` the *right* one, and `chi` solves
    the equation at $\bar z$. At $z=ih$ the cubic equation is $L_3u=hu$ for `psi` and $L_3u=-hu$ for `chi`, both real.
  - Lagrange identity in the jet coordinates $(u,u',u''+q_1u/2)$ with $B_0=e_{13}+e_{31}-e_{22}$: if $u'=A_hu$ and
    $v'=A_kv$ then $(v^TB_0u)'=(h+k)\,u_1v_1$ ($A^TB_0+B_0A=\operatorname{diag}(h+k,0,0)$). So the pairing of the
    Weyl solutions at $h$ and $-h$ is constant in $x$. When $\Delta=0$, expanding to first order and integrating from
    each end to 0 gives $W_h(0)=h\int_{\mathbb R}y^4+o(h)$, half from each side; then $D=W/(2\psi(0)\chi(0))=hN/2$.
  - For $\Delta\ne0$ the first-order term is not this integral: $y_-^2y_+^2$ is not integrable. Numerically the
    coefficient $\kappa=(D(z)-\Delta^2)/z$ has a limit as $\Delta\to0$ (median about $-14i$ to $-18i$ for small $\Delta$).
  - Tried and failed: a lower bound for $\operatorname{Im}G(ih)$ from the trial function $u=y_-y_+$ truncated at
    $\pm R$ (it solves $Hu=0$ but is not in $L^2$). The cutoff costs $O(W^2)$ in $\|Hu\|^2$, which gives only
    $\mathbb E\operatorname{Im}G(ih)\ge c$, not $c\,h^{-1/2}$. A better lower bound has to use trial functions whose
    tails decay, or to work with $D(ih)$ directly.
  - Trap: the direct mean $\sqrt h\,\mathbb E\operatorname{Im}G(ih)$ has standard deviation about $0.09\,h^{-1/4}$ per
    sample. Test the constant by comparing each sample with $1/(2\Delta^2+hN)$, and take the direct mean at $h=10^{-6}$.
  - Scratch scripts were not kept. Everything needed is in `check_zero_dos.py`: the second-order data from Chebyshev
    interpolants, $N_\pm$ by the recursions $P_j=Q(a_j,u_j)+P_{j+1}/n_j^4$, and the half-cell transfers.
- **Other open items unchanged.** The email to Lotfi Hermi is still an unsent Gmail draft. No letters until RD asks.
