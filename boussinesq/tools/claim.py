"""Claims of work in progress, shared between the AI models: notes/in-progress.md.

Before starting a piece of work that takes more than a few minutes (a proof, a review, a long check, edits to a paper),
claim it, so that another model working at the same time does not duplicate or overwrite it. Release it when done or
when the session ends. A claim older than 24 hours is shown as stale; anyone may remove a stale claim.

    python tools/claim.py                                    list the claims
    python tools/claim.py start Claude "review IV.2.3 proof" --files tex/bsq_4_scattering_embedded.tex
    python tools/claim.py done 3                             release claim 3
    python tools/claim.py done Claude                        release all of Claude's claims
"""

import argparse
import datetime
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "notes" / "in-progress.md"
HEAD = """# Work in progress

Managed by `python tools/claim.py` (see its docstring). One line per piece of work that a model has started and not
finished. Check it before starting work; claim before editing a paper or starting a long run; release when done. Times
are local to the computer that wrote them.

| Id | Model | Since | Work | Files |
|---|---|---|---|---|
"""


def load() -> list[list[str]]:
    if not FILE.exists():
        return []
    rows = []
    for line in FILE.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and cells[0].isdigit():
            rows.append(cells)
    return rows


def save(rows: list[list[str]]) -> None:
    FILE.write_text(HEAD + "".join(f"| {' | '.join(r)} |\n" for r in rows))


def show(rows: list[list[str]]) -> str:
    if not rows:
        return "no work in progress"
    now = datetime.datetime.now()
    out = []
    for r in rows:
        age = now - datetime.datetime.fromisoformat(r[2])
        mark = "  STALE (over 24 h)" if age > datetime.timedelta(hours=24) else ""
        out.append(f"#{r[0]} {r[1]}, since {r[2]} ({int(age.total_seconds() // 3600)} h): {r[3]}"
                   + (f" [files: {r[4]}]" if r[4] else "") + mark)
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")
    st = sub.add_parser("start")
    st.add_argument("model")
    st.add_argument("work")
    st.add_argument("--files", default="")
    dn = sub.add_parser("done")
    dn.add_argument("which", help="claim id, or a model name to release all its claims")
    args = ap.parse_args()
    rows = load()
    if args.cmd == "start":
        new_id = str(max([int(r[0]) for r in rows] + [0]) + 1)
        for r in rows:
            shared = set(re.split(r"[ ,]+", r[4])) & set(re.split(r"[ ,]+", args.files)) - {""}
            if shared:
                print(f"WARNING: claim #{r[0]} by {r[1]} covers {', '.join(sorted(shared))}: coordinate first.")
        rows.append([new_id, args.model, datetime.datetime.now().isoformat(timespec="minutes"),
                     args.work.replace("|", "/"), args.files])
        save(rows)
        print(f"claimed #{new_id}")
    elif args.cmd == "done":
        keep = [r for r in rows if r[0] != args.which and r[1].lower() != args.which.lower()]
        print(f"released {len(rows) - len(keep)} claim(s)")
        save(keep)
    print(show(load()))


if __name__ == "__main__":
    main()
