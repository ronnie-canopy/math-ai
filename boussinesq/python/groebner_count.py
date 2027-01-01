"""Optional bridge to a local Wolfram Engine for counting the solutions of a polynomial system exactly.

`count(eqs, syms)` returns the dimension of the quotient ring, which is the number of complex solutions with
multiplicity. The engine computes a Groebner basis in groebner_count.wls. No check needs it by default. A script that
offers it has an option --wolfram. Nothing is sent to the cloud.
"""

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

import sympy as sp


def count(eqs, syms, modulus: int = 0, timeout: float = 900) -> int:
    exe = shutil.which("wolframscript")
    if exe is None:
        raise RuntimeError("wolframscript was not found. Run the check without --wolfram.")
    names = [str(s) for s in syms]
    if not all(n.isalnum() for n in names):
        raise ValueError("variable names must be letters and digits")
    data = {"vars": names, "modulus": modulus, "polys": [str(sp.expand(e)).replace("**", "^") for e in eqs]}
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "system.json"
        path.write_text(json.dumps(data))
        run = subprocess.run([exe, "-local", "-file", str(Path(__file__).with_suffix(".wls")), str(path)],
                             stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)
    lines = [line for line in run.stdout.splitlines() if line.startswith("{")]
    if run.returncode or not lines:
        raise RuntimeError(f"Wolfram Engine failed: {run.stdout[-500:]} {run.stderr[-500:]}")
    result = json.loads(lines[-1])
    if not result["finite"]:
        raise ValueError("the system has infinitely many solutions")
    return result["count"]
