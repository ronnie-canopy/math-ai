"""Bundle the nine individual papers and their checks in a ZIP archive."""
import ast
import re
from datetime import date
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
papers = (
    "heat-trace-bound",
    "polya-boxes",
    "berezin-volume-shift",
    "eigenvalue-mean-shifts",
    "polya-low-eigenvalues",
    "moving-domains",
    "position-memory",
    "gaussian-graphs-and-forests",
    "ball-heat-low-dimensions",
)


def programs():
    """Python files named in the papers, with the project modules that they import."""
    text = "".join((root / "tex" / (name + ".tex")).read_text() for name in papers)
    text = text.replace(r"\_", "_").replace(r"\allowbreak", "").replace(r"\-", "")
    names = set(re.findall(r"[A-Za-z0-9_]+(?=\.py\b)", text))
    todo, found = list(names), set()
    while todo:
        name = todo.pop()
        if name in found:
            continue
        found.add(name)
        for node in ast.walk(ast.parse((root / "python" / (name + ".py")).read_text())):
            modules = [a.name for a in node.names] if isinstance(node, ast.Import) else \
                [node.module] if isinstance(node, ast.ImportFrom) and node.module else []
            todo += [m for m in modules if (root / "python" / (m + ".py")).exists()]
    for lean in re.findall(r"[A-Za-z0-9_]+\.lean\b", text):
        assert (root / "lean" / lean).exists(), lean
    return sorted(found)


def bundle():
    filename = root / "share" / "papers-and-checks.zip"
    filename.parent.mkdir(exist_ok=True)
    checks = programs()
    files = ["tools/build.py", "tools/packet.py"]
    files += ["tex/" + name + ".tex" for name in papers]
    files += ["papers/" + name + ".pdf" for name in papers]
    files += ["python/" + name + ".py" for name in checks]
    files += [str(p.relative_to(root)) for p in sorted((root / "lean").glob("*.lean"))]
    today = date.today()
    listing = "\n".join("    python3 python/" + name + ".py" for name in checks)
    with ZipFile(filename, "w", ZIP_DEFLATED) as z:
        for path in files:
            z.write(root / path, path)
        z.writestr("README.md", f"""# Nine drafts on Dirichlet eigenvalues and heat traces

Prepared for Lotfi Hermi, {today.day} {today:%B %Y}.

The drafts were developed with AI systems. No mathematician has reviewed them, and priority is open.

## Folders

- papers/ and tex/ hold the nine papers.
- python/ holds the programs named in the papers and the modules they import.
- lean/ holds the formal proofs. They need Lean 4 with Mathlib.

## Running the programs

Use a virtual environment and keep assertions enabled.

    python3 -m pip install mpmath numpy scipy sympy python-flint

Some of these programs take several minutes.

{listing}

They check the numerical steps named in the papers. They do not certify the analytic proofs.

## Rebuilding the documents

With a current TeX Live installation:

    python3 tools/build.py
    python3 tools/packet.py
""")
    with ZipFile(filename) as z:
        assert z.testzip() is None
        print(len(z.namelist()), "archive members verified,", len(checks), "programs")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    bundle()
