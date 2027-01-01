"""Small LaTeX-subset to HTML (MathJax) converter for the note; also checks labels, cites and environments."""

import base64
import html
import os
import re
import sys
from pathlib import Path

tex: str = Path(sys.argv[1]).read_text(encoding="utf-8")
tex = re.sub(r"\\texorpdfstring\{(.*?)\}\{[^{}]*\}(?=[ }-])", r"\1", tex)
tex = re.sub(r"\\cite\[([^\]]*)\]\{(\w+)\}", r"\\citeopt{\1}{\2}", tex)
pre, body = tex.split(r"\begin{document}")
body = body.split(r"\end{document}")[0]

stack: list[str] = []
for kind, env in re.findall(r"\\(begin|end)\{([a-z*]+)\}", tex):
    if kind == "begin":
        stack.append(env)
    else:
        assert stack and stack[-1] == env, f"unbalanced {env}, stack {stack}"
        stack.pop()
assert not stack, stack

macros = {}
for nm, val in re.findall(r"\\DeclareMathOperator\{\\(\w+)\}\{([a-zA-Z ]+)\}", pre):
    macros[nm] = rf"\operatorname{{{val}}}"
for nm, val in re.findall(r"\\newcommand\{\\(\w+)\}\{(.*)\}\n", pre):
    macros[nm] = val
title = re.search(r"\\title(?:\[[^\]]*\])?\{(.*)\}", pre).group(1)
author = re.search(r"\\author\{(.*)\}", pre).group(1)
date = re.search(r"\\date\{(.*)\}", pre).group(1)


def theorem_numbers(text: str) -> dict[str, str]:
    """Numbers of the sections and numbered results of a document, by label, as LaTeX prints them."""
    out: dict[str, str] = {}
    n_sec = n_thm = 0
    pat = (r"\\section\*|\\section\{(?:[^{}]|\{[^{}]*\})*\}(?:\\label\{(?P<sl>[^}]*)\})?"
           r"|\\begin\{(?:theorem|citedtheorem|lemma|proposition|corollary|remark|conjecture)\}(?:\[[^\]]*\])?(?:\\label\{(?P<tl>[^}]*)\})?")
    for mm in re.finditer(pat, re.sub(r"(?<!\\)%.*", "", text)):
        if mm.group(0) == r"\section*":
            continue
        if mm.group(0).startswith(r"\section"):
            n_sec, n_thm = n_sec + 1, 0
            if mm.group("sl"):
                out[mm.group("sl")] = str(n_sec)
        else:
            n_thm += 1
            if mm.group("tl"):
                out[mm.group("tl")] = f"{n_sec}.{n_thm}"
    # Equations are numbered through the whole document (the papers use only the equation environment).
    for n, mm in enumerate(re.finditer(r"\\begin\{equation\}(?:\\label\{([^}]*)\})?", text), 1):
        if mm.group(1):
            out[mm.group(1)] = str(n)
    return out


# Labels of another paper, from \externaldocument[prefix]{name} of the xr-hyper package (sections and results only).
external: dict[str, str] = {}
for prefix, other in re.findall(r"\\externaldocument\[([^\]]*)\]\{([^}]+)\}", pre):
    other_tex = Path(os.path.dirname(os.path.abspath(sys.argv[1])), other + ".tex").read_text(encoding="utf-8")
    other_body = other_tex.split(r"\begin{document}")[1]
    external.update({prefix + k: v for k, v in theorem_numbers(other_body).items()})

bib_keys = re.findall(r"\\bibitem\{(\w+)\}", body)
labels = set(re.findall(r"\\label\{([^}]+)\}", body)) | set(external)
for r in re.findall(r"\\(?:eq)?ref\{([^}]+)\}", body):
    assert r in labels, f"undefined ref {r}"
# A locator may include a theorem reference, e.g. \cite[Theorem~\ref{VII-thm:velocity}]{PartVII}.
cite_option = re.compile(r"\\citeopt\{((?:[^{}]|\{[^{}]*\})*)\}\{(\w+)\}")
cited = {k.strip() for c in re.findall(r"\\cite\{([^}]+)\}", body)
         for k in c.split(",")} | {key for _, key in cite_option.findall(body)}
assert cited <= set(bib_keys), cited - set(bib_keys)
print("uncited:", set(bib_keys) - cited, "| unreferenced labels:",
      {x for x in labels - set(external) if f"ref{{{x}}}" not in body})

# protect math
store: list[str] = []


def keep(m: re.Match) -> str:
    store.append(m.group(0))
    return f"@@{len(store) - 1}@@"


body = re.sub(r"(?<!\\)%.*", "", body)
body = re.sub(r"\\enlargethispage\{[^{}]*\}", "", body)
for env in ("equation", "align", "align*", "gather", "gather*", "multline", "multline*"):
    e = re.escape(env)
    body = re.sub(rf"\\begin\{{{e}\}}.*?\\end\{{{e}\}}", keep, body, flags=re.DOTALL)
body = re.sub(r"\\\[.*?\\\]", keep, body, flags=re.DOTALL)
body = re.sub(r"\$[^$]+\$", keep, body)

# numbering
sec = 0
thm = 0
continuous_theorems = bool(re.search(r"\\newtheorem\{theorem\}\{Theorem\}\s*$", pre, re.MULTILINE))
refs: dict[str, str] = dict(external)
names = {"lemma": "Lemma", "theorem": "Theorem", "citedtheorem": "Theorem", "proposition": "Proposition",
         "corollary": "Corollary", "remark": "Remark", "conjecture": "Conjecture"}


def structure(m: re.Match) -> str:
    global sec, thm
    s = m.group(0)
    if s.startswith(r"\section*"):
        return f"<h2>{m.group('st')}</h2>"
    if s.startswith(r"\section"):
        sec += 1
        if not continuous_theorems:
            thm = 0
        if m.group("sl"):
            refs[m.group("sl")] = str(sec)
        return f"<h2>{sec}. {m.group('st2')}</h2>"
    thm += 1
    n = str(thm) if continuous_theorems else f"{sec}.{thm}"
    if m.group("tl"):
        refs[m.group("tl")] = n
    note = f" ({m.group('tt')})" if m.group("tt") else ""
    return f'<div class="{m.group("env")}"><b>{names[m.group("env")]} {n}{note}.</b> '


body = re.sub(
    r"\\section\*\{(?P<st>[^}]*)\}|\\section\{(?P<st2>(?:[^{}]|\{[^{}]*\})*)\}(?:\\label\{(?P<sl>[^}]*)\})?"
    r"|\\begin\{(?P<env>theorem|citedtheorem|lemma|proposition|corollary|remark|conjecture)\}(?:\[(?P<tt>[^\]]*)\])?(?:\\label\{(?P<tl>[^}]*)\})?",
    structure, body)
body = re.sub(r"\\end\{(theorem|citedtheorem|lemma|proposition|corollary|remark|conjecture)\}", "</div>", body)
body = body.replace(r"\begin{proof}", '<div class="proof"><i>Proof.</i> ').replace(
    r"\end{proof}", ' <span class="qed">&#9633;</span></div>')
# Status notes are never part of a reading copy. They stay in the .tex source and notes/.
body = re.sub(r"\\begin\{status\}.*?\\end\{status\}", "", body, flags=re.DOTALL)
body = body.replace(r"\begin{abstract}", '<div class="abs"><b>Abstract.</b> ').replace(
    r"\end{abstract}", "</div>").replace(r"\maketitle", "")


def figure(m: re.Match) -> str:
    global fig
    fig += 1
    cap = re.search(r"\\caption\{(.*)\}\\label\{(.*?)\}", m.group(0), re.DOTALL)
    refs[cap.group(2)] = str(fig)
    img = re.search(r"\\includegraphics\[[^\]]*\]\{(.*?)\}", m.group(0)).group(1)
    image_path = Path(sys.argv[1]).parent / img
    # The comments in notes/ share the paper figures staged at the build root.
    if not image_path.exists() and image_path.parent.name == "notes" and re.fullmatch(r"fig_\w+\.png", img):
        image_path = image_path.parent.parent / img
    data = base64.b64encode(image_path.read_bytes()).decode()
    return f'<div class="fig"><img src="data:image/png;base64,{data}"><p class="cap">Figure {fig}. {cap.group(1)}</p></div>'


fig: int = 0
body = re.sub(r"\\begin\{figure\}.*?\\end\{figure\}", figure, body, flags=re.DOTALL)
body = re.sub(r"\\subsection\*\{((?:[^{}]|\{[^{}]*\})*)\}", r"<h3>\1</h3>", body)


def table(m: re.Match) -> str:
    cap = re.search(r"\\caption\{(.*?)\}\\label\{(.*?)\}", m.group(0), re.DOTALL)
    refs[cap.group(2)] = "1"
    inner = re.search(r"\\begin\{tabular\}\{[^}]*\}(.*)\\end\{tabular\}", m.group(0),
                      re.DOTALL).group(1).replace(r"\hline", "")
    rows = []
    for line in inner.split(r"\\"):
        cells = []
        for c in line.strip().split("&"):
            mc = re.match(r"\s*\\multicolumn\{(\d)\}\{[^}]*\}\{(.*)\}\s*$", c)
            cells.append(f'<td colspan="{mc.group(1)}">{mc.group(2)}</td>' if mc else f"<td>{c.strip()}</td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    return f'<table>{"".join(rows)}</table><p class="cap">Table 1. {cap.group(1)}</p>'


body = re.sub(r"\\begin\{table\}.*?\\end\{table\}", table, body, flags=re.DOTALL)
bib = body[body.index(r"\begin{thebibliography}"):]
body = body[: body.index(r"\begin{thebibliography}")]
items = re.findall(r"\\bibitem\{(\w+)\}(.*?)(?=\\bibitem|\\end\{thebib)", bib, re.DOTALL)
num = {k: str(i + 1) for i, (k, _) in enumerate(items)}


def lists(t: str) -> str:
    t = re.sub(r"\\item\[([^\]]*)\]", r'<li class="lab"><span>\1</span> ', t)
    t = re.sub(r"\\item\b", "<li>", t)
    for e, h in (("enumerate", "ol"), ("itemize", "ul")):
        t = t.replace(rf"\begin{{{e}}}", f"<{h}>").replace(rf"\end{{{e}}}", f"</{h}>")
    return t


def inline(t: str) -> str:
    t = re.sub(r"\\textup\{([^{}]*)\}", r'<span style="font-style:normal">\1</span>', t)
    t = re.sub(r"\\qed\b", '<span class="qed">&#9633;</span>', t)
    t = re.sub(r"\\S(?![a-zA-Z])", "§", t)
    t = re.sub(r"\\url\{(https?://[^{}\s]+)\}", r"\1", t)
    t = t.replace(r"\H{o}", "ő").replace(r"\'a", "á").replace(r"\'c", "ć")
    for a, b in ((r"\&", "&amp;"), (r'\"o', "ö"), (r'\"O', "Ö"), (r"\'e", "é"), (r"\'E", "É"), (r"\^O", "Ô"),
                 (r"\_", "_"), (r"\"a", "ä"), (r"\"u", "ü"), (r"{\aa}", "å"), ("---", "—"), ("--", "–"), ("``", "“"),
                 ("''", "”"), ("~", " "), (".\\ ", ". "),
                 (r"\newpage", ""), (r"\smallskip", ""), (r"\medskip", ""), (r"\noindent", ""), (r"\centering", "")):
        t = t.replace(a, b)
    t = re.sub(r"\\(?:emph)\{([^{}]*)\}", r"<i>\1</i>", t)
    t = re.sub(r"\\textbf\{([^{}]*)\}", r"<b>\1</b>", t)
    t = re.sub(r"\\texttt\{([^{}]*)\}", r"<code>\1</code>", t)
    t = cite_option.sub(lambda m: f"[{num[m.group(2)]}, {m.group(1)}]", t)
    t = re.sub(r"\\cite\{([^}]+)\}", lambda m: "["
               + ", ".join(sorted((num[k.strip()] for k in m.group(1).split(",")), key=int)) + "]", t)
    return re.sub(r"(?<!eq)\\ref\{([^}]+)\}", lambda m: refs[m.group(1)], t)


body = inline(lists(body))
body = re.sub(r"\n\s*\n", "\n<p>\n", body)
left = re.findall(r"\\(?!eqref)[a-zA-Z]+", body)
print("leftover commands outside math:", set(left))
bibhtml = "<h2>References</h2><ol class='bib'>" + "".join(f"<li>{inline(t)}</li>" for _, t in items) + "</ol>"


def restore(t: str) -> str:
    while "@@" in t:
        t = re.sub(r"@@(\d+)@@", lambda m: html.escape(store[int(m.group(1))], quote=False), t)
    return t


mj = ",".join(f"{k}:{v!r}" for k, v in macros.items())
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{title.replace('--', '–').replace(chr(92) + ' ', ' ')}</title>
<script>window.MathJax={{tex:{{inlineMath:[['$','$']],tags:'ams',macros:{{{mj}}}}},svg:{{fontCache:'global'}},
startup:{{pageReady(){{return MathJax.startup.defaultPageReady().then(()=>{{document.body.dataset.err=document.querySelectorAll('[data-mjx-error],mjx-merror').length;}})}}}}}};</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg-full.js"></script>
<style>@page{{size:letter;margin:1in}}body{{font:11pt/1.45 Cambria,'Times New Roman',serif;max-width:6.5in;margin:auto;text-align:justify;hyphens:auto}}
h1{{font-size:16pt;text-align:center;margin:.2in 0 .1in}}.by{{text-align:center}}h2{{font-size:12.5pt;margin:1.3em 0 .4em;text-align:left;break-after:avoid}}
h3{{font-size:11pt;margin:1em 0 .3em;break-after:avoid}}.fig{{break-inside:avoid;margin:1em 0}}.fig img{{width:100%}}.abs{{margin:1.2em .5in;font-size:10pt}}.theorem,.proposition,.corollary,.lemma,.conjecture{{font-style:italic;margin:.8em 0}}.theorem b,.proposition b,.corollary b,.lemma b,.conjecture b{{font-style:normal}}
.status{{margin:.8em 0 .8em .25in;font-size:10pt}}code{{font-size:9.5pt}}
.remark,.proof{{margin:.8em 0}}.qed{{float:right}}li{{margin:.25em 0}}li.lab{{list-style:none}}li.lab span{{font-style:normal;margin-right:.3em}}p{{margin:.5em 0}}
table{{margin:1em auto .3em;border-collapse:collapse;break-inside:avoid}}td{{padding:2px 12px;text-align:center}}tr:nth-child(2){{border-bottom:1px solid #000}}.cap{{text-align:center;font-size:10pt}}
mjx-container svg,mjx-container svg *{{stroke-width:0!important}}mjx-container svg rect{{stroke:none}}.bib{{font-size:10pt;text-align:left}}mjx-container[display=true]{{break-inside:avoid;margin:.7em 0!important}}</style></head><body>
<h1>{inline(title)}</h1><p class="by">{author}<br>{date}</p>{restore(body)}{restore(bibhtml)}</body></html>"""
Path(sys.argv[2]).write_text(page, encoding="utf-8")
print("written", len(page))
