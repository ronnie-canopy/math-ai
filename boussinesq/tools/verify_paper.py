"""Run the indexed checks for one paper in an extracted verification supplement."""

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    manifest = root / "SHA256SUMS"
    if not manifest.is_file():
        sys.exit("Run verify_paper.py from an extracted verification.zip supplement.")
    if not __debug__:
        sys.exit("Checks require assertions. Disable Python optimization.")
    verified = set()
    for row in manifest.read_text().splitlines():
        digest, name = row.split("  ", 1)
        path = (root / name).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            sys.exit(f"Missing or invalid file: {name}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            sys.exit(f"Checksum mismatch: {name}")
        verified.add(name)
    if "papers.json" not in verified:
        sys.exit("Missing paper index in manifest.")
    papers = json.loads((root / "papers.json").read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", choices=sorted(papers), type=str.lower)
    args = parser.parse_args()
    scripts = papers[args.paper]
    if not scripts or not verified.issuperset(scripts):
        sys.exit("Incomplete paper index or manifest.")
    for name in scripts:
        path = root / name
        print(f"Running {name}", flush=True)
        result = subprocess.run([sys.executable, path.name], check=False, cwd=path.parent)
        if result.returncode:
            sys.exit(f"Failed: {name} (exit {result.returncode})")
    print(f"Paper {args.paper} passed all {len(scripts)} selected checks.")


if __name__ == "__main__":
    main()
