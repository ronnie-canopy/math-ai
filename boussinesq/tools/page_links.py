"""Correct the page in links such as [VII.5.3](papers/bsq_7_odd_order.pdf#page=39),
from the .aux files of the last build.

    python tools/page_links.py FILE.md ... [--write]

The number in the link text decides: "VII.5.3" names the paper, a bare "5.3" is a number of the paper linked to.
Links whose text has no number are left alone. Numbers that the paper does not have are listed.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NUMERAL = {"1": "I", "2": "II", "3": "III", "4": "IV", "5": "V", "6": "VI", "7": "VII", "8": "VIII", "9": "IX",
           "10": "X", "11": "XI", "12": "XII"}
PAPER = {NUMERAL[m[1]]: p.stem for p in (ROOT / "tex").glob("bsq_*.tex") if (m := re.match(r"bsq_(\d+)_", p.name))
         and m[1] in NUMERAL}
LABEL = re.compile(r"\\newlabel\{(?:thm|prop|lem|cor|rem)[^}]*\}\{\{([0-9.]+)\}\{(\d+)\}")
LINK = re.compile(r"\[([^\]]*)\]\(((?:\.\./)*papers/)(bsq_[a-z0-9_]+)\.pdf#page=(\d+)\)")


def pages():
    out = {}
    for aux in (ROOT / "tools" / "_build").glob("bsq_*.aux"):
        for m in LABEL.finditer(aux.read_text()):
            out.setdefault((aux.stem, m[1]), m[2])
    return out


def main():
    known = pages()
    for name in (a for a in sys.argv[1:] if a != "--write"):
        text, changed = Path(name).read_text(), 0

        def repair(m, name=name):
            nonlocal changed
            q = re.search(r"(?<![A-Z.])([IVX]+)\.(\d+\.\d+)", m[1])
            bare = re.search(r"\d+\.\d+", m[1])
            if not q and not bare:
                return m[0]
            paper, number = (PAPER.get(q[1], m[3]), q[2]) if q else (m[3], bare[0])
            if (paper, number) not in known:
                print(f"{name}: no such number: {m[0][:120]}")
                return m[0]
            new = f"[{m[1]}]({m[2]}{paper}.pdf#page={known[paper, number]})"
            changed += new != m[0]
            return new

        text = LINK.sub(repair, text)
        print(f"{name}: {changed} links {'changed' if '--write' in sys.argv else 'to change'}")
        if "--write" in sys.argv:
            Path(name).write_text(text)


if __name__ == "__main__":
    main()
