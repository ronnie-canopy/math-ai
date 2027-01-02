"""Numbered results of the papers, the results each one uses, and a hash of its text.

Used by tools/ledger.py (stale reviews) and tools/session_start.py.
A result "uses" another if its statement or its proof contains a \\ref (or \\eqref is excluded: equations are not
results) to that result's label, in the same paper or, with the prefixes of \\externaldocument, in another spectral
part. The text hash covers the statement and the proof (whitespace normalized), not the status note,
so editing a status note does not make reviews stale.

    python tools/deps.py thm:cell             what Theorem thm:cell uses, and what uses it (all papers)
    python tools/deps.py III-thm:cell         the same, naming the paper by its prefix
    python tools/deps.py --most               the results used most often
"""

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEX = ROOT / "tex"
PAPERS = [
    ("bsq_0_green_jacobi_inversion.tex", "Paper 0 (Green's functions and Jacobi inversion)", "P0"),
    ("bsq_0r_real_curves.tex", "Paper 0R (real solutions, Bernatska-Skrypnyk, ovals; split from Paper 0)", "P0R"),
    ("bsq_1_weyl_trace.tex", "Part I", "I"),
    ("bsq_2_floquet_three_point.tex", "Part II", "II"),
    ("bsq_3_ergodic_density_of_states.tex", "Part III", "III"),
    ("bsq_4_scattering_embedded.tex", "Part IV", "IV"),
    ("bsq_5_recovery_nonuniqueness.tex", "Part V", "V"),
    ("bsq_7_odd_order.tex", "Paper VII (operators of odd order)", "VII"),
    ("bsq_8_one_channel.tex", "Paper VIII (one channel at third order)", "VIII"),
    ("bsq_9_point_spectra.tex", "Paper IX (point spectra for integrable coefficients)", "IX"),
    ("bsq_10_removing_singular_spectrum.tex", "Paper X (singular spectrum in odd order)", "X"),
    ("bsq_11_prescribed_multiplicity.tex", "Paper XI (prescribed multiplicity)", "XI"),
    ("bsq_12_cells_zero_energy.tex", "Paper XII (random cells and zero energy)", "XII"),
    ("lead_1_unequal_channels.tex", "Lead paper 1 (unequal channels, self-contained)", "L1"),
    ("bsq_6_ballistic_transport.tex", "Paper VI (ballistic transport and velocity)", "VEL"),
    ("dispersion_1_band_contact.tex", "Dispersion (contact of bands, split from Part IV)", "D1"),
    ("scattering_1_threshold_rank.tex", "Scattering I (local decay at a threshold)", "S1"),
    ("scattering_2_fourth_order.tex", "Scattering II (conversion in even order)", "S2"),
    ("christoffel_1_oscillation.tex", "Christoffel I (functions that do not converge)", "C1"),
    ("christoffel_2_local.tex", "Christoffel II (zeros and the local size)", "C2"),
    ("christoffel_3_systems.tex", "Christoffel III (canonical systems)", "C3"),
]
SHORT = {name: short for name, _, short in PAPERS}
LISTED = ("theorem", "proposition", "lemma", "corollary", "conjecture")
ENVS = LISTED + ("remark",)


def parse(name: str) -> list[dict]:
    """The listed results of one paper, in order, with number, type, label, title, text hash, refs and status checks."""
    raw = (TEX / name).read_text()
    prefixes = dict(re.findall(r"\\externaldocument\[([^\]]*)\]\{([^}]+)\}", raw))
    text = re.sub(r"(?<!\\)%.*", "", raw)
    pat = re.compile(r"\\section\*|\\appendix|\\section\{|\\begin\{(" + "|".join(ENVS)
                     + r")\}(\[[^\]]*\])?(\\label\{([^}]*)\})?")
    matches = list(pat.finditer(text))
    out, sec, thm, appendix = [], 0, 0, False
    for i, m in enumerate(matches):
        s = m.group(0)
        if s == r"\section*":
            continue
        if s == r"\appendix":
            appendix, sec = True, 0
            continue
        if s == r"\section{":
            sec, thm = sec + 1, 0
            continue
        thm += 1
        env = m.group(1)
        if env not in LISTED:
            continue
        later = [n for n in matches[i + 1:] if n.group(1) in LISTED or n.group(0) in (r"\section{", r"\appendix")]
        stop = later[0].start() if later else len(text)
        tail = text[m.end():stop]
        end = tail.find(r"\end{" + env + "}")
        statement = tail[:end] if end >= 0 else tail
        rest = tail[end:] if end >= 0 else ""
        # A motivation or example may intervene. Do not attach a later remark's
        # proof or a proof from the next subsection to the current statement.
        first = re.search(r"\\begin\{(?:proof|status|remark)\}|\\(?:sub)*section\b", rest)
        proof = None
        if first and first[0] == r"\begin{proof}":
            proof = re.match(r"\\begin\{proof\}(.*?)\\end\{proof\}", rest[first.start():], re.DOTALL)
        body = statement + (proof.group(1) if proof else "")
        status = re.search(r"\\begin\{status\}(.*?)\\end\{status\}", tail, re.DOTALL)
        checks = sorted({c.replace(r"\_", "_")
                         for c in re.findall(r"check(?:\\_|_)[A-Za-z0-9\\_]+\.py", status.group(1))}) if status else []
        refs = []
        for lab in re.findall(r"\\(?:ref|cref|autoref)\{([^}]*)\}", body):
            for one in lab.split(","):
                one = one.strip()
                pre = next((p for p in prefixes if one.startswith(p)), None)
                refs.append((prefixes[pre] + ".tex", one[len(pre):]) if pre else (name, one))
        out.append({
            "paper": name, "number": f"{chr(64 + sec) if appendix else sec}.{thm}", "type": env.capitalize(),
            "label": m.group(4) or "", "title": (m.group(2) or "")[1:-1], "checks": checks,
            "hash": hashlib.sha256(" ".join(body.split()).encode()).hexdigest()[:16], "refs": refs, "body": body,
        })
    return out


def all_results() -> dict[tuple[str, str], dict]:
    """(paper, label or number) -> result, with 'uses' (listed results it refers to) and 'used_by' filled in."""
    res = {}
    for name, _, _ in PAPERS:
        for r in parse(name):
            res[(name, r["label"] or r["number"])] = r
    for r in res.values():
        r["uses"] = sorted({k for k in r["refs"] if k in res and k != (r["paper"], r["label"])})
        r["used_by"] = []
    for key, r in res.items():
        for k in r["uses"]:
            res[k]["used_by"].append(key)
    return res


def name_of(key: tuple[str, str], res: dict) -> str:
    r = res[key]
    return f"{SHORT[key[0]]} {r['type']} {r['number']} ({key[1]})"


def main() -> None:
    res = all_results()
    if "--most" in sys.argv:
        for key in sorted(res, key=lambda k: -len(res[k]["used_by"]))[:20]:
            print(f"{len(res[key]['used_by']):3d}  {name_of(key, res)}")
        return
    for arg in sys.argv[1:]:
        short = {s: n for n, _, s in PAPERS}
        pre, _, lab = arg.rpartition("-") if "-" in arg and arg.split("-")[0] in short else ("", "", arg)
        keys = [k for k in res if k[1] == lab and (not pre or k[0] == short[pre])]
        if not keys:
            print(f"{arg}: no such label")
        for key in keys:
            r = res[key]
            print(name_of(key, res))
            print("  uses:    " + ("; ".join(name_of(k, res) for k in r["uses"]) or "nothing numbered"))
            print("  used by: " + ("; ".join(name_of(k, res) for k in r["used_by"]) or "nothing"))


if __name__ == "__main__":
    main()
