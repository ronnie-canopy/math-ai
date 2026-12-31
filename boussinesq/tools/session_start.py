"""Run first in every session, by every AI model: what changed, who is working on what, what needs attention.

    python tools/session_start.py

Prints, read-only (it changes no file):
  1. git: branch, uncommitted files, commits not pushed;
  2. work in progress claimed by a model (notes/in-progress.md, tools/claim.py);
  3. the last entry of the handoff log (notes/next-directions.md);
  4. the review ledger (tools/ledger.py): new, renumbered and changed results, open issues;
  5. checks whose inputs changed since their last recorded PASS, and recorded failures (notes/check-runs.json).
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))


def sh(*cmd: str) -> str:
    return subprocess.run(cmd, check=False, cwd=ROOT, capture_output=True, text=True).stdout.rstrip()


def head(title: str) -> None:
    print(f"\n=== {title} ===")


def main() -> None:
    head("1. git")
    print(sh("git", "status", "--short", "--branch", "--", "."))
    ahead = sh("git", "log", "--oneline", "@{u}..HEAD", "--", ".")
    print("commits not pushed:", ahead if ahead else "none")
    print("last commit:", sh("git", "log", "-1", "--format=%h %ad %s", "--date=short", "--", "."))

    head("2. work in progress (tools/claim.py)")
    import claim

    print(claim.show(claim.load()))

    head("3. last handoff entry (notes/next-directions.md)")
    text = (ROOT / "notes" / "next-directions.md").read_text()
    log = text.split("## Handoff log", 1)[-1]
    entries = re.split(r"\n(?=### )", log)
    last = entries[-1].strip() if len(entries) > 1 else "(no entries)"
    lines = last.splitlines()
    print("\n".join(lines[:25]) + (f"\n... ({len(lines) - 25} more lines)" if len(lines) > 25 else ""))

    head("4. review ledger (tools/ledger.py)")
    print(sh(sys.executable, "tools/ledger.py"))
    ledger = (ROOT / "notes" / "review-ledger.md").read_text()
    open_lines = [m.group(1) for m in re.finditer(r"^### (#\d+ .*\bOPEN\b.*)$", ledger, re.MULTILINE)]
    print(f"open issues ({len(open_lines)}):")
    for line in open_lines:
        print("  " + line[:170])

    head("5. checks (tools/run_checks.py)")
    import run_checks

    record = run_checks.load_record()
    stale = run_checks.stale(run_checks.all_scripts())
    failed = [k for k, v in record.items() if v.get("status") != "PASS"]
    never = [s for s in stale if str(s.relative_to(ROOT)) not in record]
    print(f"{len(record)} scripts recorded; {len(stale)} stale ({len(never)} never recorded)")
    for s in stale:
        if s not in never:
            print("  stale:", s.relative_to(ROOT))
    for k in failed:
        print(f"  last run {record[k].get('status')}: {k} ({record[k].get('date')})")
    print("run them with: python tools/run_checks.py --stale [--skip-slow]")

    head("reminders")
    print("claim work before starting it: python tools/claim.py start <model> '<work>' --files <files>")
    print("after editing a paper: python tools/ledger.py --update; record reviews in notes/review-ledger.md")
    print("at the end: release claims (tools/claim.py done <model>), add a handoff log entry; commit only when RD asks")


if __name__ == "__main__":
    main()
