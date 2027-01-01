"""Run the check scripts of the papers and report PASS/FAIL with run times.

Usage (from the repository root):
    python tools/run_checks.py                  # every check_*.py in python/, and the self-test of lax3.py
    python tools/run_checks.py ergodic sheets   # only scripts whose name contains one of these words
    python tools/run_checks.py --jobs 3 --timeout 1800 --skip-slow
    python tools/run_checks.py --julia         # the checks that can use Julia, see notes/julia-transfer.md

Each script runs in its own folder (the scripts import each other), with the Python interpreter that runs this file.
A script passes if it exits with status 0. Several scripts use all cores themselves (python/parallel.py), so
the default number of simultaneous scripts is small. The table is printed and written to tools/_build/checks.txt.

Every run is also recorded in notes/check-runs.json (shared between the AI models; committed): status, seconds, date,
commit, and a hash of the script together with the local modules it imports (recursively, from its own folder). A check
whose inputs have not changed since its last PASS need not be run again; `python tools/run_checks.py --stale` runs only
the others, and tools/session_start.py lists them. Run checks through this script, not directly, so that the run is
recorded.
"""

import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = [ROOT / "python"]
# Scripts that take more than about five minutes in Python when other work is running (skipped with --skip-slow).
# With --julia only the two without a Julia path stay slow: check_continuum_velocity.py, check_conjecture3_certified.py.
SLOW = {"check_zero_laws.py", "check_cell_stress.py", "check_continuum_velocity.py", "check_qp_coexistence.py",
        "check_control.py", "check_ergodic_odd.py", "check_conjecture3_certified.py", "check_kotani_odd.py",
        "check_sum_rules.py", "check_ergodic.py"}


RECORD = ROOT / "notes" / "check-runs.json"
JULIA_FILES = ("transfer_worker.jl", "BoussinesqTransfer.jl", "RandomCells.jl", "dop853_table.jl")


def inputs(script: Path) -> list[Path]:
    """The script and the local modules it imports, recursively (modules in its own folder)."""
    seen, todo = [], [script]
    while todo:
        p = todo.pop()
        if p in seen or not p.exists():
            continue
        seen.append(p)
        for mod in re.findall(r"^\s*(?:from|import)\s+([A-Za-z_][A-Za-z0-9_]*)", p.read_text(), re.MULTILINE):
            q = p.parent / f"{mod}.py"
            if q.exists():
                todo.append(q)
    return sorted(seen)


def input_hash(script: Path, julia: bool = False) -> str:
    h = hashlib.sha256()
    for p in inputs(script):
        h.update(p.name.encode() + p.read_bytes())
    if julia:
        for name in JULIA_FILES:
            h.update(name.encode() + (script.parent / name).read_bytes())
    return h.hexdigest()[:16]


def load_record() -> dict:
    return json.loads(RECORD.read_text()) if RECORD.exists() else {}


def stale(scripts: list[Path], julia: bool = False) -> list[Path]:
    """Scripts whose inputs changed since their last PASS, or that never passed on record."""
    rec = load_record()
    result = []
    for p in scripts:
        entry = rec.get(str(p.relative_to(ROOT)), {})
        if julia:
            entry = entry.get("julia", {})
        if entry.get("pass_hash") != input_hash(p, julia):
            result.append(p)
    return result


def commit() -> str:
    out = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=False)
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "."], cwd=ROOT, capture_output=True, text=True,
                           check=False)
    return out.stdout.strip() + ("+uncommitted" if dirty.stdout.strip() else "")


def all_scripts() -> list[Path]:
    return sorted(p for f in FOLDERS for p in [*f.glob("check_*.py"), *f.glob("lax3.py")])


def run(script: Path, timeout: float, julia: bool = False) -> tuple[Path, str, float, str]:
    env = os.environ.copy()
    env.pop("BSQ_TRANSFER", None)
    if julia:
        env.update(BSQ_TRANSFER="julia", PARALLEL="0")
    start = time.perf_counter()
    try:
        out = subprocess.run([sys.executable, script.name], cwd=script.parent, capture_output=True, text=True,
                             timeout=timeout, check=False, env=env)
        logs = ROOT / "tools" / "_build" / ("julia" if julia else "python")
        logs.mkdir(parents=True, exist_ok=True)
        (logs / (script.stem + ".log")).write_text(out.stdout + out.stderr)
        status = "PASS" if out.returncode == 0 else f"FAIL ({out.returncode})"
        text = (out.stdout + out.stderr).strip().splitlines()
        last = text[-1] if text else ""
    except subprocess.TimeoutExpired:
        status, last = "TIMEOUT", ""
    return script, status, time.perf_counter() - start, last[:90]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("words", nargs="*", help="run only scripts whose name contains one of these")
    ap.add_argument("--jobs", type=int)
    ap.add_argument("--julia", action="store_true",
                    help="use Julia in the checks that import julia_transfer.py, one job by default")
    ap.add_argument("--timeout", type=float, default=3600)
    ap.add_argument("--skip-slow", action="store_true")
    ap.add_argument("--stale", action="store_true",
                    help="only scripts whose inputs changed since their last recorded PASS")
    ap.add_argument("--list-stale", action="store_true", help="list them and exit")
    args = ap.parse_args()
    if args.jobs is None:
        args.jobs = 1 if args.julia else 3

    scripts = all_scripts()
    if args.julia:
        scripts = [p for p in scripts if p.with_name("julia_transfer.py") in inputs(p)]
        if args.words and not any(w in p.name for w in args.words for p in scripts):
            ap.error("no supported Julia check matches the requested filters")
    if args.stale or args.list_stale:
        scripts = stale(scripts, args.julia)
        if args.list_stale:
            print("\n".join(str(p.relative_to(ROOT)) for p in scripts) or "no stale checks")
            return 0
    if args.words:
        scripts = [p for p in scripts if any(w in p.name for w in args.words)]
    if args.skip_slow:
        scripts = [p for p in scripts if p.name not in SLOW]
    # longest first, so that the slow scripts do not start last
    scripts.sort(key=lambda p: p.name not in SLOW)
    print(f"running {len(scripts)} scripts, {args.jobs} at a time", flush=True)

    rows, results = [], {}
    previous = load_record() if args.julia else {}
    comparisons = []
    hashes = {p: input_hash(p, args.julia) for p in scripts}  # before the run, to detect concurrent edits
    with ThreadPoolExecutor(args.jobs) as pool:
        for script, status, secs, last in pool.map(lambda p: run(p, args.timeout, args.julia), scripts):
            rel = script.relative_to(ROOT)
            baseline = previous.get(str(rel), {})
            comparison = ""
            if status == baseline.get("status") == "PASS" and baseline.get("seconds"):
                seconds = baseline["seconds"]
                comparison = f"  | recorded Python {seconds:.1f} s ({seconds/secs:.1f}x)"
                comparisons.append((seconds, secs))
            rows.append(f"{status:12} {secs:8.1f} s  {rel}  | {last}{comparison}")
            print(rows[-1], flush=True)
            results[str(rel)] = (status, secs, last, hashes[script])
    rec = load_record()  # reread: another model may have written meanwhile
    when, head = datetime.datetime.now().isoformat(timespec="minutes"), commit()
    for rel, (status, secs, last, h) in results.items():
        entry = rec.setdefault(rel, {})
        if args.julia:
            entry = entry.setdefault("julia", {})
        entry.update({"status": status, "seconds": round(secs, 1), "date": when, "commit": head, "last_line": last})
        if status == "PASS":
            entry.update({"pass_hash": h, "pass_date": when, "pass_commit": head})
    RECORD.write_text(json.dumps(dict(sorted(rec.items())), indent=1) + "\n")
    failed = [r for r in rows if not r.startswith("PASS")]
    summary = f"{len(rows) - len(failed)} of {len(rows)} passed"
    if comparisons and len(comparisons) == len(rows):
        old, new = map(sum, zip(*comparisons, strict=True))
        summary += f" | summed times: recorded Python {old:.1f} s, Julia backend {new:.1f} s ({old/new:.1f}x)"
    out = ROOT / "tools" / "_build" / "checks.txt"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(sorted(rows, key=lambda r: r.split("  ")[-1]) + ["", summary]) + "\n")
    print(summary)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
