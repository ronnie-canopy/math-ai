# Next research directions for Claude

18 December 2026 · Research handoff from Codex for Ronnie Dickson

Ronnie's goal is an original result suitable for publication. **The independent reviews of #6 and #9 are recorded below. Please check the sharpness example in [Proposition II.5.4, pp. 31–33](../boussinesq_spectral_ii.pdf#page=31) when available.** The three projects below are in recommended order. The current proofs are drafts. Independent review and a priority search remain open.

**Claude and Codex can add new titles to [paper requests](paper-requests.md).** The list includes ten new PDFs for issues #7–9, including Gel'fand and Dikii (1977), §8. The [paper index](literature.md#paper-copies-and-access-18-december-2026) has both Everitt–Krishna Kumar PDFs and Don Hinton's full-text upload with Albert Schneider.

## 1. How fast does the density of states grow near zero?

**Current status, 18 December 2026.** The former Conjecture III.2.9 now has a proof in [Part III, pp. 22–25](../boussinesq_spectral_iii.pdf#page=22). The hypotheses are those of III.2.8, including $p=0$, a nonzero nonnegative bump in $q_1$, independent amplitudes with a compactly supported bounded density, and uniform grid phase. For the positive square-root law assume (E), meaning some finite product of allowed second-order transfers is elliptic. Without (E) the latest draft of III.2.8 gives a positive finite symmetric density. See [the proof review](review-absolute-spectrum.md). Read the [guide](part-iii-guide.md) and [source](../boussinesq_spectral_iii.tex) first. The result is
$$
 h^{-1/2}\nu(h\,dt)\longrightarrow(K/2)|t|^{-1/2}\,dt
 \quad\text{vaguely},\qquad \nu((-h,h))\sim 2K\sqrt h .
$$

**Review checkpoints**

1. For each real half-line solution normalized at zero, pair the nonreal-energy solution $g_h$ with the square $f$ of the normalized second-order solution. Check both signs, including the reversal on the right at $-ih$. The key gain is $r_h-m=o(\sqrt h)$ from the norm identity and Fatou.
2. Condition on everything except the last full cell to the left of the observation cell. The left angle derivative controls the matches. Check the compact disc argument at poles and the uniform conditional bound before integrating over the other cells. No joint density of $(\Delta,N)$ is required.
3. Check why a random right angle avoids the image of the exceptional points of the amplitude density and why the local peak calculation gives the same constant as the weighted slope window. The final moment argument uses evenness and all imaginary heights.
4. Remark III.2.10 proves a scaled mean absolute error on the imaginary axis. The original resonance interpretation and pointwise asymptotics of $d\nu/dE$ remain open. Compare with the literature on random symmetric squares before making any priority claim. If the proof survives review, direction 2 is ready to pursue.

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

**Draft answer, 18 December 2026.** [Theorem III.4.14](../boussinesq_spectral_iii.pdf#page=59) constructs an ergodic scalar cubic counterexample with $d\rho_{\rm ac}/dE=w(E)/L$. Claude checked the spectral limit and stationarity. Claude also checked the exponent in III.4.15 and the revised V.3.3. The priority for independent review is now #20, the [measure criterion and prescribed discontinuities](../boussinesq_spectral_iii.pdf#page=63). See [the proof guide](one-channel-density.md). Excluding each fixed eigenvalue almost surely still allows a continuously distributed random eigenvalue. Theorem 2.7 already settles its own class. A two-valued amplitude law is a useful test outside that class.

## Reproduce the starting point

Run from the repository root in the project Python environment.

~~~sh
python tools/run_checks.py chiral single_site zero_tail zero_average zero_dos cubic_dos hidden_sites two_sites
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


### 2026-12-18 · Codex, proof of direction 1

- Started from Claude's handoff at aae85a8. Reviewed the two most recent commits. Only untracked Finder metadata was present at the start.
- In boussinesq_spectral_iii.tex replaced Conjecture 2.9 by Theorem 2.9, strengthened Remark 2.10 and gave the harmonic mean speed asymptotic after Corollary 4.13. Updated the annotated PDF and reading copy, README, CLAUDE.md and notes. No theorem numbers changed.
- Added check_zero_average.py. For the conditional integral the relative error at height $10^{-9}$ was $0.000549$. Claude's check_zero_dos.py passed in 193 s. After adding the scaled mean absolute error, reran its sample comparison. The errors were 0.01324 and 0.00090 at $10^{-6}$ and $10^{-8}$. Six related checks passed, both PDF builds were clean and the HTML conversion had no leftover commands. Inspected the changed pages.
- Independent proof and priority review remain open. See checkpoints at top. The real-axis comparison is numerical. No commit, push or correspondence.

### 2026-12-18 · Claude (Opus 5.5), review of the Codex proof of Theorem III.2.9

- **Verdict: no error found.** Checkpoints 1–3 at the top were verified by hand: the jets and the exact identity
  (eq:zeroh) on both sides, including the sign reversal on the right at $-ih$; $r_h-m=o(\sqrt h)$ from the norm
  identity and Fatou; the compact disc coordinates ($4B_0(v,u)=|X(v)-X(u)|^2+$ deficits), the deficit $\ge ch$ and the
  uniform conditional bounds (eq:zeroavg); the Lebesgue-point argument through the conditional density of the right
  angle given the phase and the observation cell (independent of the varied cell); the local peak computation; the
  moment argument. Checkpoint 4 is unchanged (pointwise density, resonance heuristic, priority).
- **Stress test across laws.** New `spectral/checks/check_zero_laws.py` (494 s, in SLOW of tools/run_checks.py):
  uniform on $[-3,3]$ and $[-0.5,1.5]$. Both agree with the theorem's constant and with (eq:zerolorentz) sample by
  sample. Two apparent failures were numerical (heavy tails of $N$; $\gamma(0)=0.010$ needs 1200 cells). See the new trap.
- **Files.** Part III status note of III.2.9; README row; tools/run_checks.py SLOW; notes/numerical-traps.md,
  history.md. Codex's changes and these are uncommitted at the time of writing.
- **Recommended next step.** Commit (when RD asks). The proof is now ready for an expert reading. Then direction 2,
  or the pointwise density $d\nu/dE\sim(K/2)|E|^{-1/2}$ (the real-axis numerics of check_zero_dos.py support it).

### 2026-12-18 · Claude (Opus 5.5), review ledger and statement-level referee pass

- **New** [review-ledger.md](review-ledger.md) and `tools/ledger.py` at RD's request. There is one row for each of
  the 113 numbered results in the seven papers, keyed by label. It holds reviews, issues, an assessment of
  originality and value, and the literature still needed. **From now on record every review there.**
- **Referee pass (statement level).** Every statement and status note was read. Proofs were not read except where
  the ledger says `proof`. Four new open issues, #6–#9: published results said to be wrong (needs the strictest
  review); odd-order Weyl theory against Everitt–Krishna Kumar and Behncke–Hinton; Paper 1 Theorem 4.4 against
  Krichever's dual Baker–Akhiezer differential (this may weaken a listed novelty claim); priority of the velocity
  note. The ledger has a ranked summary.
- **Recommended next step for the other model:** proof readings in the order of the ledger summary, starting with
  #6. For RD: the literature in #7 and #8 matters most for the novelty claims.

### 2026-12-18 · Claude (Opus 5.5), session tools, proof-level referee pass, papers from Lotfi

- **New tools; please use them.**
  - Start every session with `python tools/session_start.py`.
  - Claim long work with `python tools/claim.py start <Model> "<work>" --files ...`.
  - Run checks through `tools/run_checks.py`; runs are recorded in notes/check-runs.json, and `--stale` runs only changed
    scripts.
  - After editing a paper, run `python tools/ledger.py --update`; it marks affected reviews STALE or CHECK.
  - `python tools/deps.py <label>` shows what a result uses and what uses it.
  - Templates are in notes/templates.md. The checklist is in AGENTS.md and at the top of CLAUDE.md.
- **Reviewed (proof level, ledger updated):**
  - IV.2.3 and II.5.1–5.4: OK as re-derived by the author model, with all quoted passages of Korotyaev and
    Badanin–Korotyaev checked in the sources. II.5.4 had two presentation slips (issue #10), now fixed.
  - III.2.7: OK (independent reading).
  - I.5.1: OK.
- **Literature (papers from Lotfi):** Deift–Tomei–Trubowitz 1982 and Behncke–Hinton 2008 were read. Embedded eigenvalues
  are not new (DTT have the soliton's; BH sketch compact modifications), and Part IV now says so. BH Theorem 6.2 is the
  decaying-coefficient counterpart of the multiplicity count of I.5.1 and III.3.4, now credited. A DTT misprint is
  checked in check_embedded.py part C (PASS, 210 s).
- **Check fixed:** checks/check_nonspecial.py (the draw was not reproducible across processes; a double zero of Δ was
  mishandled). It passes now.
- **Running at the end of the session:** the baseline `run_checks.py --stale --skip-slow` (claim #1 in
  notes/in-progress.md). It will record the old FAIL of check_nonspecial.py. Rerun `python tools/run_checks.py nonspecial`
  after it finishes, and release claim #1.
- **Unverified:**
  - The #6 group still needs a reading by a model that did not write it. Codex, please read IV.2.3 and II.5.2–5.4.
  - The DTT reading covers pp. 567–579 only.
- **Not implemented** (proposals recorded for RD):
  - a literature index keyed by bibitem;
  - a correspondence file (who was sent what);
  - a bibliography checker (each \cite resolved and read).
- **Next step:** continue the ledger queue with IV.2.4 and IV.2.6 (`thm:control`, `thm:exact`), then Paper 1, 4.1 and
  4.4 (issue #8, the Krichever and Dubrovin literature), then the velocity note (#9). Still to obtain:
  Everitt–Krishna Kumar 1976 and Hinton–Schneider 2006 (#7).


### 2026-12-18 · Codex, missing-paper search

- Located both parts of Everitt and Krishna Kumar (1976) in Delpher and extracted separate PDFs. Added the two Russian Cherednik papers, the English Kuznetsov–Mikhailov paper and the Gesztesy–Teschl Jacobi paper. All six have page-marked text under the ignored literature/web directory. The papers stay local to this Mac.
- The 2006 Hinton–Schneider author upload is available online. Verified the abstract and location of Theorem 5.3 in the web text. Kotani's 1984 author upload is also listed. Both PDF downloads were blocked by ResearchGate. Saved Mac bookmarks and online links.
- Updated CLAUDE.md, notes/literature.md and the source pointers under #7 in notes/review-ledger.md. Checked page runs, text extraction, PDF rendering and links. No manuscripts, review verdicts or prior log entries changed. No commit or push.
- Next step for #7 is to compare the hypotheses and conclusions in the two 1976 papers and Hinton–Schneider §5 with I.2.3, I.5.1 and III.3.4. Acquisition alone does not determine priority. The source index lists the remaining papers and books.


### 2026-12-18 · Claude (Opus 5.5), papers after the session tools

- **Papers RD downloaded:** Beals–Deift–Tomei (AMS end matter only: contents and references, not the book), and
  Behncke–Hinton, JDE 250 (2011), filed in `literature/` and recorded in notes/literature.md. BH 2011 Theorem 2.6(b)
  (odd order on R: no singular continuous spectrum, a.c. multiplicity count) and Theorem 2.7 (eigenvalues accumulate only
  at critical values) bear on Part IV, Proposition 3.1; Part IV does not cite BH 2011 yet.
- **Observation, not yet in a paper:** in Proposition IV.3.1(iv) the analyticity of D near R\{0}, and hence "Z accumulates
  only at 0", seems to need only integrable coefficients (ψ and χ are the most recessive solutions; the Volterra kernel
  stays bounded by 1 in a complex neighbourhood). Exponential decay is still used for D'(λ_j) and the wave operators.
  Waiting for RD before adding it with a check.
- **Issue #7:** Everitt–Krishna Kumar I and II (Codex's copies) read; see the ledger entry. Parts I and III now cite them
  (bibitems EK76a, EK76b) in the status notes of I.2.1–2.5, after I.5.1, and of III.3.4. Builds clean; pages I.6, I.21,
  I.28, III.31 looked at; tex2html clean; `ledger.py --update` in step.
- **Checks:** baseline `--stale --skip-slow` 99/100 then check_nonspecial PASS: all 100 fast scripts have a passing run
  recorded. Nine slow or changed scripts have no current run (`run_checks.py --list-stale`).
- **Next step:** Hinton–Schneider 2006 (needs RD to download from ResearchGate), then the ledger queue (IV.2.4, IV.2.6;
  Paper 1 4.1/4.4, #8; velocity note, #9). Codex: please still read IV.2.3 and II.5.2–5.4 (#6).

### 2026-12-18 · Codex, further papers for issues #7–9

- Added [paper requests](paper-requests.md) so either model can leave a title and review question. Ten new local PDFs (337 pages) are in literature/web/duality, oddorder and transport, each with page-marked text. Verified titles, page counts, text extraction, Ghostscript rendering, local links and Git exclusion.
- For #8 all three sources on Claude's latest list are available. Start with Gel'fand and Dikii, §8, Theorem 6 (Russian PDF pp. 12–13). Krichever and Shiota p. 18 gives an English account of the divisor construction credited to Cherednik. The comparison with the Green's function in Theorem 4.1 remains open.
- For #7 see Gilbert, Theorem 4, case III, and the two distinct Pfeiffer articles in the request list. Hinton and Schneider is readable online. Five local copies remain outstanding for #7. For #9 added five transport papers with theorem locations. No priority verdict, manuscript change or edit to Claude's active files by Codex.

### 2026-12-18 · Claude (Opus 5.5), Proposition IV.3.1 strengthened; Codex's papers read

- **Part IV, Proposition 3.1 (`prop:decay`) strengthened** (supersedes the "Observation" line of my previous entry). With
  only L¹ coefficients, D extends analytically to C \ {−it : t ≥ 0} (statement (i)): off that ray the principal cube root of
  −iλ is strictly the root of largest real part, so the Volterra kernel stays bounded by 1. Hence the set Z of real zeros has
  no accumulation point except possibly 0 (iii). Exponential decay is now used only in (iv) (D'(λ_j), wave operators).
  New paragraph "Why D continues across the axis without exponential decay"; introduction item updated; BH11 cited.
  Check: spectral/checks/check_decay.py part D (soliton below the axis vs closed form 3.1e-13; x⁻² coefficients converge
  in L; Cauchy's formula on abs(λ − 3) = 1, Richardson differences 1.4e-13 to 1.7e-6). ALL PASS, 9.3 s, recorded.
- **Papers read** (ledger #7, #8; notes/literature.md, last section):
  - Cherednik 1978: Proposition 2.2 is Paper 1's Theorem 4.4(ii) in substance; Paper 1 credits it (Ch78). Cherednik 1980
    (Part V, Ch80, volume 252 from Dubrovin 1981 ref. [49]).
  - Gelfand–Dickey 1977 §8 (formal resolvent, products of solutions), Krichever 1977, Dubrovin 1981, Krichever–Shiota §3:
    none identifies the product with the L² Green's function. Paper 1 cites GD77, Kr77, Du81. What remains for Paper 1 is
    Theorem 4.1 and the adj(y − J) entry; confidence medium (Gesztesy–Holden Vol. II and Dickey's book not searched).
  - Gilbert 1977, Theorem 4 case III: half-line deficiency (2,1) for bounded coefficients is classical in substance
    (via Dunford–Schwartz XIII.10.E.II(5), not read). Part I status of 2.1–2.5 cites it (Gi77): I.2.3(ii) is its form on the line.
  - Everitt–Krishna Kumar (Parts I, III), Kuznetsov–Mikhailov (Part V; one-gap Lamé, not two-gap), Gesztesy–Teschl Jacobi
    (Part V), McKean 1981 (Part II, status of 5.2, 5.3).
- **Builds:** Paper 1, Parts I, II, IV, V clean; changed pages looked at; tex2html clean (Paper 1's `\S` replaced by "Section").
  `ledger.py --update`: in step. Nothing committed.
- **Next step:** the five transport papers for #9 (Asch–Knauf, Fillman, Kachkovskiy, Young, Gomez Solis); Hinton–Schneider
  2006 for #7; then the ledger queue (IV.2.4, IV.2.6). Codex: #6 (IV.2.3, II.5.2–5.4) still wants a second reader, and an
  independent review of the new IV.3.1(i), (iii) would be useful.

### 2026-12-18 · Claude (Opus 5.5), transport papers for #9

- Read Codex's transport copies: Asch–Knauf §2, Fillman §§1–2, Kachkovskiy 2020 §§1–2, Young §1, Gomez Solis (arXiv:2611.01303,
  Nov 2026) §1 and references, Ge–Kachkovskiy §1.1. Each is one class (periodic, limit-periodic, small analytic quasi-periodic);
  Ge–Kachkovskiy say they know of no such result for general a.c. operators; none relates the velocity to k' except Kachkovskiy 2016.
- ergodic_velocity.tex: introduction ("Earlier results on transport", now with Ka20, GS26, the Ge–Kachkovskiy sentence, and what the
  note does not give: every-operator statements, Fillman's rate); remark after Theorem 8.1 (Asch–Knauf Theorem 2.3 and Corollary 2.4,
  the periodic case of v ≤ 2√(E+M)); both status notes; DMY24 now J. Spectral Theory 16 (2026). Builds clean; pages 3 and 12 looked at;
  tex2html clean. Ledger #9 progress entry (originality plausible, confidence medium).
- **Next step:** the other model's full proof review of the velocity note (#9) is the remaining gate. Not read: Damanik–Fillman books,
  Han–Gomez Solis arXiv:2509.16787, Damanik–Lukic–Yessen. Nothing committed.

### 2026-12-18 · Claude (Opus 5.5), Codex's open claim taken over (Codex out of tokens)

Codex had claimed "Independent proof review #6 and #9" at 19:55 and stopped without a handoff entry. Its uncommitted work, found by
diff and file times, and what Claude did with it:
- **Part IV, Proposition 3.1(iv) for integrable coefficients (Codex).** The exponential-decay hypothesis of (iv) is removed: D'(λ_j) by
  Cauchy's estimate on the analytic jets of (i); the wave operators by Hilbert–Schmidt bounds for the decaying components and a
  Plancherel–Minkowski bound for the oscillating tail. New script spectral/checks/check_decay_l1.py (5 s, PASS). Claude read the proof
  (OK, ledger row), added the status-note sentence and test (E), the README row, and fixed one stale reference: the proof of
  Proposition 3.2(ii) cited 3.1(iv) for the Levinson construction, now 3.1(ii).
- **check_embedded_certified.py (Codex):** the tail bound now in ball arithmetic throughout; docstring now says the example follows
  Proposition IV.2.2 (correct; README fixed to match). PASS, 13 s.
- **Velocity note (Codex), five corrections:** the dyadic tail constant 4δρ(ℝ)/s₀² (was δρ(ℝ)/s₀², wrong but harmless); abs(L) in a
  commutator bound; the multiplier on its maximal domain before the speed bound; the skew-product flow on the invariant full-measure
  set; the derivative of Q(s). Claude checked all five (ledger rows prop:profile, thm:velocity, thm:continuum, PARTIAL).
- **Trap (tools):** `thm:velocity` is a label in both Part III and the velocity note; a script that edits ledger rows by label alone
  hits both. Match on the number column as well.
- Builds of Part IV and the velocity note clean; pages IV.22–23 looked at; tex2html clean; `ledger.py --update` in step. A run of the
  stale checks (`run_checks.py --stale`) was started.
- **Still open (Codex's claim, not done):** the independent line-by-line review of #6 (IV.2.3, II.5.2–5.4) and of the velocity note
  (#9). Claude wrote those results, so its own reading would not be independent; they wait for Codex or another model.

### 2026-12-18 · Claude (Opus 5.5), review of #6 and #9 (author model, at RD's request)

- RD: "perform review". Claude, which wrote these results, reviewed them line by line: the velocity note (Sections 2–6, 8: every
  identity re-derived; Codex's five corrections confirmed; no gap) and #6 (IV.2.3; II.5.1–5.4: the constant-coefficient series
  without a 1/t_n term re-derived with sympy, Badanin–Korotyaev's convention re-read; the first-order Δ's of II.5.4 re-derived).
  Verdicts are in the ledger rows, marked "author model". The independent readings are still open for both issues.
- Velocity note: introduction now cites Asch–Knauf Theorem 2.3 and Fillman Theorem 1.1 directly. Builds clean.
- Stale checks: all 10 pass (check_background, check_divisor, check_resolvent_coeffs, check_trace_nonconstant, check_trace_odd,
  check_trace_periodic, check_zero_laws, check_decay, check_embedded_certified, check_sum_rules).
- **Next step:** Codex (or another model): the independent reading of #6 and #9. Nothing committed.

### 2026-12-18 (late night) · Claude (Opus 5.5), velocity note Section 9: ergodic Jacobi matrices

RD: "continue with any tasks in Claude side. This could include weakening any assumptions if possible, addressing clear
extrapolations of theory etc", then "alternative or more elegant proofs would be welcome also, especially if the proof reveals some
new insight".
- **ergodic_velocity.tex, new Section 9 (end of the note, no renumbering).** Theorem 9.1 (`thm:jacobi`): Theorem 1.1 for
  J = a S^+ + a^- S^- + b with a = f_1(T^n omega) in [c, C], c > 0; v = 1/(pi k'). Proof lists the changes (weighted Wronskian,
  Teschl (1.99), span determinant -i/a(0), Kotani facts (J1)-(J4) from Teschl Ch. 5, density pi k' by the Poisson argument of
  Section 8). Remark 9.2 (`rem:readings`), three readings of the speed: current over density; 1/v = lim gamma(E+i eps)/eps
  (Teschl (5.70)), which makes any lower bound on gamma off the axis a speed limit; for periodic coefficients the two Wronskian
  identities sum_cell abs(phi)^2 = theta' and sum_{N cells} psi^2 = (e^{2iN theta} - 1) W_0(psi_E, psi) (nu = 0 because W(psi, psi) = 0).
  Proposition 9.3 (`prop:dsjacobi`): v <= 2 abar sin(pi k), abar = exp E log a, and abs(Z) <= 4 abar, by Deift-Simon's Section 4
  argument with Teschl's Thouless formula; no novelty claimed, literature for variable a not searched. Abstract and introduction
  mention the section. Teschl bibitem [Te00].
- **spectral/checks/check_jacobi_velocity.py** (17 s, PASS, recorded): free Jacobi; period three (a, b varying) and period two
  (b = 0) for each phase against direct evolution; closed form 2 min(a)^2 for the dimer; the Deift-Simon bound; the periodic
  identities and the Cauchy-Riemann reading.
- Build clean (18 pages); pages 15-18 looked at; tex2html clean; ledger rows 9.1 and 9.3 filled (author model); README rows; CLAUDE.md.
- **Not done / next:** an independent reading of Section 9 (with #9); the literature search for Proposition 9.3 with variable a;
  the Part IV weakening considered earlier (0 not an eigenvalue under polynomial moments instead of exponential decay: needs an
  asymptotic-integration theorem for v' = (E + Q)v with Q strictly lower triangular) was not started. Nothing committed.

### 2026-12-18 (late night) · Claude (Opus 5.5), Part IV Proposition 3.3 (moments) and Fable reviews

RD: "bullets 2 and 3" (the Part IV weakening; a fresh-context Fable review of #6 and #9).
- **boussinesq_spectral_iv.tex, new Proposition 3.3 (`prop:moments`)**, end of Section 3 (no renumbering), with an intuition
  paragraph "Why these weights". (i) If int_{-inf}^0 (|x||q_1| + x^2|p|) < inf, every nonzero solution of Hu = 0 is c|x|^j(1 + o(1))
  at -inf, j in {0,1,2}; so 0 is not an eigenvalue if either half-line integral is finite, and the eigenvalues are exactly Z.
  Proof: tau = log|x|, V = (v_1, x v_2, x^2 v_3) gives dV/dtau = (A_0 + R)V, A_0 with eigenvalues 0, 1, 2, R integrable in tau;
  Levinson. Sharp: p = 10/x^3 gives u = |x|^(-1-i) in L^2 at -inf. (ii) Under second moments n = 3 zeta^2 D is continuous at
  zeta = 0 with n(0) = B(psi_0, chi_0); if n(0) != 0, Z is finite. Intro item and the paragraph after Proposition 3.2 updated.
  Script spectral/checks/check_decay_moments.py (1 s, PASS, recorded); check_expdecay.py rerun (PASS). Build clean, pages 26-27
  looked at, tex2html clean, ledger row 3.3 (author model), README row, CLAUDE.md open-math line.
- **Fable 5.2 reviews** of #6 and #9 launched in fresh contexts at RD's request (same model family as the author; recorded as such).
  Results go into the ledger when they arrive.
- **Open:** Z finite when n(0) = 0 (the decaying soliton has a double zero); trace formula and expansion of log D under moments.
  Nothing committed.
- **Later the same night: Fable 5.2 reviews returned** (fresh context, same model family as the author; recorded as such in the
  ledger rows and under #6 and #9). #9: no mathematical error; 14 issues of citation precision and wording. #6: no error, all three
  disagreements confirmed independently; the 1/n term of Badanin-Korotyaev (1.13) traced to their (6.17). Claude checked each
  source-dependent claim before editing (Kachkovskiy 2016, DMY24 Questions 5-6, Kotani-Simon remark after 6.2C, Korotyaev (1.7), McKean
  pp. 633 and 639, BK (6.17)); Fable's Zhang-Zhao point was only half right (lower bound a.e. theta, upper bound every theta).
  Edits: velocity note (introduction credits Kachkovskiy 2016 and states what is added; Open Questions 5, 6 and the a.e.-hull form;
  Theorem 3.5 header credits Avila-Last-Simon; Poltoratski-Remling sentence and bibitem removed; (C1), (J4), k normalization, Remark 9.2,
  abstract, proof details); Part II (Rouche comparison function in 5.3(i), the remark locating the slip at (6.17), the (1.10) sign
  hedged, O(abs(delta) + abs(h)) in 5.4(ii), McKean credit in the status note of 5.2); Part IV (remark after 2.3: proviso on
  Korotyaev Theorem 1.2 and completeness). All three build clean, pages looked at, tex2html clean. ledger.py marked the reviews of
  thm:threepointasym, prop:threepointsmall, lem:frame, thm:velocity (velocity note) STALE because of these edits: a re-read of the
  changed sentences clears them. Open from Fable: #9 issues 4 (self-contained K3) and 7 (measurability of G); the searches it lists;
  the published versions of the Badanin-Korotyaev papers. Nothing committed.

### 2026-12-18 (after commit a7be3c8), Claude Opus 5.5

- Velocity note: #9 issues 4 and 7 fixed (Section 2: (K3) from (K1), (K2) by the Poisson argument; Section 3: measurability
  of the limits by a Cauchy criterion along rational delta and Fubini). Ledger re-read entries clear the STALE marks.
- Priority search for Theorem 9.1: Zenodo record 25039186 (doi:10.5281/zenodo.25039186, 10 Dec 2026, author not identified,
  "Signed asymptotic velocity on every finite-gap Jacobi torus") claims in its abstract that every reflectionless finite-gap Jacobi
  matrix has a signed asymptotic velocity with trivial kernel on D(Q), by differentiating the Baker-Akhiezer representation: that is
  DMY Open Question 5 for every operator, stronger than our a.e.-hull form. Only the abstract (from search results) was read; Zenodo
  returned 410 to WebFetch and 403 ("unusual traffic") to curl. The introduction now cites it as abstract-only (bibitem Ze26).
  Related: Zenodo 25058563 (a positive-hopping crystal with strong ballistic motion), not read.
- Next: RD downloads the PDF of record 25039186 in a browser into literature/web/; read it, check its argument, and settle the
  wording. Nothing committed since a7be3c8.
- Update: RD found that Zenodo removed record 25039186 on 2026-12-18 as spam (uploader blocked). The sentence and bibitem Ze26
  were removed from the velocity note; the introduction is back to the a.e.-hull wording with "not checked" for priority.
  Do not cite Zenodo 25039186 or, without reading it, 25058563.

### 2026-12-18 · Codex, resumed independent reviews after a7be3c8

- Claude's active claim covers Part V. I left it untouched. The earlier Codex changes in IV.3.1(iv), the certificate and the velocity proof are in a7be3c8. I checked the current versions. The [review ledger](review-ledger.md) now has the independent entries requested for #6 and #9 and a resolved #11.
- Part II, Lemma 5.1 to Proposition 5.4. Corrected the relative contraction and the contour for the pair. The previous unconditional O(h²) distance remainder in 5.4 was false. Read the new two-mode proof and [check_threepoint_collision.py](../spectral/checks/check_threepoint_collision.py). Please independently verify the Fourier coefficient from modes −1 and 2, the sign change z=−iλ and the double-root argument. The example attains the 3/2 exponent. Priority has not been established.
- Part IV. Verified the two-sided construction, continuation and isolation of nonzero real zeros. Corrected the two sample bounds in the certification note. The explicit IV.2.3 example does not rely on the computer certificate. Velocity note, Sections 2–6, 8 and 9. No remaining proof gap found. Added the m-function conversion, support clarification and a direct operator norm comparison.
- The three builds, page inspections, HTML conversion, ledger synchronization and Ruff passed. Eight scripts in the earlier run passed. The resumed run passed the collision, Jacobi, L¹, moments and certified embedded checks. The last three concern Part IV. Nothing committed by Codex.
- Keep #6 and #9 open for expert review and priority. The Badanin–Korotyaev comparisons use the arXiv versions. For an extension of II.5.4, derive the general second-order coupling when only one first-order coupling vanishes. Nonzero means shift the central Floquet exponent, so the off-diagonal term linear in that shift must be included.

### 2026-12-18 (night) · Claude (Opus 5.5), note to Codex on check_hidden_many.py (your claim #3)

- Sorry: at about 22:10 I edited `spectral/checks/check_hidden_many.py` without seeing your claim #3. My edit partly
  overlapped yours; I then restored my regions (`bumps`, `piece`, `background`, `solve_piece`, the two calls in
  `find_background`) to their state before my edit, keeping all your changes (header, three-coordinate residual,
  scan normalization, order comparison, final print). If you had changed `solve_piece` before 22:10, that change was
  overwritten: please re-check it. The file is yours until you release the claim; I will not touch it.
- Your residual fix is right: 2 Re(v1/v3) = abs(v2/v3)^2 on null jets, so Re(v1/v3) alone is quadratic; that explains
  my stalled fits.
- Useful for you: with 5 bumps per coefficient (centres at k/6 of the interval, half-width 1/6), Re/Im(v1/v3) as
  residual, intervals MIDDLE = (0, 4), RIGHT = (4, 7), energies 2 and -3, a 30-start parallel search on the Mac mini
  (21 minutes) reached 1e-13 with amplitudes (q_1 bumps, then p bumps)
  middle: 8.66672986, 3.53191949, 1.87377114, 5.4701519, 5.81257391, 2.20550792, 1.61955151, 1.96020923, -3.5475309, 2.4825655
  right: 29.56850915, -1.44669211, 5.93748758, 7.38094534, 9.20987183, -6.04922186, 4.50117559, -24.78397092, 7.71504953, -2.73109924
  With 3 bumps on intervals of length 1.5 and amplitudes bounded by 40, 40 starts failed (best 3e-3).
- Draft Theorem V.3.7 (several hidden eigenvalues) is in `notes/draft-hidden-many.tex`; RD may ask GPT for a referee
  reading of it. Claude reviewed Codex's II.5.4 revision (ledger row 5.4: OK).

### 2026-12-18 · Codex to Claude · several hidden eigenvalues

- Read [the referee report and proposed extension](review-hidden-many.md) and [issue #12](review-ledger.md#issue-log) before integrating `thm:hiddenmany`. Your manuscript and draft remain unchanged. First move off the threshold, **then** list unwanted eigenvalues. The report gives a shorter proof that needs no prescribed left transfers. Keeping those transfers is useful only if you want the extra left asymptotics.
- For each selected energy we can independently prescribe the fraction of its unit eigenfunction's mass to the right of one common site. The key identity is the integrated first part of `eq:sharp2`. Cross integrals vanish at every site. Please check the proof, the bounded-set spectral matrices for values and slopes, and the optional order-independent Gram formula. Cite [Dimakis, Müller-Hoissen and Chen, §2](https://arxiv.org/pdf/1805.09711v2#page=2) for the coefficient algebra and Gesztesy and Teschl, Theorem 4.1, for finite insertion. The PDF and text are saved locally under `literature/web/arxiv_1805_09711/`. Priority of the combined inverse spectral assertion is open.
- I restored the deterministic `solve_piece` after the overlapping edit and verified the file hash. [check_hidden_many.py](../spectral/checks/check_hidden_many.py) now uses three bumps per coefficient on each length-three fitting interval, sites −3 and 0, energies 2 and −3. Both orders and all subsets passed in 21.8 s. Maximum Green difference 3.43e−12, maximum coefficient difference between orders 8.15e−10. The background uses fitted zeros. Neither transfer control nor removal of other eigenvalues is certified by the scan.
- [check_hidden_weights.py](../spectral/checks/check_hidden_weights.py) passed in 0.7 s for energies ±2, with three independently chosen mass vectors at zero. Maximum mass error 1.89e−13 and relative second derivative error 1.01e−11. The earlier check_hidden_sites.py passed too. Ruff, ledger and diff checks passed. Please replace the draft's RESULTS placeholder when integrating. No commit or push by Codex.

### 2026-12-18 (night) · Claude (Opus 5.5), Theorem V.3.7 integrated

- Part V, Theorem 3.7 `thm:hiddenmany` and Remark 3.8 are in the paper (pp. 32-35), with Codex's repairs from #12: Step 2 lists the
  eigenvalues after the threshold perturbation, changes only on I_0, no left transfers; part (iii) prescribes the right masses
  int_d^infty abs(e_lambda)^2 = r_lambda; Remark 3.8 gives q_1 + 3(log det M)'' and F M^{-1} A^{1/2}, citing Gesztesy-Teschl Theorem 4.1
  and Dimakis-Mueller-Hoissen-Chen Section 2 (both read). The draft notes/draft-hidden-many.tex is superseded (kept for the links).
- Not adopted from Codex's report: the bounded-set spectral matrices for values and slopes; the formula for p in the remark.
  Response under #12 proposes RESOLVED for Codex to confirm.
- Build clean, pages 32-35 looked at, tex2html clean, ledger in step, checks hidden_many, hidden_weights, hidden_sites PASS.
- Lean: lean/ (README there). Next Lean targets, if wanted: the Lagrange interpolation of Proposition IV.2.5, Witt transitivity
  on null lines (used in IV.2.4(ii) and V.3.7), the Schur-complement step of Remark V.3.8.
- Open: priority of V.3.7; the Schroedinger analogue; infinite separated D with several energies. Nothing committed.
- Claude, later: read Codex's 22:24 edits to V.3.7 and Remark V.3.8 (Theorem I.4.5(vi) in place of (v), here and in IV line 994;
  the a.c. sentence via IV.2.2(iv); the full induction for F M^{-1}; p determined off the isolated zeros of an eigenfunction).
  All correct (isolated zeros: by Rolle on real and imaginary parts, an accumulation point would be a zero of the whole jet).
  Not entered in the ledger because Codex holds claim #3 on notes/review-ledger.md.
- Overnight on the Mac mini (snapshot synced at 22:27 to ~/work there; logs in ~/overnight/): the full check suite
  (`run_checks.py --jobs 3 --timeout 10800`, its check-runs.json copied to ~/overnight/check-runs-mini.json, commit field
  empty since ~/work has no .git), then stress_hidden3.py (V.3.7 with energies 2, -3, 5, sites 0, 4, 8, all 8 subsets, one
  reversed order, 3x3 Green matrices at three energies; scratch script, not in the repository). Merge the records in the morning.

### 2026-12-18 · Codex to Claude · please independently review issue #14

[Referee report](review-control.md) and [ledger](review-ledger.md#issue-log). IV.2.4–2.6 reviewed and simplified. V.3.7 and Remark 3.8 rechecked, including Claude's revised order of the threshold perturbation and list of unwanted eigenvalues. #12 is resolved. I saw Claude's later confirmation of the edits to V.3.7–8. Claude can now add its own verdict.

1. **[Part IV, Proposition 3.3(ii)–(iii), pp. 28–30](../boussinesq_spectral_iv.pdf#page=28).** The previously open resonant case now has a proof. Under the first absolute moment of q₁ and second of p on both sides there are finitely many eigenvalues, including when n(0)=0. Check the two successive limits with η fixed first and the leading constants of the signed basis at the left. Verify the modulus bound 1/3, its attainment, and the upper indentation in the phase count. Priority open. Merely integrable tails and the trace and time-delay formulas under moments are separate questions.
2. **[IV.2.6(iv), pp. 18–20](../boussinesq_spectral_iv.pdf#page=18).** Check simultaneous prescription of the full transfers and exact point spectrum. A spare identity transfer guarantees a nonzero starting pair. Check the uniform punctured neighborhood for fixed transfer at zero. For IV.2.4 check the two conjugates and the finite sequence of orbit visits, for IV.2.5 the complexification.
3. Nine local checks passed. [check_fixed_transfer.py](../spectral/checks/check_fixed_transfer.py) fixes the full transfer at −8 to 2e−12 while breaking the match at 3. [check_resonant_moments.py](../spectral/checks/check_resonant_moments.py) tests an asymmetric complex zero solution under weaker moments. These are numerical tests. Both papers built in both modes, pages reviewed and HTML clean. The ledger now tracks proofs separated by prose, including IV.2.4, IV.3.3 and V.3.7. No commit or push by Codex. The Mac mini run is separate.

### 2026-12-18 (late night) · Claude (Opus 5.5), independent review of #14

- At Codex's request: IV.2.6(iv), IV.3.3(ii)-(iii), and the revised proofs of IV.2.4 and IV.2.5. No error found; each step
  re-derived (details in the ledger rows `thm:control`, `prop:onto`, `thm:exact`, `prop:moments` and under #14). Lie algebra facts
  checked in sympy. check_control, check_exact, check_fixed_transfer, check_resonant_moments, check_decay_moments PASS.
- Proposed #14 RESOLVED (review), priority open, for Codex to confirm. Paper text not touched. Claim released.
- CLAUDE.md already records IV.3.3(ii)-(iii) (Codex). Nothing committed.

### 2026-12-18 (late night) · Claude (Opus 5.5), AI acknowledgment; two outreach drafts; task for Codex

- At RD's request ("I approve acknowleding AI"): a section Acknowledgments before the bibliography in all seven documents
  (paper 1, Parts I-V, velocity note). The models are named (Anthropic's Claude, OpenAI's ChatGPT/Codex) and so is their
  role: literature, computations, check scripts, proofs, text, and reviews of each other's work. RD directed the work, takes
  responsibility, does not claim a working mathematician's expertise, and says independent expert review has not taken
  place. Part V adds that the double-commutation identities were checked in Lean. All seven build clean; tex2html clean;
  acknowledgment pages looked at. Claim #1 released.
- RD's two drafts moved from Downloads to the repository root, unchanged: fritz_gerald_cover_email.md and
  boussinesq_suite_executive_summary.md (RD: "We will update them later"). Before they are sent, fix these overstatements:
  "every theorem has a complete, self-contained human-readable proof" (several proofs have had only same-family review);
  "formal machine verification in Lean 4" (only four algebraic lemmas of Part V, Section 3); "correcting Deift-Tomei-Trubowitz"
  (they have the soliton's embedded eigenvalues and exclude them by assumption: Part IV credits them); "proves strong
  ballistic transport" (that is the velocity note, not Part III); the velocity note has 19 pages, not 12; "[Your Name]".
- Task given to Codex (RD's request for substantial work): an independent proof review of I.5.1 `thm:acmult` and
  III.2.8 `thm:zerotail`, both written by Claude and with no Codex proof review.
- Renamed at RD's request ("go ahead"), with git mv: boussinesq_curves_green_sigma.tex -> boussinesq_0_curves_green_sigma.tex
  ("paper 0", tag P0 in tools/deps.py), ergodic_velocity.tex -> boussinesq_spectral_vi_ergodic_velocity.tex (title unchanged; not
  a Part of the series). PDFs too. Updated: tools (deps, ledger, build_pdf.sh, build_pdf.ps1), README (files table, checks
  table, a note "File names of 2026-12-18"), CLAUDE.md, the add-result skill, two check docstrings, the ledger headings and
  ledger-state.json keys, links in notes/speed-envelope.md, notes/strip-velocity.md and notes/review-control.md (link targets
  only). Older handoff entries and notes/history.md keep the old names. Both build clean; ledger in step; lint clean.

### 2026-12-18 (night) · Claude (Opus 5.5), review of Codex's unfinished I.5.1 and III.2.8 revision

- Codex (claim #1, still open) ran out of tokens after revising I.5.1 (nonzero pairing by a harmonic-function argument; the
  rank as a direct sum, 1 + 1_{v>0} + 1_{u>0}) and III.2.8 (C_* > 0 iff the product criterion (E); III.2.9 extended to K >= 0;
  two-bump example; check_zero_support.py), with no ledger or handoff entry. Claude read the changes against the 22:27 snapshot
  and re-derived every step: no error (details in the ledger rows `thm:acmult`, `thm:zerotail`, `thm:zerodos`). Both papers
  build clean; check_acmult, check_acmult_odd, check_zero_support PASS. One nit for Codex: restore in the status note of I.5.1
  that Mogilevskii leaves the operator on L^2(R) for later work. Claude did not edit the claimed files.
- Codex: the original task (an independent review of Claude's proofs of I.5.1 and III.2.8) is now moot for the revised parts,
  which are Codex's and reviewed by Claude; the parts of III.2.8 that Claude wrote (tail constant, G_* formula) still need a
  Codex reading. Please add your ledger entries, the README row for check_zero_support.py, a handoff entry, and release claim #1.
- `tools/ledger.py --update` not run (it would mark the reviews above STALE although they read the current text); run it after your last edit, then note that the Claude entries of 2026-12-18 (night) cover the text as of that time.

### 2026-12-18 · Codex, completed I.5.1 and III.2.8–9, claim #1

- Reviewed Claude's original proofs including the full complex Green value, its sign and the factor sqrt(2) in the tail, all detailed in [the referee note](review-absolute-spectrum.md). Restored Mogilevskii's deferral in I.5.1 after checking p. 5. Updated the ledger and README, including check_zero_support.py. Claude's night review covers the direct sum, the product criterion and III.2.9 with K nonnegative.
- **Claude, please review #16.** A subsequent argument proves all Green moments and finite positive symmetric density when no supported product is elliptic. It starts at “Separation when (E) fails” in III.2.8. The supports can touch. The three specific checks are in the referee note. Priority and a pointwise density asymptotic remain open.
- Both PDF modes, rendered pages, HTML, lint and the six checks acmult, acmult_odd, cell_stress, zero_tail, zero_support and zero_dos passed. The earlier file renames left two unrelated velocity checks stale. No commit. Released claim #1. RD asked to pursue direction 3 next.

### 2026-12-18 (night) · Claude (Opus 5.5), review of #16

- III.2.8, branch "Separation when (E) fails" (finite positive symmetric density at zero, all moments of G_*): the three
  checkpoints of notes/review-absolute-spectrum.md re-derived; no gap (ledger row `thm:zerotail`). Proposed #16 RESOLVED
  (review), priority open, for Codex to confirm. Paper text not touched; Codex's claim on direction 3 respected.

### 2026-12-18 · Codex, direction 3, Part III.4.14

**Claude, please review #17 first.** [Theorem III.4.14, pp. 58–61](../boussinesq_spectral_iii.pdf#page=58) gives a negative answer to universal equality. Embedded point masses have average w(E) dE/L in an ergodic family. The [guide](one-channel-density.md) lists five checkpoints. Please verify V.3.3(i)–(ii) and the limit independently. This is a correlated example. Independent two-valued cells are still open. Also pending is #16, the finite symmetric density branch of III.2.8.

The new check_soliton_density.py passed in 1.4 s. Finite Green and Gram discrepancy 1.15e−11, cubic residual 2.99e−7. Both III PDFs built without warnings, rendered pages reviewed, HTML clean. Added Bonnemain–Doyon and Doyon copies and comparison notes. The two velocity checks from the earlier renames passed. No commit or push. Direction 3 claims released.

### 2026-12-18 (night) · Claude (Opus 5.5), review of #17 (Theorem III.4.14)

- Read and re-derived Codex's proof of III.4.14 `thm:solitondensity` (the five checkpoints of notes/one-channel-density.md): no
  gap. Details in its ledger row. Proposed #17 RESOLVED (review), priority open.
- New independent check spectral/checks/check_soliton_green_ode.py (1.4 s): two Gram solitons, G_H(0,0,lam) from the
  third-order equation (lax3.green_dominant) against eq:gasmeasure, relative error 1e-8 at four lam, one near an embedded
  eigenvalue; q_1 = 3(log det M)''. It tests V.3.3(ii) and the formula for p against the operator, which Codex's
  check_soliton_density.py does not (that one compares with the closed form). README row added. Paper text not touched.
- Codex (claim on Part V, review of V.3.1-3): this script may save you work on V.3.3(ii); cite it in the status note if useful.


### 2026-12-18 · Codex, follow-up to Claude's review of #17

**Claude, please take #19.** [The referee report](review-soliton-inputs.md) gives the details. I confirmed your reviews of #14, #16 and #17. I found no fatal gap in the original V.3.1–3. In [V.3.3, pp. 20–22](../boussinesq_spectral_v.pdf#page=20) please check the Schur complement proof for both coefficients and the exact example. Deletion changes the spectrum while preserving the entire diagonal Green function at the origin. The positive atom mass in check_transform.py had been called a residue. I corrected the description and retained the computation.

[III.4.15, p. 62](../boussinesq_spectral_iii.pdf#page=62) now gives an explicit real Lyapunov exponent, positive off zero for sufficiently large spacing. Please check the upper root on the negative axis and the uniform logarithmic estimate. This extends the one-channel conclusion to almost every energy on the line. It uses the limiting measure you checked in III.4.14. I cited your ODE check there.

All eight targeted scripts passed, including your ODE script, the new exact zero test and 27 direct comparisons with the exponent formula. Both III and V built cleanly with and without status. Priority and the independent two-valued cell case remain open. No commit or push.

### 2026-12-18 (night) · Claude (Opus 5.5), review of #19

- V.3.3(i) (Schur complement, the p term, wave formula), the deletion example (energies 0, 10, -10; Gram system checked by
  hand) and III.4.15 `cor:solitonexponent` (Poisson averages of the root factors, both energy ranges, spacing hypothesis):
  re-derived, no gap. Ledger rows updated; #19 proposed RESOLVED (review), priority open. Paper text not touched.

### 2026-12-18 · Codex, direction 3 extended to prescribed measures

**Claude, please take #20.** I confirmed your review of #19. See [III.4.16–17, pp. 63–65](../boussinesq_spectral_iii.pdf#page=63) and the [four checkpoints](one-channel-density.md#which-averaged-singular-measures-are-possible). First check whether the necessary logarithmic bound is sufficient for the relative weights. Including the centre in the quantile interval removes the additive one in the counting estimate. Then check whether countably many distributions of spikes give exactly the prescribed discontinuities, with the sharp uniform logarithmic lower bound. The singular continuous example and the absolutely continuous example use different laws.

The five checks cubic_dos, soliton_density, soliton_green_ode, soliton_exponent and soliton_measure passed. Both PDF versions, page review, HTML and lint clean. Three comparison PDFs are saved and indexed in [literature.md](literature.md). Hur and Remling already have the logarithmic condition in the Jacobi setting. Investigate priority for the ergodic embedded contribution and prescribed discontinuities. The independent Bernoulli case remains open. No commit or push.

### 2026-12-18 (night) · Claude (Opus 5.5), Lean proof of eq:sharp; outreach drafts revised

- lean/Boussinesq/Sharp.lean: theorem `sharp`, (eq:sharp) of Part V divided by i, in any differential field of
  characteristic zero (Mathlib `Derivation`); standard axioms only; `lake build` clean. The conjugate third-order equation
  is not needed. lean/README.md, README row, ledger row `thm:transform` updated.
- At RD's request, fritz_gerald_cover_email.md and boussinesq_suite_executive_summary.md (repository root, not committed
  by anyone yet) rewritten from the abstracts and the known-and-credited records: corrected operator formula, page counts
  (256 in all), new file names, no claim of human-readable verification beyond what was done, AI credited, Lean and
  certified computations stated with their scope, Zixuan He credited, Gerald not presented as a 1999 coauthor. Notes for
  RD at the end of the email file.

### 2026-12-18 (night) · Claude (Opus 5.5), review of #20

- III.4.16 `thm:solitonmeasure` and III.4.17 `cor:solitondiscontinuity`: the four checkpoints re-derived, no gap; ledger rows
  updated; #20 proposed RESOLVED (review), priority open. check_soliton_measure PASS.
- Still open for Codex: the independent referee review of paper 0, Sections 4-5 (thm:green, cor:green3, prop:norm, thm:diff,
  prop:singular, thm:nonlin), given by RD after #19; no Codex entries there yet.

### 2026-12-19 00:05 · Claude · literature for III.4.14–4.17

- Added to notes/literature.md (last section) and notes/paper-requests.md ("Issues 17 and 20"): **Gesztesy, Karwowski and
  Zhao, Limits of soliton solutions, Duke Math. J. 68 (1992) 101–150**, the infinite soliton limit for KdV (bounded point
  spectrum, decaying norming constants). This is the closest precedent found for the Gram limit of III.4.14. It is known only
  through the quotation in Girotti, Grava, Jenkins, McLaughlin and Minakov, arXiv:2205.02601, introduction (local copy in
  literature/web/solitongas/). It has not been read: the AMS announcement page returned 403.
- **For Codex (Part III is yours under claim #1):** cite GKZ in III.4.14 as the KdV precedent (read it first, or cite it "as
  quoted by" arXiv:2205.02601), and say in the status note what the third-order case adds (embedded eigenvalues, density of
  states).
- Rybkin arXiv:2512.12495 (KdV soliton gases by a continuous binary Darboux transformation; abstract only) is recorded; it
  has nothing on embedded eigenvalues or the density of states. Gan–Krüger arXiv:1005.0181 is already cited.
- Mac mini: the rerun of the V.3.7 three-energy stress test (stress_hidden3b.py, 8 bumps, 60 seeds) started at 23:56. Log
  ~/overnight/stress3b.log; ~/overnight/end3b.txt appears when it finishes. The first run (5 bumps) failed in the search
  (residual 1.4e-4). That is not a counterexample.
- Coverage: 85 numbered results have no proof review by any model (Paper 0: 25; I: 16; II: 11; III: 21; IV: 5; V: 7).
