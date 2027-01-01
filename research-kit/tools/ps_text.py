"""Extract the text of a PostScript file made by dvips, gzipped or not, one block per page.

For preprints that exist only as PostScript, such as Grebert, Guillot and Klopp, mp_arc 97-9
(https://web.ma.utexas.edu/mp_arc/c/97/97-9.ps.gz). The text comes out with many spaces between words missing and
with accents and symbols as octal codes, but statements of theorems can be read. Formulas are unreliable: check them
against a rendering of the page if they matter.

A downloaded file is untrusted: keep it in a folder of its own, outside the repository, and run
    python -I research-kit/tools/ps_text.py <file.ps or file.ps.gz> <out.txt>
Do not commit the paper or the extracted text (copyright of the authors and the publisher).
"""

import gzip
import re
import sys
from pathlib import Path


def extract(raw: bytes) -> str:
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    text = raw.decode("latin-1")
    start = text.find("%%EndProlog")
    body = text[start:] if start > 0 else text
    out: list[str] = []
    for line in body.split("\n"):
        if line.startswith("%%Page:"):
            out.append(f"\n\n===== {line.strip()} =====\n")
            continue
        parts: list[str] = re.findall(r"\(((?:[^()\\]|\\.)*)\)", line)
        if parts:
            out.append(" ".join(parts) if len("".join(parts)) < 4 else "".join(parts) + " ")
    return "".join(out)


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    raw = Path(sys.argv[1]).read_bytes()
    text = extract(raw=raw)
    Path(sys.argv[2]).write_text(text, encoding="utf-8")
    print(len(raw), "bytes read;", len(text), "characters of text")


if __name__ == "__main__":
    main()
