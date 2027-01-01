"""Local coordination for the heat trace project. Run with Python 3 on macOS or Linux."""
import argparse
import fcntl
import hashlib
import subprocess
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTES = ROOT / "notes"
CLAIMS = NOTES / "in-progress.md"
LOG = NOTES / "next-directions.md"
REVIEWS = NOTES / "review-ledger.md"
RUNS = NOTES / "check-runs.md"


def version(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()[:16]


def inputs():
    return version("tex/heat-trace-bound.tex") + "/" + version("python/check_heat.py")


def stamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def append(path, message):
    with path.open("a", encoding="utf-8") as out:
        out.write(f"\n## {stamp()} · {message.rstrip()}\n")


def entries(path):
    return path.read_text().split("\n## ")[1:]


def status():
    subprocess.run(["git", "status", "--short", "--branch", "--", "."], cwd=ROOT, check=False)
    print(CLAIMS.read_text().strip())
    print("\nCurrent paper", version("tex/heat-trace-bound.tex"))
    reviews = entries(REVIEWS)
    print("No reviews recorded." if not reviews else "Review history")
    for record in reviews:
        line = record.splitlines()[0]
        print("CURRENT" if line.endswith("@" + version("tex/heat-trace-bound.tex")) else "STALE", line)
    runs = entries(RUNS)
    if runs:
        last = runs[-1].splitlines()[0]
        print("Latest check" if last.endswith("@" + inputs()) else "STALE check", last)
    else:
        print("No checks recorded.")
    print("\nLatest handoffs")
    print("\n".join(entries(LOG)[-3:]))


def claim(args):
    lines = CLAIMS.read_text().splitlines()
    if args.cmd == "claim":
        files = set()
        for name in args.files:
            path = (ROOT / name).resolve().relative_to(ROOT)
            if not path.parts or any(c in str(path) for c in "|,\n"):
                raise SystemExit("Use individual project filenames without commas or pipes.")
            files.add(str(path))
        for line in lines:
            if line.startswith("| "):
                cells = [c.strip() for c in line.split("|")]
                if cells[1] != "ID" and files.intersection(cells[5].split(", ")):
                    raise SystemExit("Already claimed " + line)
        key = uuid.uuid4().hex[:10]
        lines.append(f"| {key} | {args.model} | {stamp()} | {args.task} | {', '.join(sorted(files))} |")
        print("Claimed", key)
    else:
        keep = [s for s in lines if not s.startswith(f"| {args.id} | {args.model} |")]
        if len(keep) != len(lines)-1:
            raise SystemExit("No matching claim for this model and ID.")
        lines = keep
    tmp = CLAIMS.with_suffix(".tmp")
    tmp.write_text("\n".join(lines)+"\n")
    tmp.replace(CLAIMS)


def check():
    before = inputs()
    python = ROOT.parent / ".venv.nosync/bin/python"  # shared by all projects in math-ai
    exe = str(python) if python.exists() and sys.prefix == sys.base_prefix else sys.executable
    result = subprocess.run([exe, "-E", "python/check_heat.py"], cwd=ROOT, capture_output=True, text=True)
    print(result.stdout, end="")
    print(result.stderr, file=sys.stderr, end="")
    ok = result.returncode == 0 and result.stdout.strip().endswith("ALL PASS") and inputs() == before
    verdict = "PASS" if ok else "FAIL or inputs changed"
    with lock():
        append(RUNS, f"{verdict} @{before}")
    if not ok:
        raise SystemExit(verdict)


def lock():
    # The ledger is append-only and never replaced. All writers lock the same inode.
    handle = REVIEWS.open("a")
    fcntl.flock(handle, fcntl.LOCK_EX)
    return handle


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="cmd")
    subs.add_parser("status")
    subs.add_parser("check")
    for cmd in ("claim", "done", "handoff", "review"):
        p = subs.add_parser(cmd)
        p.add_argument("model")
        if cmd == "claim":
            p.add_argument("task")
            p.add_argument("files", nargs="+")
        elif cmd == "done":
            p.add_argument("id")
        else:
            if cmd == "review":
                p.add_argument("version", help="Paper ID from status at the start of review")
                p.add_argument("verdict", choices=["OK", "ISSUES", "PARTIAL"])
            p.add_argument("message", help="Text or - for standard input")
    args = parser.parse_args()
    if args.cmd in (None, "status"):
        return status()
    if args.cmd == "check":
        return check()
    if any(c in args.model + getattr(args, "task", "") for c in "|\r\n"):
        parser.error("Model and task must fit on one line without pipes.")
    if args.cmd in ("review", "handoff"):
        message = (sys.stdin.read() if args.message == "-" else args.message).strip()
        if not message or any(s.startswith("## ") for s in message.splitlines()):
            parser.error("Supply an entry without second-level headings.")
    with lock():
        if args.cmd == "review":
            if version("tex/heat-trace-bound.tex") != args.version:
                raise SystemExit("Paper changed. Compare the changes before recording a review.")
            append(REVIEWS, f"{args.model} · {args.verdict} @{args.version}\n\n{message}")
        elif args.cmd == "handoff":
            append(LOG, f"{args.model}\n\n{message}")
        else:
            claim(args)


if __name__ == "__main__":
    main()
