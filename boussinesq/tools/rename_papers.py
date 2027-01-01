"""Rename the eight paper files to follow their titles (RD, 2026-12-19: "file names should follow paper names roughly").

Moves the .tex and .pdf files with git mv, removes the old *_no_status.pdf copies, and rewrites every reference to an
old name in the repository's text files (cross references in \\externaldocument, tools, check scripts, notes, ledger
state). notes/history.md and notes/draft-history.md keep the old names (dated history). Run with --dry-run first.
Run only when no other model holds a claim on a paper file (notes/in-progress.md).
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RENAME = [  # longest old names first, so that no old name is replaced inside a longer one
    # fourth step (RD, 2026-12-19: "does lax need to be in the file names?"): drop "lax", so every name is
    # bsq_<digit>_<topic>. Earlier steps: boussinesq_spectral_* -> boussinesq_* -> bsq_lax_i_* -> bsq_1_lax_* (see
    # notes/history.md and the README).
    ("bsq_3_lax_ergodic_density_of_states", "bsq_3_ergodic_density_of_states"),
    ("bsq_2_lax_floquet_three_point", "bsq_2_floquet_three_point"),
    ("bsq_4_lax_scattering_embedded", "bsq_4_scattering_embedded"),
    ("bsq_5_lax_recovery_nonuniqueness", "bsq_5_recovery_nonuniqueness"),
    ("bsq_1_lax_weyl_trace", "bsq_1_weyl_trace"),
]
KEEP = {"notes/history.md", "notes/draft-history.md", "tools/rename_papers.py"}
SKIP_DIRS = {".git", "references", "_build", ".lake", "ledger-snapshots", "__pycache__", ".venv"}
SUFFIXES = {".tex", ".md", ".py", ".sh", ".ps1", ".json", ".txt", ".toml", ".bib", ".html"}


def text_files():
    for p in ROOT.rglob("*"):
        rel = p.relative_to(ROOT)
        if p.is_file() and p.suffix in SUFFIXES and not (set(rel.parts) & SKIP_DIRS) and str(rel) not in KEEP:
            yield p


def main():
    dry = "--dry-run" in sys.argv
    pats = [(re.compile(re.escape(old) + r"(?![a-z])"), new) for old, new in RENAME]
    total = 0
    for p in text_files():
        s = p.read_text(encoding="utf-8")
        t, n = s, 0
        for pat, new in pats:
            t, k = pat.subn(new, t)
            n += k
        if n:
            total += n
            print(f"{n:4d}  {p.relative_to(ROOT)}")
            if not dry:
                p.write_text(t, encoding="utf-8")
    print("references:", total)
    for old, new in RENAME:
        for ext, folder in ((".tex", "tex"), (".pdf", "papers")):
            src, dst = ROOT / folder / (old + ext), ROOT / folder / (new + ext)
            assert src.exists() and not dst.exists(), (src, dst)
            print("git mv", src.name, dst.name)
            if not dry:
                subprocess.run(["git", "mv", str(src), str(dst)], cwd=ROOT, check=True)
        old_ns = ROOT / "papers" / (old + "_no_status.pdf")
        if old_ns.exists():
            print("remove", old_ns.name)
            if not dry:
                old_ns.unlink()


if __name__ == "__main__":
    main()
