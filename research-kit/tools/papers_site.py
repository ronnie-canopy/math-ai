"""Build the public website of all papers, from README.md and the papers/ and tex/ folders.

    python3 research-kit/tools/papers_site.py OUTDIR

GitHub runs this on every push (.github/workflows/pages.yml). Standard library only. Each paper gets a page with its
summary, abstract and PDF, and sitemap.xml lists the pages for search engines. A new paper needs a line in README.md.
"""
import html
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://ronnie-canopy.github.io/math-ai/"
REPO = "https://github.com/ronnie-canopy/math-ai"
DATE = "2026/12/31"
AUTHORS = {"boussinesq": "Ronnie Dickson", "ashbaugh-hermi": None}
NOTE = ("Written with the AI models Claude and ChatGPT/Codex. The models have checked each other's work. "
        "No person has reviewed the proofs, and some results may already be known.")
ACCENTS = {"'": "\u0301", "`": "\u0300", '"': "\u0308", "^": "\u0302", "~": "\u0303", "H": "\u030b", "c": "\u0327",
           "v": "\u030c"}
STYLE = """body{font:17px/1.55 Georgia,serif;max-width:44rem;margin:2rem auto;padding:0 1rem;color:#1c1c1c;background:#fff}
h1{font-size:1.6rem;line-height:1.25}h2{font-size:1.2rem;margin-top:2.2rem}a{color:#0b4f8a}li{margin:.5rem 0}
.note{border-left:3px solid #999;padding-left:.8rem;color:#444}mjx-container{overflow-x:auto;max-width:100%}
@media(prefers-color-scheme:dark){body{background:#161616;color:#e6e6e6}a{color:#8cc4ff}.note{color:#bbb}}"""


def braces(text, start):
    """The content of the group that opens at start, and the position after it."""
    depth = 0
    for i in range(start, len(text)):
        if text[i] == "\\":
            continue
        if text[i] in "{}" and text[i-1] != "\\":
            depth += 1 if text[i] == "{" else -1
            if depth == 0:
                return text[start+1:i], i+1
    raise ValueError("unbalanced braces")


def command(text, name):
    m = re.search(r"\\" + name + r"\s*(\[[^\]]*\])?\s*(?=\{)", text)
    return braces(text, m.end())[0] if m else ""


def macros(text):
    found = {}
    for m in re.finditer(r"\\(?:re)?newcommand\*?\s*\{?\\([A-Za-z]+)\}?\s*(?:\[(\d)\])?\s*(?=\{)", text):
        body = braces(text, m.end())[0]
        found[m[1]] = [body, int(m[2])] if m[2] else body
    for m in re.finditer(r"\\DeclareMathOperator(\*?)\s*\{\\([A-Za-z]+)\}\s*(?=\{)", text):
        found[m[2]] = r"\operatorname" + m[1] + "{" + braces(text, m.end())[0] + "}"
    return found


def prose(t):
    t = re.sub(r"\\(['`\"^~]|[Hcv](?=\s*\{|\s))\s*(?:\{\\?([A-Za-z])\}|\\?([A-Za-z]))",
               lambda m: unicodedata.normalize("NFC", (m[2] or m[3])+ACCENTS[m[1]]), t)
    t = re.sub(r"\\(?:emph|textit|textbf|textup)\{([^{}]*)\}", r"\1", t)
    t = re.sub(r"~?\\cite(?:\[[^\]]*\])?\{[^}]*\}", "", t)
    t = t.replace("\\\\", " ").replace("\\ ", " ").replace("~", " ").replace("---", "\u2014").replace("--", "\u2013")
    return re.sub(r"\\([&%#_])", r"\1", t)


def convert(t):
    """Prose becomes plain text. Formulas stay in TeX for MathJax."""
    t = re.sub(r"(?<!\\)%.*", "", t)
    parts = re.split(r"(\$[^$]+\$|\\\[.*?\\\]|\\\(.*?\\\))", t, flags=re.DOTALL)
    parts = [p if i % 2 else prose(p) for i, p in enumerate(parts)]
    return re.sub(r"[ \n]+", " ", "".join(parts)).strip()


def listed():
    """The papers in README.md by heading: {heading: [(project, name, summary)]}."""
    found, heading = {}, None
    for line in (ROOT/"README.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("### "):
            heading = line[4:]
        m = re.match(r"- \*\*\[.*?\]\(([\w-]+)/papers/([\w-]+)\.pdf\)\*\* \(\[source\].*?\)\. (.*)", line)
        if m:
            found.setdefault(heading, []).append(m.groups())
    return found


def page(title, body, head=""):
    return (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{html.escape(title)}</title>\n'
            f'{head}<style>{STYLE}</style></head>\n<body>\n{body}\n</body></html>\n')


def mathjax(defs):
    config = {"tex": {"inlineMath": [["$", "$"], ["\\(", "\\)"]], "macros": defs}}
    return (f"<script>MathJax={json.dumps(config)}</script>\n"
            '<script async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>\n')


def build(out):
    index, urls, groups = [], [SITE], listed()
    names = {(p, n) for rows in groups.values() for p, n, _ in rows}
    actual = {(p, f.stem) for p in AUTHORS for f in (ROOT/p/"papers").glob("*.pdf")}
    if names != actual:
        raise SystemExit(f"README.md and papers/ differ: {sorted(names ^ actual)}")
    for heading, papers in groups.items():
        rows = []
        for project, name, summary in papers:
            (out/project).mkdir(parents=True, exist_ok=True)
            author = AUTHORS[project]
            text = (ROOT/project/"tex"/f"{name}.tex").read_text(encoding="utf-8")
            title = convert(command(text, "title"))
            abstract = convert(re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", text, re.DOTALL)[1])
            shutil.copy(ROOT/project/"papers"/f"{name}.pdf", out/project)
            url = f"{SITE}{project}/{name}.html"
            urls.append(url)
            tags = {"description": summary, "citation_title": title, "citation_publication_date": DATE,
                    "citation_pdf_url": f"{SITE}{project}/{name}.pdf"}
            if author:
                tags["citation_author"] = author
            head = "".join(f'<meta name="{k}" content="{html.escape(v)}">\n' for k, v in tags.items())
            head += f'<link rel="canonical" href="{url}">\n' + mathjax(macros(text))
            by = f"<p>{author}, December 2026. Draft.</p>" if author else "<p>December 2026. Draft.</p>"
            body = (f'<p><a href="../index.html">All papers</a></p>\n<h1>{html.escape(title)}</h1>\n{by}\n'
                    f'<p>{html.escape(summary)}</p>\n'
                    f'<p><a href="{name}.pdf"><strong>Read the paper (PDF)</strong></a> · '
                    f'<a href="{REPO}/blob/main/{project}/tex/{name}.tex">LaTeX source</a> · '
                    f'<a href="{REPO}/tree/main/{project}/python">Check scripts</a></p>\n'
                    f'<h2>Abstract</h2>\n<p>{html.escape(abstract)}</p>\n<p class="note">{NOTE}</p>')
            (out/project/f"{name}.html").write_text(page(title, body, head), encoding="utf-8")
            rows.append(f'<li><a href="{project}/{name}.html"><strong>{html.escape(title)}</strong></a><br>'
                        f'{html.escape(summary)}</li>')
        index.append(f"<h2>{html.escape(heading)}</h2>\n<ul>\n" + "\n".join(rows) + "\n</ul>")
    about = (f"{len(urls)-1} draft papers in mathematics: spectral theory of differential operators, the Boussinesq hierarchy, "
             "orthogonal polynomials, eigenvalue inequalities, heat traces and quantum graphs, with check scripts and Lean proofs.")
    head = (f'<meta name="description" content="{about}">\n<link rel="canonical" href="{SITE}">\n' + mathjax({}))
    body = (f'<h1>Mathematics written with AI models</h1>\n<p>{about}</p>\n<p class="note">{NOTE}</p>\n'
            + "\n".join(index)
            + f'\n<p>Sources, check scripts and Lean files are <a href="{REPO}">on GitHub</a>. '
            f'To report an error, <a href="{REPO}/issues">open an issue</a>.</p>')
    (out/"index.html").write_text(page("Mathematics written with AI models: papers on spectral theory", body, head),
                                  encoding="utf-8")
    (out/"sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n",
                                   encoding="utf-8")
    print(f"{len(urls)-1} papers in {out}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    build(Path(sys.argv[1]))
