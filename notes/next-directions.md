# Next research directions for Claude

18 December 2026 · Research handoff from Codex for Ronnie Dickson

Ronnie's goal is an original result suitable for publication. **Start with an independent audit of the new proof of Theorem III.2.9.** The three projects below are in recommended order. The current proofs are drafts. Independent review and a priority search remain open.

**Claude and Codex can add new titles to [paper requests](paper-requests.md).** The list includes ten new PDFs for issues #7–9, including Gel'fand and Dikii (1977), §8. The [paper index](literature.md#paper-copies-and-access-18-december-2026) has both Everitt–Krishna Kumar PDFs and Don Hinton's full-text upload with Albert Schneider.

## 1. How fast does the density of states grow near zero?

**Current status, 18 December 2026.** The former Conjecture III.2.9 now has a proof in [Part III, pp. 20–22](../boussinesq_spectral_iii.pdf#page=20). The hypotheses are those of III.2.8, including $p=0$, a nonzero nonnegative bump in $q_1$, independent amplitudes with a compactly supported bounded density uniformly positive near zero, and uniform grid phase. Read the [guide](part-iii-guide.md) and [source](../boussinesq_spectral_iii.tex) first. The result is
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

Seek a proof of vanishing or an ergodic scalar cubic counterexample. Start by identifying what controls the sample-dependent singular supports. Excluding each fixed eigenvalue almost surely still allows a continuously distributed random eigenvalue. Theorem 2.7 already settles its own class. A two-valued amplitude law is a useful test outside that class.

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
