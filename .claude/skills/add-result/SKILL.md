---
name: add-result
description: Add a new theorem, proposition, lemma or example to one of the seven papers in this repository (paper 0, one of the spectral Parts I to V, or the velocity note, file VI), with its check script, status note, README and notes entries, build and page review. Use whenever a new mathematical result, a new part of a result, or a new numerical test of a result goes into a .tex file here.
---

# Adding a result to a paper

Follow these steps in order. Each one has been skipped at least once before, at a cost.

## 1. Before writing

- Search `notes/history.md` and the status notes of the paper for the topic: it may be done, refuted or listed as open.
- Decide where it goes. **Put it at the end of a section or subsection so that no existing number changes**; if a number
  must change, update every reference in all seven papers, the README's renumbering table and the notes. A result that
  belongs in another spectral paper goes there; references between them are written `Theorem~III.\ref{III-thm:chiral}`.
- Notation: x-derivatives as subscripts (`q_{1,x}`, `p_x`); check that a new symbol is not already used nearby (the overloaded
  symbols are listed in `notes/history.md`, "Review of all three papers").

## 2. The check script, first

- `spectral/checks/check_<topic>.py` or `checks/check_<topic>.py`, with a docstring that states what is tested, against what,
  and the traps met; a `main()` and an `if __name__ == "__main__":` guard; asserts with tolerances, and `ALL PASS` at the end.
- Prefer exact arithmetic (sympy, python-flint); otherwise mpmath or numpy with a stated tolerance that sits below the
  working precision.
- Test the general formula on a case with a closed form (free operator, constant coefficients, the decaying soliton, genus
  one, Lame) **and** on a case with no closed form (coefficients from the differential equation alone). Where a published
  special case exists (Schroedinger, second order), test that too.
- Use `spectral/checks/lax3.py` for zeta_+, xi_0, G_0, the equation in jets, monodromy, Floquet solutions, B and G_H.
- Read `notes/numerical-traps.md` first. Long runs: `parallel.pmap`, or the Mac mini (`literature/mac-share.md`).
- Run it from its own folder; record the run time.

## 3. The text

- Statement, then proof. No claim of novelty unless the most likely source was read (CLAUDE.md, "Do not overstate").
- **No citation from memory**: look the reference up (Simon's papers: `https://math.caltech.edu/SimonPapers/<n>.pdf`;
  arXiv; publishers' pages), cite theorem or equation numbers you have seen, and add the entry to the bibliography **in
  alphabetical order** by surname, then year. If the source cannot be read, the status note says so, and the entry goes in
  the list of unchecked citations at the end of `notes/literature.md`.
- A status note (`\begin{status}`) after the result: "Proved above; added on <date>", what the script tests with the
  numbers it prints, what is not tested, the literature read and not read, "Novelty not checked" where that is so.
- Add the result to the list of results in the paper's introduction.

## 4. Records

- `README.md`: a row in the table of checks (script, statement, how, run time).
- `notes/history.md`: a session note under the right heading: the request in RD's words, what was added (label and number),
  how it was tested, what is left open, traps met.
- `CLAUDE.md`: only if the short summaries there change (the state of the papers, open questions, what is new).
- A new trap goes into `notes/numerical-traps.md`; a checked citation into `notes/literature.md`.

## 5. Build and look

- `sh tools/build_pdf.sh <paper>` (or no argument for all of them): "Problems reported by LaTeX: none" is required. Fix
  overfull boxes (usually a display that is too wide: split it).
- Render the changed pages: find them with pypdf, then `gs -q -sDEVICE=png16m -r90 -dFirstPage=N -dLastPage=M -o <scratchpad>/p%d.png <pdf>`,
  and read the images.
- `python tools/tex2html.py <paper>.tex <scratchpad>/<paper>.html`: no leftover commands.
- `ruff check --fix .` from the repository root (never `ruff format`).
- `python tools/run_checks.py <words>` for the scripts that import the changed modules.

## 6. Report

- Tell RD what was added, the numbers, what was not checked, and that nothing is committed until asked.
