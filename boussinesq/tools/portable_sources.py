"""Assemble separate TeX source packages after tools/build_pdf.sh.

Resolve companion references at the numbers in the current build. This removes
the need for another manuscript's aux files, preserving attribution in print.
With names such as "christoffel" only those packages are written.
"""

import os
import re
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent.parent


def portable(source):
    body = re.sub(r"\\begin\{status\}.*?\\end\{status\}", "", source.read_text(), flags=re.DOTALL)
    body = re.sub(r"(?m)^[ \t]*%.*\n", "", body)
    # Keep escaped percentages and TeX's suppression of end-of-line spaces.
    body = re.sub(r"(?m)(?<!\\)((?:\\\\)*)%.*$", r"\1%", body)
    if not all(model in body for model in ("Claude", "ChatGPT/Codex")):
        raise ValueError(f"Missing AI disclosure in {source.name}")
    labels = {}
    for prefix, name in re.findall(r"\\externaldocument\[(.*?)\]\{(.*?)\}", body):
        aux = Path(os.getenv("BSQ_BUILD", ROOT / "tools" / "_build")) / (name + ".aux")
        if not aux.stat().st_size or aux.stat().st_mtime < (ROOT / "tex" / (name + ".tex")).stat().st_mtime:
            raise ValueError(f"Rebuild {name} before exporting")
        for key, number in re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux.read_text()):
            labels[prefix + key] = number
    body = re.sub(r"\\externaldocument\[.*?\]\{.*?\}\n", "", body)
    body = re.sub(r"\\(eqref|ref)\{((?:P0|R|[IVX]+)-[^}]+)\}",
                  lambda m: ("({})" if m[1] == "eqref" else "{}").format(labels[m[2]]), body)
    body = re.sub(r"(?m)^\\(?:newif\\ifdraftnotes|ifdefined\\nostatus|ifdraftnotes).*?\n", "", body)
    body = body.replace(r"\usepackage{xr-hyper}", "")
    citations = {k for group in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", body)
                 for k in group.split(",")}
    missing = citations.difference(re.findall(r"\\bibitem\{([^}]+)\}", body))
    if missing:
        raise ValueError(f"Missing bibliography entries in {source.name}: {missing}")
    return re.sub(r"\n{3,}", "\n\n", body).encode()


def main():
    folder = ROOT / "share"
    folder.mkdir(exist_ok=True)
    for title, papers in [("lead", ["lead"]), ("transport", ["6"]), ("curves", ["0", "0r"]),
                          ("scattering", ["4"]), ("multiplicity", ["11"]),
                          ("christoffel", ["christoffel_1_*.tex"])]:
        if sys.argv[1:] and title not in sys.argv[1:]:
            continue
        sources = {}
        for number in papers:
            paper, = (ROOT / "tex").glob("lead_1_*.tex" if number == "lead" else number if "*" in number
                                         else f"bsq_{number}_*.tex")
            sources[paper.name] = portable(paper)
        with ZipFile(folder / (title + "-tex.zip"), "w") as archive:
            for filename, body in sources.items():
                archive.writestr(ZipInfo(filename), body, compress_type=ZIP_DEFLATED)
            if title == "curves":
                for name in ("fig_curve.png", "fig_green.png"):
                    archive.writestr(ZipInfo(name), (ROOT / "tex" / name).read_bytes(), compress_type=ZIP_DEFLATED)
            if title == "christoffel":
                name = "fig_christoffel.png"
                archive.writestr(ZipInfo(name), (ROOT / "tex" / name).read_bytes(), compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    main()
