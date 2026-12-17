"""Run the check scripts of the three papers and report PASS/FAIL with run times.

Usage (from the repository root):
    python tools/run_checks.py                  # every check_*.py in checks/ and spectral/checks/, and the self-test of lax3.py
    python tools/run_checks.py ergodic sheets   # only scripts whose name contains one of these words
    python tools/run_checks.py --jobs 3 --timeout 1800 --skip-slow

Each script runs in its own folder (the scripts import each other), with the Python interpreter that runs this file.
A script passes if it exits with status 0. Several scripts use all cores themselves (spectral/checks/parallel.py), so
the default number of simultaneous scripts is small. The table is printed and written to tools/_build/checks.txt.
"""

import argparse
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = [ROOT / "checks", ROOT / "spectral" / "checks"]
# Scripts that take more than about five minutes on an M-series Mac (skipped with --skip-slow).
SLOW = {"check_trace_odd.py", "check_trace_periodic.py", "check_trace_nonconstant.py", "check_divisor.py",
        "check_background.py", "check_resolvent_coeffs.py"}


def run(script: Path, timeout: float) -> tuple[Path, str, float, str]:
    start = time.perf_counter()
    try:
        out = subprocess.run([sys.executable, script.name], cwd=script.parent, capture_output=True, text=True,
                             timeout=timeout, check=False)
        status = "PASS" if out.returncode == 0 else f"FAIL ({out.returncode})"
        text = (out.stdout + out.stderr).strip().splitlines()
        last = text[-1] if text else ""
    except subprocess.TimeoutExpired:
        status, last = "TIMEOUT", ""
    return script, status, time.perf_counter() - start, last[:90]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("words", nargs="*", help="run only scripts whose name contains one of these")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--timeout", type=float, default=3600)
    ap.add_argument("--skip-slow", action="store_true")
    args = ap.parse_args()

    scripts = sorted(p for f in FOLDERS for p in [*f.glob("check_*.py"), *f.glob("lax3.py")])
    if args.words:
        scripts = [p for p in scripts if any(w in p.name for w in args.words)]
    if args.skip_slow:
        scripts = [p for p in scripts if p.name not in SLOW]
    # longest first, so that the slow scripts do not start last
    scripts.sort(key=lambda p: p.name not in SLOW)
    print(f"running {len(scripts)} scripts, {args.jobs} at a time", flush=True)

    rows = []
    with ThreadPoolExecutor(args.jobs) as pool:
        for script, status, secs, last in pool.map(lambda p: run(p, args.timeout), scripts):
            rel = script.relative_to(ROOT)
            rows.append(f"{status:12} {secs:8.1f} s  {rel}  | {last}")
            print(rows[-1], flush=True)
    failed = [r for r in rows if not r.startswith("PASS")]
    summary = f"{len(rows) - len(failed)} of {len(rows)} passed"
    out = ROOT / "tools" / "_build" / "checks.txt"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(sorted(rows, key=lambda r: r.split("  ")[-1]) + ["", summary]) + "\n")
    print(summary)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
