# Working agreement for Claude and Codex

This folder contains local research notes for Lotfi Hermi. Label drafts as prepared for Lotfi Hermi without implying authorship or approval. Keep this project separate from the Boussinesq papers. Work locally. The [shared rules and folder layout](../AGENTS.md) for all projects in math-ai also apply. Commit, push, publish or contact anyone only when the user requests that action.

## Start here

1. Run `python3 tools/session.py` from this folder. Read [README.md](README.md), [the handoffs](notes/next-directions.md), [active claims](notes/in-progress.md) and [the review ledger](notes/review-ledger.md).
2. Inspect the relevant files and Git changes. The initial paper may be untracked, so read the source even if the diff is empty. Use the current paper ID printed by the tool when recording reviews.
3. Claim files before long work. The tool rejects overlapping file claims. For a read-only review use a separate report path so the author can still work on the paper. If the source changes, compare it again before submitting a verdict. Keep other collaborators’ work intact.

## Shared commands

Run these examples individually as appropriate. Use your own model name, Claude or Codex, and leave the entries of the other model intact. Replace PAPER_ID and CLAIM_ID with the values printed by the tool.

```sh
python3 tools/session.py claim Claude "Referee the heat trace proof" notes/claude-heat-review.md
python3 tools/session.py claim Codex "Revise the manuscript" tex/heat-trace-bound.tex papers/heat-trace-bound.pdf
python3 tools/session.py check
python3 tools/session.py review Claude PAPER_ID PARTIAL -
python3 tools/session.py handoff Claude -
python3 tools/session.py done Claude CLAIM_ID
```

The final dash accepts a multiline entry on standard input. Finish with Ctrl-D or supply a quoted message instead. Use one of OK, ISSUES or PARTIAL. Reserve OK for a completed review of the stated scope. Record the scope, equations checked, numbered concerns, evidence, outstanding questions and confidence. Link any longer report. Separate the mathematical verdict from the literature assessment. A changed paper ID marks earlier reviews stale. A change to the paper or checker marks the last check stale.

The status and coordination commands use the Python standard library on macOS or Linux. The numerical checker uses mpmath. The runner uses an active Python virtual environment or the shared math-ai environment when available. A numerical pass does not certify a proof.

## Shared tools

For Lean, certified numerics, Sage, Julia and theorem search read `~/Documents/GitHub/math-ai/research-kit/SKILL.md`. Check the Lean files with `python3 ~/Documents/GitHub/math-ai/research-kit/tools/lean_check.py lean/*.lean zeta/lean/*.lean`. Run a group of scripts with `python3 ~/Documents/GitHub/math-ai/research-kit/tools/run_checks.py python WORD`. Keep using tools/session.py for claims, reviews and the recorded heat check.

Faster options for the coupled ball comparison. Use Julia for new cell-by-cell interval sweeps. It took about 3 s where the Python program took 23 to 26 s in flat dimensions 15 and 16. Python is still fine for short checks and exact algebra, and Arb is the same C library from either language.

- `~/Documents/GitHub/math-ai/.venv.nosync/bin/python python/check_coupled_ritz.py` tests the form for every row of weights in all geometries in about 16 s. Floating point, not a proof. Run it first on new weights, before a full interval run.
- `julia --startup-file=no -t 4 python/check_flat_coupled.jl [dimensions]` is a second interval verification of the flat cases, dimensions 4 to 16, in about 14 s.
- `julia --startup-file=no -t 8 python/check_spherical_coupled.jl [dimensions] [quick]` is a second interval verification of the sphere theorem, dimensions 4 to 14, in about 4.5 min. `quick` takes about 15 s. It needs `check_flat_coupled.jl` and reads its rows and weights from `check_spherical_coupled.py`.
- `julia --startup-file=no -t 8 python/check_hyperbolic_coupled.jl [dimensions] [quick]` is a second interval verification of the hyperbolic theorem, dimensions 4 to 20, in about 3.5 min. `quick` takes about 5 s. It needs the two Julia files above and reads its rows and weights from `check_hyperbolic_coupled.py`.
- Split long runs into independent parts and run them at the same time. The full Python runs take about 51 min on spheres and 19 min in hyperbolic space.

## File locations

The folder layout is in the [shared rules](../AGENTS.md#folder-layout), with details in the README.md table. Keep current sources in tex/, PDFs in papers/, earlier manuscript versions in archive/, checks in python/ and formal proofs in lean/. Keep notes/ for Markdown. The zeta drafts are set aside in zeta/ with the same folders inside. Avoid new files. Put new results in an existing draft and append reviews to the note under review. If a new file is needed, link it from README.md or from the draft or note it supports in the same change. Use project-relative paths for claims and run commands from the project root. The build tool runs pdfLaTeX two or three times in temporary storage.

## Research and editing

- Treat the manuscript as a candidate proof pending independent review. Reconstruct the critical steps from the definitions. Look for counterexamples, incorrect scaling and hidden regularity assumptions. State which parts you could not verify.
- Keep dimension-uniform optimality distinct from fixed-dimensional optimality. Report a literature match with a direct source, page or equation number and the exact scope of the overlap. A search with no match leaves priority open.
- Use tex/heat-trace-bound.tex as the source of truth. After an edit run the checker and build with `python3 tools/build.py heat-trace-bound`. Inspect the PDF and the log for warnings or overflow. Update the README if the result or status changes.
- Preserve the original review and append a response when an issue is fixed. Use the tool for shared records so simultaneous writes are serialized. Work claims coordinate collaborators and do not lock files against manual edits.

## Finish

Append a handoff naming the recipient, what changed, checks run, unresolved issues and the next concrete task. Release only your own claims by ID. Run the status command again. Leave a concise report for Lotfi Hermi with links to the changed files.
