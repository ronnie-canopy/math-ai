"""Compare synthetic local calculations. Run with the shared Python, from any folder."""

import argparse
import itertools
import json
import shutil
import subprocess
import sys
from pathlib import Path
from statistics import median
from time import perf_counter

import flint
import mpmath as mp
import sympy as sp


def measure(name, task, check):
    times = []
    for _ in range(3):
        sp.core.cache.clear_cache()
        start = perf_counter()
        out = task()
        times.append(perf_counter() - start)
        signature = check(out)
        if len(times) == 1:
            expected = signature
        elif expected != signature:
            raise ValueError(f"Unstable result for {name}")
    print(f"{name:16} Python median {1000 * median(times):9.3f} ms", flush=True)
    return times, expected


def baseline():
    print(
        f"Python {sys.version.split()[0]}, SymPy {sp.__version__}, python-flint {flint.__version__}, mpmath {mp.__version__}"
    )
    results = {}
    variables = sp.symbols("x0:5")

    def u(j):
        return variables[abs(j)] if abs(j) <= 4 else 0

    system = [sum(u(j) for j in range(-4, 5)) - 1]
    system += [sum(u(j) * u(i - j) for j in range(-4, 5)) - u(i) for i in range(4)]

    def eliminate():
        return sp.groebner(
            system, *variables, order="grevlex", domain=sp.QQ, method="f5b"
        ).fglm("lex")

    def check_basis(g):
        p = g.polys[-1].monic()
        return [len(g), p.degree(variables[-1]), str(p.eval({v: 1 for v in variables}))]

    results["Katsura-4"] = measure("Katsura-4", eliminate, check_basis)
    x, y, z = variables[:3]
    base = sp.Poly(1 + x + y + z + x * y + y * z - x * z, x, y, z)
    results["Expansion"] = measure(
        "Expansion",
        lambda: base**16,
        lambda p: [
            len(p.terms()),
            int(p.coeff_monomial(x**6 * y**7 * z**8)),
            int(p.eval({x: 2, y: 1, z: 3})),
        ],
    )
    indices = range(1, 221)
    mat = flint.fmpz_mat(
        [
            [
                (37 * i * i + 17 * j * j + i * j + 3 * i) % 101 - 50 + 12000 * (i == j)
                for j in indices
            ]
            for i in indices
        ]
    )
    rhs = flint.fmpz_mat([[i * i + 3] for i in indices])

    def check_solution(v):
        return [
            mat * v == rhs,
            int(v[0, 0].numerator) % 1000003,
            int(v[0, 0].denominator) % 1000003,
        ]

    results["Rational solve"] = measure(
        "Rational solve", lambda: mat.solve(rhs), check_solution
    )
    with mp.workdps(70):

        def check_roots(roots):
            if not all(a < b for a, b in itertools.pairwise(roots)) or any(
                abs(mp.besselj(17, t)) > mp.mpf("1e-65") for t in roots
            ):
                raise ValueError("Invalid Bessel zeros")
            return [str(int(mp.nint(t * 10**50))) for t in roots]

        results["Bessel zeros"] = measure(
            "Bessel zeros",
            lambda: [mp.besseljzero(17, j) for j in range(1, 21)],
            check_roots,
        )
    if (
        results["Katsura-4"][1] != [5, 16, "1967553947929/7782835027968"]
        or results["Expansion"][1] != [4069, 2453330880, 2821109907456]
        or not results["Rational solve"][1][0]
    ):
        raise ValueError("Python baseline failed")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--python-only", action="store_true")
    parser.add_argument(
        "--json", type=Path, help="Save timings in seconds and result signatures"
    )
    args = parser.parse_args()
    data = {"python": baseline()}
    if not args.python_only:
        exe = shutil.which("wolframscript")
        if not exe:
            sys.exit("Install and activate Wolfram Engine or pass --python-only")
        cmd = [
            exe,
            "-local",
            "-file",
            str(Path(__file__).with_suffix(".wls").resolve()),
        ]
        output = subprocess.run(
            cmd, check=False, text=True, stdout=subprocess.PIPE, timeout=300
        )
        if output.returncode:
            sys.exit(
                output.stdout.strip()
                or f"WolframScript exited with {output.returncode}"
            )
        data["wolfram"] = {}
        for line in output.stdout.splitlines():
            if not line.startswith("RESULT "):
                print(line)
                continue
            name, times, signature = json.loads(line[7:])
            py_times, expected = data["python"][name]
            if signature != expected:
                raise ValueError(f"Mismatch on {name}: {signature} vs {expected}")
            data["wolfram"][name] = [times, signature]
            print(
                f"{name:16} Wolfram median {1000 * median(times):9.3f} ms, Python/Wolfram {median(py_times) / median(times):.2f}x, match"
            )
        if data["wolfram"].keys() != data["python"].keys():
            sys.exit("Incomplete Wolfram results. Check local activation.")
    if args.json:
        args.json.write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    main()
