"""Run a project's check scripts in parallel, each in its own process.

python3 run_checks.py FOLDER [WORD ...] [--jobs 4] [--timeout 300]

Runs check_*.py, certify_*.py and verify_*.py in FOLDER whose names contain one of the words.
PASS means exit status 0. That shows the script's assertions held, not that a theorem is proved.
"""
import argparse
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PYTHON = Path(__file__).resolve().parents[2] / ".venv.nosync/bin/python"  # shared by all projects in math-ai


def run(path, timeout):
    start = time.time()
    exe = str(PYTHON) if PYTHON.exists() else sys.executable
    env = {**os.environ, "OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "1"}
    env.pop("PYTHONOPTIMIZE", None)           # keep assertions on
    try:
        r = subprocess.run([exe, path.name], cwd=path.parent, env=env, capture_output=True, text=True,
                           timeout=timeout)
        state, tail = ("PASS" if r.returncode == 0 else "FAIL"), (r.stderr if r.returncode else r.stdout)
    except subprocess.TimeoutExpired:
        state, tail = "TIMEOUT", ""
    return path.name, state, time.time() - start, (tail.strip().splitlines() or [""])[-1][:110]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("folder", type=Path)
    p.add_argument("words", nargs="*")
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--timeout", type=int, default=300)
    a = p.parse_args()
    files = sorted(f.resolve() for kind in ("check", "certify", "verify") for f in a.folder.glob(kind + "_*.py")
                   if not a.words or any(w in f.name for w in a.words))
    if not files:
        raise SystemExit("No matching scripts.")
    with ThreadPoolExecutor(a.jobs) as pool:
        rows = list(pool.map(lambda f: run(f, a.timeout), files))
    for name, state, seconds, tail in rows:
        print(f"{state:8}{seconds:6.1f}s  {name}  {tail}")
    bad = [r for r in rows if r[1] != "PASS"]
    print(f"{len(rows) - len(bad)} of {len(rows)} passed")
    if bad:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
