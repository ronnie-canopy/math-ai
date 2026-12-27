"""Compile Lean files against the shared Mathlib and report sorry and axioms.

python3 lean_check.py FILE.lean [FILE.lean ...]

Uses the Lean project in RESEARCH_LEAN_PROJECT, by default ../lean in this kit. For files that
import a project's own modules, set it to that project's Lean folder. Add '#print axioms Name' lines to a file to have its axioms listed.
"""
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PROJECT = Path(os.environ.get("RESEARCH_LEAN_PROJECT", Path(__file__).resolve().parents[1] / "lean"))
STANDARD = {"propext", "Classical.choice", "Quot.sound"}


def check(path):
    start = time.time()
    try:
        run = subprocess.run(["lake", "env", "lean", str(path)], cwd=PROJECT, capture_output=True,
                             text=True, timeout=600)
    except subprocess.TimeoutExpired:
        return path, False, ["timed out after 600 s"], time.time() - start
    out = run.stdout + run.stderr
    notes = [s[:300] for s in out.splitlines() if "error" in s]
    if "declaration uses" in out and "sorry" in out:
        notes.append("contains sorry")
    listed = re.findall(r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", out)
    extra = {a.strip() for _, axioms in listed for a in axioms.split(",") if a.strip()} - STANDARD
    if extra:
        notes.append("extra axioms: " + ", ".join(sorted(extra)))
    ok = run.returncode == 0 and not notes
    notes.append(f"axioms printed for {len(listed)} results" if listed else "no '#print axioms' lines")
    return path, ok, notes, time.time() - start


def main():
    files = [Path(a).resolve() for a in sys.argv[1:]]
    if not files or any(not f.is_file() for f in files):
        raise SystemExit(__doc__)
    if not (PROJECT / "lean-toolchain").exists():
        raise SystemExit(f"No Lean project at {PROJECT}. Set RESEARCH_LEAN_PROJECT.")
    with ThreadPoolExecutor(3) as pool:       # each process maps all of Mathlib
        results = list(pool.map(check, files))
    for path, ok, notes, seconds in results:
        print("PASS" if ok else "FAIL", path.name, f"{seconds:.0f}s", "; ".join(notes))
    if not all(r[1] for r in results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
