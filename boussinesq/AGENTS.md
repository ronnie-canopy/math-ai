# AGENTS.md

This project's working rules are in [CLAUDE.md](CLAUDE.md). They apply to every AI model, not only Claude. So do the [shared rules](../CLAUDE.md) of math-ai.
Read it and README.md first. Python on RD's Mac: `~/Documents/GitHub/math-ai/.venv.nosync/bin/python` (or `uv run python`).

## Session checklist (RD, 2026-12-18; the same list is at the top of CLAUDE.md)

RD works with several AI models in turn. These files and tools connect them:

- **Start.** Run `python tools/session_start.py`. It shows git state, work claimed by another model, the last
  handoff entry, the review-ledger report (new, renumbered or changed results; open issues), and stale checks. Then read
  [notes/next-directions.md](notes/next-directions.md) (directions at the top, log at the end) and review the last
  model's uncommitted work (`git diff`) before building on it.
- **During.** Claim long work first: `python tools/claim.py start <Model> "<work>" --files <files>`
  ([notes/in-progress.md](notes/in-progress.md)). Run checks through `python tools/run_checks.py <words>` (or
  `--stale`), so that each run is recorded in `notes/check-runs.json`. After editing a paper, run
  `python tools/ledger.py --update` to mark affected reviews STALE or CHECK. `python tools/deps.py <label>` shows what a
  result uses and what uses it.
  `python tools/ledger.py --coverage` (`-v` for the list) shows which results lack a current independent review;
  `python tools/ledger.py --diff <label>` shows what changed since a STALE review (snapshots from 2026-12-19 on), so a
  re-review can start from the diff.
- **Reviews.** Record every review in [notes/review-ledger.md](notes/review-ledger.md), as a referee would: verdicts,
  numbered issues, and originality and value with a stated confidence. Rows are keyed by LaTeX label, so they survive
  renumbering. Never rewrite another model's entries.
- **New results.** Follow [.claude/skills/add-result/SKILL.md](.claude/skills/add-result/SKILL.md). It is written for
  Claude but binds every model: check script first, status note, introduction, README, notes, build, pages looked at,
  lint. Templates are in [notes/templates.md](notes/templates.md).
- **End.** Release claims (`python tools/claim.py done <Model>`). Add a dated handoff log entry (what changed, what was
  checked, what is unverified, the next step). Commit or push only when RD asks.

Shared tools (2026-12-27): theorem search, a Lean checker, Sage and Julia are in `~/Documents/GitHub/math-ai/research-kit`. Read its
`SKILL.md`. [notes/shared-tools.md](notes/shared-tools.md) lists what moved from here.

Lint with `ruff check --fix .` and never run `ruff format`. Do not cite from memory. Do not overstate novelty.

Writing the papers (RD, 2026-12-19): no verbosity for its own sake. Known arguments get a citation plus the changes they need;
long literature dictionaries go to status notes or notes/. No dates, process history or "not read" remarks in the main text.
Unread sources go in [notes/unread-sources.md](notes/unread-sources.md), and removed passages in notes/draft-history.md.
PDFs (RD, 2026-12-19): one PDF per paper, never with status notes. `sh tools/build_pdf.sh` always omits them (no
`*_no_status.pdf` copies); status notes stay in the `.tex` source for `tools/ledger.py`, and review state lives in notes/.
