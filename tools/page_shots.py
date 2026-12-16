"""Screenshots of a page built by tools/tex2html.py, in slices, to check the rendering on Windows.

The PDF made by tools/build_pdf.ps1 comes from headless Edge, and a formula that MathJax cannot typeset shows up
only as red text somewhere in it. This script photographs the HTML page 1250 pixels at a time and writes at the top
of every picture "MathJax errors: N", the count that tex2html.py stores on the page. Look at the slices that
contain what changed; N should be 0.

Usage (after tools\\build_pdf.ps1 has written tools\\_build\\<paper>.html):
    python tools\\page_shots.py <paper> <first_slice> <last_slice>
for example
    C:\\venvs\\BaseVenv\\Scripts\\python.exe tools\\page_shots.py boussinesq_spectral_theory 6 9
The pictures are tools\\_build\\shots\\<paper>_<slice>.png. The second paper has about 16 slices.
Needs Microsoft Edge and an internet connection (MathJax is loaded from cdn.jsdelivr.net).
"""

import subprocess
import sys
import time
from pathlib import Path

EDGE: str = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
STEP: int = 1250
BANNER: str = ('body::before{content:"MathJax errors: " attr(data-err);position:fixed;top:0;right:0;z-index:9;'
               "padding:2px 8px;background:#fff;color:#b00;font:bold 12pt sans-serif}body{background:#fff}")


def shoot(page: str, stem: str, out: Path, index: int) -> Path:
    """Write slice `index` of the page as a PNG and return its path."""
    shifted = page.replace("</style>", f"{BANNER}html{{margin-top:-{index * STEP}px}}</style>", 1)
    tmp = out / f"{stem}_{index}.html"
    tmp.write_text(shifted, encoding="utf-8")
    png = out / f"{stem}_{index}.png"
    png.unlink(missing_ok=True)
    subprocess.Popen([EDGE, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={out / 'profile'}",
                      "--virtual-time-budget=40000", "--window-size=900,1300", "--hide-scrollbars",
                      f"--screenshot={png}", tmp.as_uri()])
    for _ in range(90):
        if png.exists() and png.stat().st_size > 0:
            break
        time.sleep(1)
    time.sleep(1)
    return png


def main() -> None:
    paper = sys.argv[1]
    first, last = int(sys.argv[2]), int(sys.argv[3])
    build = Path(__file__).resolve().parent / "_build"
    out = build / "shots"
    out.mkdir(parents=True, exist_ok=True)
    page = (build / f"{paper}.html").read_text(encoding="utf-8")
    for index in range(first, last + 1):
        png = shoot(page=page, stem=paper, out=out, index=index)
        print(png, "written" if png.exists() else "NOT written")


if __name__ == "__main__":
    main()
