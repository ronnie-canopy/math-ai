"""Merge PDFs after tools/build.py, preserving cross-references within each paper."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from pypdf import PdfReader, PdfWriter
from pypdf.generic import Fit, NameObject

root = Path(__file__).resolve().parents[1]
papers = root / "papers"
sections = [
    ("lotfi-review", "Reading guide", 1),
    ("heat-trace-bound", "Heat trace and transforms", 7),
    ("polya-low-eigenvalues", "Pólya’s inequality", 18),
    ("berezin-volume-shift", "Riesz means and the ball", 10),
]
checks = ["check_heat", "check_riesz", "check_polya", "certify_airy",
          "certify_polya", "certify_power", "certify_larger", "certify_commutator", "certify_dimension",
          "certify_cones", "certify_cones_more"]


def merge():
    writer = PdfWriter()
    writer.add_metadata({"/Title": "Dirichlet eigenvalues and the heat trace | Review drafts for Lotfi Hermi"})
    targets = []
    bookmarks = []
    for name, title, count in sections:
        reader = PdfReader(papers / (name + ".pdf"))
        offset = len(writer.pages)
        if len(reader.pages) != count:
            raise ValueError("Update the reading guide for " + name)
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
    filename = papers / "lotfi-packet.pdf"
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
    filename = root / "share" / "lotfi-sources.zip"
    filename.parent.mkdir(exist_ok=True)
    files = ["tools/build.py", "tools/packet.py"]
    files += ["tex/"+name+".tex" for name,_,_ in sections]
    files += ["papers/"+name+".pdf" for name,_,_ in sections]
    files += ["python/"+name+".py" for name in checks]
    with ZipFile(filename, "w", ZIP_DEFLATED) as z:
        for path in files:
            z.write(root / path, path)
        z.writestr("README.md", """# Dirichlet eigenvalues and the heat trace

Review drafts prepared for Lotfi Hermi, version 3, 25 December 2026.
Start with papers/lotfi-review.pdf and papers/heat-trace-bound.pdf. Each paper is also supplied in LaTeX.
These AI-assisted drafts await external mathematical review and priority assessment.

## Reproducing the documents

From the extracted folder use Python 3 with a current TeX Live installation.

    python3 tools/build.py
    python3 tools/packet.py

The second command uses pypdf to build the bookmarked packet and check the PDF links.
The source archive contains the individual PDFs.

## Verification

Install the Python packages with the following command in a virtual environment.

    python3 -m pip install mpmath numpy scipy sympy python-flint pypdf

Run these scripts from the extracted folder with assertions enabled. They check the
numerical inequalities in Theorems 3 through 6 of the Pólya paper. certify_dimension.py
gives the starting dimensions in Theorem 6, and certify_cones.py and
certify_cones_more.py the cases in Section 9.

    python3 python/certify_commutator.py
    python3 python/certify_airy.py
    python3 python/certify_polya.py
    python3 python/certify_power.py
    python3 python/certify_larger.py
    python3 python/certify_dimension.py
    python3 python/certify_cones.py
    python3 python/certify_cones_more.py

The following numerical checks provide additional diagnostics.

    python3 python/check_heat.py
    python3 python/check_polya.py
    python3 python/check_riesz.py

The programs do not certify the analytic proofs.
""")
    with ZipFile(filename) as z:
        assert z.testzip() is None
        print(len(z.namelist()), "archive members verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    merge()
    bundle()
