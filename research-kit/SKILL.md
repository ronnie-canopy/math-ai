---
name: research-kit
description: Shared tools and rules for the mathematics projects on this Mac. Use when checking a proof, formalizing in Lean, certifying a numerical claim, running a project's checks, or searching for earlier theorems.
---

# Research kit

Shared by the mathematics projects in `~/Documents/GitHub/math-ai`. A project's own AGENTS.md comes first where they differ. Commands use `K=~/Documents/GitHub/math-ai/research-kit/tools`.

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

## Which system for a long calculation

Choose before writing the script. Timings of 31 December 2026 are in [README.md](README.md#local-wolfram-evaluation).

| Calculation | First choice | Notes |
|---|---|---|
| Gröbner basis or number of solutions, modulo a prime | Singular, through `research-kit/environments/sage.sh` | 10 times faster than Wolfram, over 100 times faster than SymPy. Gives evidence, not a proof over Q |
| The same over the rationals | Wolfram Engine, `wolframscript -local` | The case with 12 unknowns took a minute; Singular had not finished after 200 s. SymPy is fine below about a second |
| Real roots, signs at roots, resultants, exact linear algebra, expansion, Bessel zeros | python-flint | 3 to 100 times faster than Wolfram, and its balls give certified bounds |
| Long ODE or transfer matrix loops in floating point | Julia | 12 times faster than Python over 58 Boussinesq checks, between 2 and 99 times for the slow ones. Little gain when the time goes into Fourier transforms, eigenvalues or quadrature. Not worth it below about 30 seconds, because of startup |
| Small symbolic identities | SymPy | Build large polynomials with `sympy.ring`, not `expand` |

- A proof uses an exact or certified result: Lean, FLINT or Arb, or an exact basis over Q. Floating point and modular counts only support it. Say in the paper which one was used.
- Public checks must run without Wolfram. Offer it as an option, as `groebner_count.py` in boussinesq does.
- Profile first. Slow SymPy scripts often spend their time in one call, and a change of library beats a change of language.
- Compare the answers of two systems before trusting a new port. Time startup separately from repeated calls, and say if other jobs were running.
- Before starting several checks together, set `PARALLEL=0`, since some scripts start their own pool of processes.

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
