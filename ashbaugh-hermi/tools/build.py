"""Compile selected papers or all of them, keeping TeX intermediates out of the project.

Papers live in tex/ and papers/. The zeta drafts set aside live in zeta/tex and zeta/papers.
"""
import argparse
import subprocess
from pathlib import Path
from shutil import copyfile
from subprocess import run
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = [ROOT, ROOT / "zeta"]


def sources():
    """Map each paper name to its project folder."""
    return {p.stem: folder for folder in FOLDERS for p in sorted((folder / "tex").glob("*.tex"))
            if p.stem not in {"reading-guide", "reading-packet"}}


def build(name, folder):
    tex, pdf = folder / "tex", folder / "papers"
    with TemporaryDirectory() as directory:
        work = Path(directory)
        log = work / (name + '.log')
        for attempt in range(3):
            result = run(["pdflatex", "-halt-on-error", "-interaction=nonstopmode",
                 "-output-directory", str(work), str(tex / (name + ".tex"))],
                cwd=tex, check=False, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace')
            if result.returncode:
                print(result.stdout)
                result.check_returncode()
            output = log.read_text(errors="replace")
            if attempt and "rerun" not in output.lower().replace("rerunfilecheck", ""):
                break
        for line in output.splitlines():
            if "Warning" in line or "Overfull" in line:
                print(name, line)
        pdf.mkdir(exist_ok=True)
        copyfile(work / (name + ".pdf"), pdf / (name + ".pdf"))
        print(f"Built {(pdf / name).relative_to(ROOT)}.pdf in {attempt + 1} passes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("papers", nargs="*", help="Paper stems, e.g. heat-trace-bound moving-domains")
    names = parser.parse_args().papers
    available = sources()
    if set(names) - set(available):
        parser.error("Choose from " + ", ".join(available))
    for paper in names or available:
        build(paper, available[paper])
