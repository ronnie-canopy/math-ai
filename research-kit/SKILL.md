---
name: research-kit
description: Shared tools and rules for the mathematics projects on this Mac. Use when checking a proof, formalizing in Lean, certifying a numerical claim, running a project's checks, or searching for earlier theorems.
---

# Research kit

Shared by the mathematics projects in `~/Documents/GitHub/math-ai`. A project's own CLAUDE.md or AGENTS.md comes first where they differ. Commands use `K=~/Documents/GitHub/math-ai/research-kit/tools`.

## Which tool

| Task | Use |
|---|---|
| Algebra, inequalities, limits in a proof | Lean, then `python3 $K/lean_check.py FILE.lean` |
| A numerical inequality used in a proof | Interval arithmetic with python-flint |
| Exploring, or a second opinion | mpmath, SciPy, SymPy |
| Period matrices, algebraic curves | Sage or Julia, see `research-kit/environments/README.md` |
| All checks in a folder | `python3 $K/run_checks.py FOLDER [WORD]` |
| Text of a PostScript preprint | `python3 -I $K/ps_text.py FILE.ps.gz OUT.txt` |
| Earlier theorems | Read the closest papers and trace citations. Then zbMATH, OpenAlex, arXiv and `python3 $K/theorem_search.py` |

Python is `~/Documents/GitHub/math-ai/.venv.nosync/bin/python`. Lean 4.33.0 with Mathlib is in `research-kit/lean`. The boussinesq project has its own Lean folder at the same version, because its files import each other, and reads the same Mathlib. For those files set `RESEARCH_LEAN_PROJECT` to `boussinesq/lean`. Upgrade both together.

## Lean

- State what Mathlib lacks as a hypothesis of the theorem, never as an `axiom`. List these hypotheses beside the result.
- Check that each hypothesis is true as stated and that together they can hold.
- Tie a definition to Mathlib's own object when possible. For example, prove that the ball defined by a formula has volume one.
- End the file with `#print axioms`. Accept only propext, Classical.choice and Quot.sound.
- While drafting, split a long file and compile the parts in parallel, with earlier results stubbed by `sorry`. Compile the whole file without `sorry` at the end.
- Before importing someone else's formal proof, compare versions, definitions and quantifiers, and run `#print axioms` on the declaration used.
- A compiled file proves the statement as written. Someone still has to compare it with the paper.

## Certified numerics

- Enclose the quantity itself. A float that agrees to many digits is not a bound.
- Treat the ends of an infinite range by hand and the compact middle by subdivision, using monotonicity.
- Include a case that must fail, and compare the constants with a second library.
- Raise the precision when a ball unexpectedly contains zero. Bessel functions of large order lose many digits.
- Keep assertions on. Never run with `-O`.

## Literature

- Read a theorem in its source before citing it. Give the page or equation number.
- Quote what a paper claims, neither more nor less.
- Only published statements go to an outside search service.
- Search for the conclusion and for a hypothesis separately. Then trace citations both ways from the nearest paper.
- Test recall with a paper you know is relevant. An empty search does not establish priority.

## Records

- Keep the verdict on the mathematics separate from the verdict on priority.
- Say what was not checked. An AI review is not independent human review.
- Claim files before long work, and leave a handoff naming the next task.
