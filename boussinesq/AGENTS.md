# AGENTS.md: Boussinesq curves, Green's functions and sigma functions

These are the working rules for every AI model. Read README.md first. It says what each file is and how to run things. The [shared rules and folder layout](../AGENTS.md) of math-ai also apply. Then read [notes/project-guide.md](notes/project-guide.md) for the state of each paper, what is new and what is known, and the open questions.

## Session checklist for every AI model (RD, 2026-12-18)

RD works with several AI models in turn (Claude, ChatGPT/Codex and others). These files and tools connect them:

- **Start.** Run `python tools/session_start.py`. It shows git state and unpushed commits, the work in progress claimed by
  another model, the last handoff entry, the ledger report (new, renumbered or changed results; open issues), and stale
  checks. Then read [notes/next-directions.md](notes/next-directions.md) (directions at the top, log at the end) and
  review the last model's uncommitted work (`git diff`) before building on it.
- **During.** Before a long piece of work, claim it: `python tools/claim.py start <Model> "<work>" --files <files>`
  ([notes/in-progress.md](notes/in-progress.md)). Run checks through `python tools/run_checks.py <words>` (or `--stale`),
  so that each run is recorded in `notes/check-runs.json`. After editing a paper, run `python tools/ledger.py --update`.
  It marks reviews of changed results STALE and the results that use them CHECK. `python tools/deps.py <label>` shows
  what a result uses and what uses it.
  `python tools/ledger.py --coverage` (`-v` for the list) shows which results lack a current independent review;
  `python tools/ledger.py --diff <label>` shows what changed since a STALE review (snapshots from 2026-12-19 on), so a
  re-review can start from the diff.
- **Reviews.** Record every review in [notes/review-ledger.md](notes/review-ledger.md), as a referee would: a verdict for
  the proof, statement, check, citations or numerics; numbered issues; originality and value with a confidence; and the
  literature still needed. Rows are keyed by LaTeX label, so they survive renumbering. Never rewrite another model's entries.
- **New results.** Follow `.claude/skills/add-result/SKILL.md`. Templates for check scripts, status notes, ledger entries
  and handoff entries are in [notes/templates.md](notes/templates.md).
- **End.** Release claims (`python tools/claim.py done <Model>`). Add a dated entry to the handoff log: who worked, what
  changed (files, labels and numbers), what was checked and how, what is unverified, the next step. Keep the directions at
  its top current. Do not overwrite another model's entry. Commit or push only when RD asks.

## What this is

- A draft mathematics paper by Ronnie Dickson (RD), written with Claude in December 2026. It follows up RD's two
  1999 papers with Fritz Gesztesy and Karl Unterkofler on the Boussinesq hierarchy (Math. Nachr. 198, 51-108, and
  Rev. Math. Phys. 11, 823-879, arXiv:solv-int/9809004).
- It is personal work. It has nothing to do with RD's employer or its data. Keep its files out of any work folder.
- The repository is private: https://github.com/ronnie-canopy/math-ai (folder boussinesq). Nothing has been posted publicly. On 2026-12-15 RD
  emailed the two PDFs to Lotfi Hermi, now a professor, for a first opinion. They were graduate students together:
  Mark Ashbaugh was Lotfi's PhD supervisor and Fritz Gesztesy was RD's. Lotfi works mostly with Mark Ashbaugh on
  eigenvalue problems for Laplacians, and also with Fritz, so he is not an expert on the novelty question for paper 2
  himself; he has library access to MathSciNet and to paywalled papers. On 2026-12-17 Lotfi told RD that he had sent a draft
  to Fritz Gesztesy (which version is not recorded here; the 2026-12-15 PDFs had none of Theorems III.2.3 to III.2.5). Fritz
  had always planned a third volume of Gesztesy-Holden, "Soliton Equations and Their Algebro-Geometric Solutions", on
  Boussinesq-type hierarchies. RD decides when anything else is shared.

## Rules for working here

- **Concise papers** (RD, 2026-12-19: "the papers should not be verbose for the sake of it"). Cut known arguments to a
  citation plus the changes they need. Move long literature comparisons to status notes or notes/. Keep "not read" remarks out of
  the main text (notes/unread-sources.md). Archive removed passages in notes/draft-history.md.
- **Write self-contained text** (RD: "who is their? These comments are not self contained"). Name people and papers
  in full, in the paper, in commit messages and in replies. Not "their conjecture" but "Conjecture 3 of Bernatska and
  Skrypnyk (arXiv:2507.19179)".
- **Do not overstate what is new.** RD asked three times whether the paper is new work or a survey. The list under
  "What is new, and what is known" in [the project guide](notes/project-guide.md) is the current answer. Before adding a claim of novelty, read the paper
  that is most likely to contain it. If it cannot be read, word the claim cautiously and record the source in
  [notes/unread-sources.md](notes/unread-sources.md): RD (2026-12-19) wants no "not read" remarks in the main text of the papers.
- **Validate against known results in the literature** (RD, 2026-12-15: "that adds confidence to output"). Where a
  method or formula has a special case that is already published (second-order operators, Lame, free or constant
  coefficients, the examples of other papers), test the code on that case too, and say so in the status note.
- **Every formula in the paper is backed by a script** in `python/`, or the README says it is not. A new formula
  gets a check before it goes in. Prefer exact rational arithmetic to floating point.
- **The `.tex` file is the source of truth.** On the Mac the PDF is built with LaTeX by `sh tools/build_pdf.sh`, which
  must report no overfull boxes or undefined references (RD, 2026-12-19: one PDF per paper and no status notes in it;
  they stay in the `.tex` source for `tools/ledger.py`, and the review state is in notes/). On Windows `tools/build_pdf.ps1` builds it through HTML.
  After a build, look at the pages that changed.
- RD's Mac has LaTeX (TeX Live 2026); the `.tex` compiles cleanly with `latexmk` (first done 2026-12-15). Keep the
  HTML converter in `tools/` working too: it understands only the commands the paper uses, and prints any command it
  did not understand.
- **Shared tools (2026-12-27).** Theorem search, a Lean checker, Sage, Julia and the guidance for them are in
  `~/Documents/GitHub/math-ai/research-kit`. Read its `SKILL.md`. [notes/shared-tools.md](notes/shared-tools.md) lists what moved.
- Python: on Windows `C:\venvs\BaseVenv\Scripts\python.exe`; on RD's Mac the environment shared by math-ai
  `~/Documents/GitHub/math-ai/.venv.nosync/bin/python` (it has python-flint for the certified checks). Lint with
  `ruff check --fix`. Never run `ruff format`. For others, `pyproject.toml` and `uv.lock` one folder up fix the versions:
  `uv sync`, then `uv run python ...` (README, "Checks"). A new third-party import goes into `pyproject.toml`, then `uv lock`.
- Papers by other authors go in `references/`, which Git ignores (publishers' copyright). Never commit them.
- Text copied from a PDF can be unreadable when the fonts are encoded oddly. The Russian original of Buchstaber,
  Enolskii and Leykin (2000) was like this: split it into one-page PDFs and read the pages as images.

- **Check citations; do not cite from memory.** A reference, theorem number or statement of another paper goes into a
  draft only after it was read in the paper, or in a paper that quotes it (then say so). If neither is possible, the status
  note says what was not checked, and notes/unread-sources.md lists it; the main text does not. The record is in `notes/literature.md`.
- **Adding a result** follows the project skill `add-result` (`.claude/skills/add-result/SKILL.md`): statement and proof,
  check script, status note, introduction, README, notes, build, pages looked at, lint.
- Checks: `python tools/run_checks.py` runs all of them in parallel (`--skip-slow`, or words to select scripts). The shared
  numerical core of the spectral checks is `python/lax3.py` (zeta_+, xi_0, G_0, the equation in jets, monodromy,
  Floquet solutions, B, G_H by two methods); `python lax3.py` tests it against closed forms. Use it in new scripts. Read
  `notes/numerical-traps.md` before writing a check.
- Commit or push only when RD asks.

## Notation of the paper

- `L_3 = d^3 + q_1 d + (1/2) q_1' + q_0`. `P_m` commutes with it, `m = 3n + 1` or `3n + 2`. An operator carries its order
  as a subscript (`L_p`, `P_m` for general orders, `L_3`, `P_m`, `P_r`); a bare `P` is a point of the curve (2026-12-17).
- Curve: `F(z, y) = y^3 + S_m(z) y - T_m(z) = 0`. Genus `g = m - 1`. Weights: `z` has 3, `y` has `m`.
- `J` is the matrix of `P_m` on the jets `(psi, psi', psi'')` of solutions of `L_3 psi = z psi`. `F(z, y) = det(y - J)`.
- The gaps are the positive integers that are not of the form `3a + mb`. For a gap `k`, `phi_k` is the monomial of
  weight `2g - 1 - k`, and `du_k = -phi_k dz / F_y`.
- The Green's function on the diagonal is `(F_m y + alpha_m) / F_y`, and `F_m y + alpha_m` is the (1,3) entry of
  `adj(y - J)`.
- `D(x)` is the divisor of zeros of the Baker-Akhiezer function, `D*(x)` that of the adjoint equation.

- Spectral papers: `H = i L_3` with `q_0 = i p`, `q_1`, `p` real; `z = -i lambda`; `zeta_+` the cube root of `-i lambda` with
  `|arg| <= pi/6`; `xi_0` the xi-function of `i d^3` (5/6 for `lambda > 0`, 1/6 for `lambda < 0`); `B` the Lagrange form of
  Lemma I.2.2, signature (1, 2); `D(lambda)` the perturbation determinant of Part IV. In the `.tex` files x-derivatives are
  subscripts (`q_{1,x}`, `p_x`, `psi_x`); primes are kept for functions of one variable, vectors, matrices and `B(u, v)'`.
  IV.2.7 and IX.3.2 (#186) propose exact finite symmetric spectra with p zero and nonnegative q_1, and the order under separate budgets. No positive universal product bound survives the certified example after IV.2.2.
  Scripts and older notes write `q_1'`.

## Where the detail is

- `notes/history.md`: every session note up to 2026-12-16, word for word (what was proved when, how it was tested, the
  literature read for each result, the old list of next steps). Search it before redoing anything.
- `notes/literature.md`: what is new and what is known for the first paper; the citations checked on 2026-12-16 and those
  still unchecked.
- `notes/numerical-traps.md`: slips that cost time before.
- `README.md`: files, how to build and run, the tables of checks. `notes/renumbering.md`: old and new numbers of every split.
- `references/` (git-ignored, Mac only): papers by other authors; `references/web/` holds open-access copies fetched by
  Claude; `references/mac-share.md` describes the Mac mini.

## Moving between computers

- Mac (main): Python `~/Documents/GitHub/math-ai/.venv.nosync/bin/python`, LaTeX through `sh tools/build_pdf.sh`, pages rendered with
  `gs`. Mac mini for parallel runs: see `references/mac-share.md` (the mini keeps its own `~/Documents/GitHub/.venv.nosync`; rsync excluding `.git`, `.venv`, `references`).
- Windows: Python `C:\venvs\BaseVenv\Scripts\python.exe` (python-flint 0.9.0 installed), PDFs through `tools\build_pdf.ps1`,
  pages through `tools\page_shots.py`. The working copy is CRLF there.
- Run the scripts in `python/` from inside that folder (they import each other); `ruff check` from the root.
- Claude's memory folder is local to each computer; everything else needed is in the repository.
