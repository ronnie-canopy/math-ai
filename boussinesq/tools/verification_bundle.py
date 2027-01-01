"""Build a deterministic offline source supplement for the spectral papers."""

import hashlib
import json
import re
from importlib.metadata import version
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from run_checks import FOLDERS, ROOT, inputs

EXTRA = {
    "lead": ["check_dirac_wire.py", "check_pure_odd.py", "check_scalar_odd_removal.py"],
    "0": ["check_" + stem + ".py" for stem in (
        "row_closure", "row_defect", "cubic_ring", "weierstrass_green", "row_kernel",
        "row_five", "green_divisors", "ivp_collision", "brezhnev", "theorem31",
        "intuition", "inversion_fibres")],
    "0r": ["check_conjecture3_certified.py", "check_conjecture3_independent.py",
           "check_m_curves.py", "check_s_star_zero.py", "check_amoeba.py",
           "check_amoeba_orders.py", "check_theta_peaks.py", "check_real_translates.py",
           "check_patchwork.py", "check_sstar_explicit.py"],
    "2": ["check_cosine_threshold.py"],
    "4": ["check_eigen_count.py", "check_eigen_tree.py"],
    "5": ["check_weyl_optimal.py", "check_divisor_slopes.py", "check_divisor_loop.py"],
    "6": ["check_schrodinger_velocity.py"],
    "7": ["check_odd_phase_velocity.py"],
}


def main():
    entries = {}
    index = []
    papers = {}
    for paper in sorted([*(ROOT / "tex").glob("bsq_*.tex"), *(ROOT / "tex").glob("lead_1_*.tex")]):
        number = "lead" if paper.stem.startswith("lead_") else paper.stem.split("_")[1]
        body = re.sub(r"\\begin\{status\}.*?\\end\{status\}", "", paper.read_text(), flags=re.DOTALL)
        body = re.sub(r"(?m)^%.*", "", body).replace(r"\_", "_")
        names = set(re.findall(r"check_\w+\.py", body)).union(EXTRA.get(number, []))
        for name in sorted(names):
            script, = [d / name for d in FOLDERS if (d / name).is_file()]
            papers.setdefault(number, []).append(str(script.relative_to(ROOT)))
            index.append(f"| {number} | {script.relative_to(ROOT)} |")
            for path in inputs(script):
                entries[str(path.relative_to(ROOT))] = path.read_bytes()
    entries["README.md"] = (Path(__file__).with_name("verification.md").read_text()
                            + "\n".join(index) + "\n").encode()
    entries["verify_paper.py"] = Path(__file__).with_name("verify_paper.py").read_bytes()
    entries["papers.json"] = json.dumps(papers, indent=2, sort_keys=True).encode()
    packages = ["numpy", "scipy", "mpmath", "sympy", "python-flint", "matplotlib"]
    entries["requirements.txt"] = "".join(f"{p}=={version(p)}\n" for p in packages).encode()
    entries["SHA256SUMS"] = "".join(
        f"{hashlib.sha256(data).hexdigest()}  {path}\n"
        for path, data in sorted(entries.items())
    ).encode()
    out = ROOT / "share" / "verification.zip"
    out.parent.mkdir(exist_ok=True)
    with ZipFile(out, "w") as archive:
        for path, data in sorted(entries.items()):
            archive.writestr(ZipInfo(path), data, compress_type=ZIP_DEFLATED)
    print(out, len(entries), "files", hashlib.sha256(out.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
