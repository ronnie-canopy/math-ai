"""Compile selected papers or all three, keeping TeX intermediates out of the project."""
import argparse
import subprocess
from pathlib import Path
from shutil import copyfile
from subprocess import run
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "tex"
PAPERS = ROOT / "papers"


def build(name):
    with TemporaryDirectory() as directory:
        work = Path(directory)
        log = work / (name + '.log')
        for attempt in range(3):
            result = run(["pdflatex", "-halt-on-error", "-interaction=nonstopmode",
                 "-output-directory", str(work), str(SOURCES / (name + ".tex"))],
                cwd=SOURCES, check=False, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace')
            if result.returncode:
                print(result.stdout)
                result.check_returncode()
            output = log.read_text(errors="replace")
            if attempt and "rerun" not in output.lower().replace("rerunfilecheck", ""):
                break
        for line in output.splitlines():
            if "Warning" in line or "Overfull" in line:
                print(name, line)
        PAPERS.mkdir(exist_ok=True)
        copyfile(work / (name + ".pdf"), PAPERS / (name + ".pdf"))
        print(f"Built papers/{name}.pdf in {attempt + 1} passes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("papers", nargs="*", help="Paper stems, e.g. heat riesz")
    names = parser.parse_args().papers
    available = sorted(p.stem for p in SOURCES.glob("*.tex"))
    if set(names) - set(available):
        parser.error("Choose from " + ", ".join(available))
    for paper in names or available:
        build(paper)
