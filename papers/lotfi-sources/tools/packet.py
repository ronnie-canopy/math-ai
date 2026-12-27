"""Merge PDFs after tools/build.py, preserving cross-references within each paper."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject

root = Path(__file__).resolve().parents[1]
papers = root / "papers"
sections = [
    ("lotfi-review", "Reading guide", 1),
    ("heat", "Heat trace and transforms", 7),
    ("polya", "Pólya’s inequality", 14),
    ("riesz", "Riesz means and the ball", 10),
]
checks = ["check_heat", "check_riesz", "check_polya", "certify_airy",
          "certify_polya", "certify_power", "certify_larger", "certify_commutator"]


def merge():
    writer = PdfWriter()
    writer.add_metadata({"/Title": "Dirichlet eigenvalues and the heat trace | Review drafts for Lotfi Hermi"})
    targets = []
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
        writer.append(reader, outline_item=title)
    filename = papers / "lotfi-packet.pdf"
    writer.write(filename)
    pdf = PdfReader(filename)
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
    filename = papers / "lotfi-sources.zip"
    files = ["tools/build.py", "tools/packet.py"]
    files += ["tex/"+name+".tex" for name,_,_ in sections]
    files += ["papers/"+name+".pdf" for name,_,_ in sections]
    files += ["python/"+name+".py" for name in checks]
    with ZipFile(filename, "w", ZIP_DEFLATED) as z:
        for path in files:
            z.write(root / path, path)
        z.writestr("README.md", """# Dirichlet eigenvalues and the heat trace

Review drafts prepared for Lotfi Hermi, 25 December 2026.
Start with papers/lotfi-review.pdf and papers/heat.pdf. Each paper is also supplied in LaTeX.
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

Run these scripts from the extracted folder with assertions enabled. The first checks
the scalar inequalities for Theorem 6 of the Pólya paper. The next four cover the
Airy threshold and the explicit ranges in Theorems 3 through 5.

    python3 python/certify_commutator.py
    python3 python/certify_airy.py
    python3 python/certify_polya.py
    python3 python/certify_power.py
    python3 python/certify_larger.py

The following numerical checks provide additional diagnostics.

    python3 python/check_heat.py
    python3 python/check_polya.py
    python3 python/check_riesz.py

The programs do not certify the analytic proofs. In particular Theorem 6 gives no
explicit starting dimension for the constant 15/4.
""")
    with ZipFile(filename) as z:
        assert z.testzip() is None
        print(len(z.namelist()), "archive members verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    merge()
    bundle()
