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
    # second step (RD, 2026-12-19: "abbreviate to bsq"); the first step went from boussinesq_spectral_* and
    # boussinesq_0_curves_green_sigma to the boussinesq_* names on the left
    ("boussinesq_lax_iii_ergodic_density_of_states", "bsq_lax_iii_ergodic_density_of_states"),
    ("boussinesq_lax_ii_floquet_three_point", "bsq_lax_ii_floquet_three_point"),
    ("boussinesq_lax_iv_scattering_embedded", "bsq_lax_iv_scattering_embedded"),
    ("boussinesq_lax_v_recovery_nonuniqueness", "bsq_lax_v_recovery_nonuniqueness"),
    ("boussinesq_lax_i_weyl_trace", "bsq_lax_i_weyl_trace"),
    ("boussinesq_vii_odd_order_ergodic", "bsq_vii_odd_order_ergodic"),
    ("boussinesq_vi_ballistic_transport", "bsq_vi_ballistic_transport"),
    ("boussinesq_0_green_jacobi_inversion", "bsq_0_green_jacobi_inversion"),
]
KEEP = {"notes/history.md", "notes/draft-history.md", "tools/rename_papers.py"}
SKIP_DIRS = {".git", "literature", "_build", ".lake", "ledger-snapshots", "__pycache__", ".venv"}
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
        for ext in (".tex", ".pdf"):
            src, dst = ROOT / (old + ext), ROOT / (new + ext)
            assert src.exists() and not dst.exists(), (src, dst)
            print("git mv", src.name, dst.name)
            if not dry:
                subprocess.run(["git", "mv", src.name, dst.name], cwd=ROOT, check=True)
        old_ns = ROOT / (old + "_no_status.pdf")
        if old_ns.exists():
            print("remove", old_ns.name)
            if not dry:
                old_ns.unlink()


if __name__ == "__main__":
    main()
