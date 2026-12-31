# Templates for every AI model working here

Copy and fill in these templates. The house rules are in CLAUDE.md and in `.claude/skills/add-result/SKILL.md`, and they
apply to every model. These templates only save retyping and keep the records the same shape, so the tools can read them.

## 1. Check script (`spectral/checks/check_<topic>.py` or `checks/check_<topic>.py`)

```python
"""Part <N>, <Theorem/Proposition> <number> (`<label>`): <what is claimed, in one line>.

Tested against: <closed-form case (free operator, constant coefficients, soliton, genus one, Lame)>, and
<a case with no closed form>. Published special case: <Schroedinger / second order, with its reference>, or none.
Arithmetic: <exact (sympy, python-flint) / mpmath at N digits / numpy with tolerance T, and why T is safe>.
Traps met: <see notes/numerical-traps.md, or new ones, which also go there>.
Run time: <seconds> on RD's Mac.
"""

from lax3 import ...  # shared core: zeta_+, xi_0, G_0, jets, monodromy, Floquet, B, G_H


def closed_form_case():
    ...
    assert abs(err) < tol, err
    print(f"closed form: error {err:.1e}")


def general_case():
    ...


def main():
    closed_form_case()
    general_case()
    print("ALL PASS")  # tools/run_checks.py records the last line printed


if __name__ == "__main__":
    main()
```

Run it through `python tools/run_checks.py <word>`, not bare, so that the run is recorded in
`notes/check-runs.json`. If it runs longer than a minute, add it to `SLOW` in `tools/run_checks.py`.

## 2. Status note (after the result in the `.tex` file)

```latex
\begin{status}
Proved above; added on <date> by <model> (<at RD's request / as a follow-up of ...>). Tested by
\texttt{check\_<topic>.py} in \texttt{spectral/checks}: <what is compared with what, the numbers it prints>.
Not tested: <...>. Literature read: <papers, with theorem numbers seen>. Not read: <papers, and why>.
<Novelty not checked. / The closest published result is ..., which ...>
<Reviewed by <model> on <date>: see notes/review-ledger.md.>
\end{status}
```

## 3. Review ledger entry (`notes/review-ledger.md`, Reviews cell of the row with the result's label)

```
<Model>, <date>, <proof/statement/check/citations/numerics>: <OK/MINOR/GAP/ERROR/PARTIAL> (<commit or "uncommitted">)
```

Never put a bare `|` inside a ledger cell (write `abs(x)`); if you also wrote the result, say `author model`. Raise each issue as `### #<n> · <labels> · raised by <model>, <date> · OPEN` in the issue log, with what is wrong,
where (equation or line of the proof) and what would repair it. Close an issue by changing OPEN to RESOLVED or WITHDRAWN,
and add a line saying who closed it and how. Do not delete issues. After editing a paper, run `python tools/ledger.py --update`.

## 4. Handoff log entry (end of `notes/next-directions.md`)

```markdown
### <date> · <Model (version)>, <short title>

- **Changed:** <files; results by label and number>.
- **Checked:** <scripts run through tools/run_checks.py, builds, pages looked at>.
- **Reviewed:** <ledger rows updated, verdicts>.
- **Unverified:** <what the next model should not take on trust>.
- **Next step:** <one recommendation>.
```

Release your claims before you finish: `python tools/claim.py done <Model>`.
