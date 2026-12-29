"""Merge PDFs after tools/build.py, preserving cross-references within each paper."""
import ast
import re
from datetime import date
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from pypdf import PdfReader, PdfWriter
from pypdf.generic import Fit, NameObject

root = Path(__file__).resolve().parents[1]
papers = root / "papers"
guide = (root / "tex" / "reading-guide.tex").read_text()
titles = {
    "heat-trace-bound": "1. A dimension-uniform heat trace bound",
    "polya-boxes": "2. Rectangles and boxes",
    "berezin-volume-shift": "3a. A volume shift in the Berezin inequality",
    "eigenvalue-mean-shifts": "3b. Sharp shifts in dimensions two to six",
    "polya-low-eigenvalues": "4. Low eigenvalues in high dimension",
    "moving-domains": "5. Moving Dirichlet domains",
    "position-memory": "6. Weak fields and position memory",
    "gaussian-graphs-and-forests": "7. Gaussian inequalities on graphs",
    "ball-heat-low-dimensions": "8. Balls in dimensions one through four",
}
# Order and page counts come from the table in the reading guide.
rows = re.findall(r"\\texttt\{([a-z0-9-]+)\}\) & (\d+) &", guide)
assert {name for name, _ in rows} == set(titles), rows
sections = [("reading-guide", "Reading guide", None)]
sections += [(name, titles[name], int(count)) for name, count in rows]


def programs():
    """Python files named in the papers, with the project modules that they import."""
    text = "".join((root / "tex" / (name + ".tex")).read_text() for name, _, _ in sections)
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


def merge():
    writer = PdfWriter()
    writer.add_metadata({"/Title": "Nine drafts on Dirichlet eigenvalues and heat traces, prepared for Lotfi Hermi"})
    targets = []
    bookmarks = []
    for name, title, count in sections:
        reader = PdfReader(papers / (name + ".pdf"))
        offset = len(writer.pages)
        if count is not None and len(reader.pages) != count:
            raise ValueError("Update the page count in the reading guide for " + name)
        # Different TeX documents reuse destination names such as section.1.
        dest = reader.named_destinations
        for page in reader.pages:
            links = []
            for ref in page.get("/Annots", []):
                action = ref.get_object()["/A"]
                if action["/S"] == "/GoTo":
                    target = dest[action["/D"]]
                    links.append(offset + reader.get_destination_page_number(target))
                    action[NameObject("/D")] = target.dest_array
                else:
                    links.append(str(action["/URI"]))
            targets.append(links)
        writer.append(reader, import_outline=False)
        parent = writer.add_outline_item(title=title,page_number=offset)
        bookmarks.append((title,offset))
        def copy_outline(entries, owner):
            for entry in entries:
                if isinstance(entry,list):
                    copy_outline(entry,child)
                    continue
                index = offset + reader.get_destination_page_number(entry)
                child = writer.add_outline_item(title=entry.title,page_number=index,parent=owner,
                    fit=Fit.xyz(entry.get("/Left"),entry.get("/Top"),None))
                bookmarks.append((entry.title,index))
        copy_outline(reader.outline,parent)
    filename = papers / "reading-packet.pdf"
    writer.write(filename)
    pdf = PdfReader(filename)
    def walk(entries):
        for item in entries:
            if isinstance(item,list):
                yield from walk(item)
            else:
                yield item.title,pdf.get_destination_page_number(item)
    assert list(walk(pdf.outline)) == bookmarks
    print(len(bookmarks), "bookmarks verified")
    locations = {p.indirect_reference.idnum: i for i,p in enumerate(pdf.pages)}
    assert len(pdf.pages) == len(targets)
    for index, page in enumerate(pdf.pages):
        actual = []
        for ref in page.get("/Annots", []):
            action = ref.get_object()["/A"]
            if action["/S"] == "/GoTo":
                actual.append(locations[action["/D"][0].idnum])
            else:
                actual.append(str(action["/URI"]))
        assert actual == targets[index], (index,actual,targets[index])
        assert "??" not in page.extract_text()
    print(len(targets), "pages and", sum(map(len,targets)), "link targets checked")


def bundle():
    filename = root / "share" / "papers-and-checks.zip"
    filename.parent.mkdir(exist_ok=True)
    checks = programs()
    files = ["tools/build.py", "tools/packet.py"]
    files += ["tex/" + name + ".tex" for name, _, _ in sections]
    files += ["papers/" + name + ".pdf" for name, _, _ in sections]
    files += ["python/" + name + ".py" for name in checks]
    files += [str(p.relative_to(root)) for p in sorted((root / "lean").glob("*.lean"))]
    today = date.today()
    listing = "\n".join("    python3 python/" + name + ".py" for name in checks)
    with ZipFile(filename, "w", ZIP_DEFLATED) as z:
        for path in files:
            z.write(root / path, path)
        z.writestr("README.md", f"""# Nine drafts on Dirichlet eigenvalues and heat traces

Prepared for Lotfi Hermi, {today.day} {today:%B %Y}.
Start with papers/reading-guide.pdf. It lists the nine papers and says what to read first.
The drafts were developed with AI systems. No mathematician has reviewed them, and priority is open.

## Folders

- papers/ and tex/ hold the guide and the nine papers.
- python/ holds the programs named in the papers and the modules they import.
- lean/ holds the formal proofs. They need Lean 4 with Mathlib. The reading guide says what they assume.

## Running the programs

Use a virtual environment and keep assertions enabled.

    python3 -m pip install mpmath numpy scipy sympy python-flint pypdf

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
    merge()
    bundle()
