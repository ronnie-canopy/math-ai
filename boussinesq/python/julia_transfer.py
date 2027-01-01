"""Opt-in local bridge to BoussinesqTransfer.jl. Use tools/run_checks.py --julia.

An equation is the name of a fifth-order family ("weak" or "strong"), a Trig object, which trig_fit builds from the
Python coefficient functions, a Bumps object, or a Table for other smooth coefficients. Frames have one column per solution and one row per derivative.
"""
import atexit
import os
import subprocess
import threading
from pathlib import Path
from typing import NamedTuple

import numpy as np

ENABLED = os.environ.get("BSQ_TRANSFER") == "julia"
_worker = None
_last = None  # the equation held by the worker
_lock = threading.Lock()


class Trig(NamedTuple):
    """Coefficients of y^(N) = sum_i row_i(x) y^(i) without the term -i lam in row_0: row_i is the sum over k of
    cosines[i, k] cos(waves[k] x) + sines[i, k] sin(waves[k] x)."""
    waves: np.ndarray
    cosines: np.ndarray
    sines: np.ndarray


class Bumps(NamedTuple):
    """The third-order equation for q_1 = sum a bump((x-m)/h) and p = sum b bump((x-m)/h), with rows (m, h, a, b)."""
    terms: np.ndarray


class Table(NamedTuple):
    """Coefficients of y^(N), again without -i lam, as Chebyshev series on equal panels of [a, b]: panels x N x degree."""
    a: float
    b: float
    series: np.ndarray


def table(row, a, b, panels, degree=20, tol=1e-12) -> Table:
    """The Table of row(x) -> N smooth coefficients, compared with row at other points."""
    t = np.cos(np.pi * (np.arange(degree + 1) + 0.5) / (degree + 1))
    edge = a + (b - a) / panels * np.arange(panels)

    def values(points):  # panels x points x N
        x = edge[:, None] + (b - a) / panels * (points + 1) / 2
        return np.array([[row(v) for v in line] for line in x.tolist()], dtype=complex)

    vander = np.polynomial.chebyshev.chebvander
    series = np.einsum("dj,pjn->pnd", np.linalg.inv(vander(t, degree)), values(t))
    points = np.array([-0.97, -0.31, 0.53, 0.99])
    want = values(points)
    error = np.max(abs(np.einsum("jd,pnd->pjn", vander(points, degree), series) - want)) / max(1, np.max(abs(want)))
    if error > tol:
        raise ValueError(f"use more panels or a higher degree: error {error:.1e}")
    return Table(float(a), float(b), series)


def trig_fit(row, waves, tol=1e-12) -> Trig:
    """The Trig object of row(x) -> N coefficients, a trigonometric sum with the given frequencies (0 is added). The
    coefficients come from least squares and must reproduce row at other points, so a wrong frequency is an error."""
    waves = np.r_[0.0, np.asarray(waves, float)]
    rng = np.random.default_rng(0)
    fit, test = (rng.uniform(-20, 20, size=m * waves.size) for m in (8, 4))

    def basis(x):
        return np.hstack([np.cos(np.outer(x, waves)), np.sin(np.outer(x, waves[1:]))])

    def values(x):
        return np.array([row(v) for v in x], dtype=complex)

    coeff = np.linalg.lstsq(basis(fit), values(fit), rcond=None)[0]
    want = values(test)
    error = np.max(abs(basis(test) @ coeff - want)) / max(1.0, np.max(abs(want)))
    if error > tol:
        raise ValueError(f"coefficients are not trigonometric sums with these frequencies: error {error:.1e}")
    k = waves.size
    return Trig(waves, coeff[:k].T, np.hstack([np.zeros((coeff.shape[1], 1)), coeff[k:].T]))


def periodic_fit(row, sizes=(4, 16, 64)) -> Trig:
    """trig_fit for period one, with as many harmonics as needed."""
    for size in sizes:
        try:
            return trig_fit(row, 2 * np.pi * np.arange(1, size + 1))
        except ValueError:
            if size == sizes[-1]:
                raise


def third_order_fit(pot, waves) -> Trig:
    """The equation of lax3.py for a potential (q_1, q_1', p, p'') made of these frequencies."""
    q1, dq1, p = pot[:3]
    return trig_fit(lambda x: (-1j * p(x) - 0.5 * dq1(x), -q1(x), 0.0), waves)


def _attach(pot, eq):
    """Store the equation on the first function, under the others: a potential that shares only some does not get it."""
    pot[0].__dict__.setdefault("transfer", {})[tuple(pot[1:])] = eq
    return pot


def attach(pot, waves):
    """Give a potential its equation when the Julia backend is on. Return the potential."""
    return _attach(pot, third_order_fit(pot, waves)) if ENABLED else pot


def attach_table(pot, a, b, panels, tol=1e-12):
    """The same for smooth coefficients on [a, b]."""
    if ENABLED:
        q1, dq1, p = pot[:3]
        _attach(pot, table(lambda x: (-1j * p(x) - 0.5 * dq1(x), -q1(x), 0.0), a, b, panels, tol=tol))
    return pot


def attach_bumps(pot, terms):
    """The same for a sum of bumps with rows (m, h, a, b), after a comparison with the Python functions."""
    if ENABLED:
        terms = np.asarray(terms, float).reshape(-1, 4)
        m, h, a, b = terms.T
        x = np.random.default_rng(0).uniform(np.min(m - h), np.max(m + h), 40)
        t = (x[:, None] - m) / h
        s = np.where(abs(t) < 1, 1 - t * t, np.nan)
        v = np.nan_to_num(np.exp(1 - 1 / s))
        want = np.array([v @ a, np.nan_to_num(-2 * t / s**2 * v) @ (a / h), v @ b])
        have = np.array([[f(c) for c in x] for f in pot[:3]])
        if np.max(abs(want - have)) > 1e-11 * (1 + np.max(abs(have))):
            raise ValueError("the bumps do not reproduce the potential")
        _attach(pot, Bumps(terms))
    return pot


def equation(pot):
    """The equation attached to a potential, or None: then the caller integrates with SciPy."""
    return getattr(pot[0], "transfer", {}).get(tuple(pot[1:])) if ENABLED else None


@atexit.register
def _close():
    global _worker
    if _worker is not None:
        worker, _worker = _worker, None
        worker.stdin.close()
        worker.wait()
        worker.stdout.close()


def _exchange(header, parts, size):
    """Send a header line and the data, and read size bytes."""
    global _worker
    with _lock:
        if _worker is None:
            path = Path(__file__).with_name("transfer_worker.jl")
            _worker = subprocess.Popen(["julia", "--startup-file=no", "--threads=auto", str(path)],
                                       stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        _worker.stdin.write(header.encode("ascii"))
        for part in parts:
            _worker.stdin.write(part)
        _worker.stdin.flush()
        result = _worker.stdout.read(size)
        if len(result) != size:
            raise RuntimeError(f"Julia failed on the request {header.strip()}. See worker stderr.")
    return result


def _call(name, arrays, shape, dtype):
    """Call a function of the table in transfer_worker.jl on arrays in Fortran order."""
    arrays = [np.asarray(a, complex if np.iscomplexobj(a) else float) for a in arrays]
    specs = " ".join(("c:" if a.dtype == complex else "f:") + ",".join(map(str, a.shape)) for a in arrays)
    data = _exchange(f"call {name} {specs}\n", (a.tobytes(order="F") for a in arrays),
                     int(np.prod(shape)) * np.dtype(dtype).itemsize)
    return np.frombuffer(data, dtype).reshape(shape, order="F").copy()


def cell_lines(coef, amps, start, unit):
    """Vectors (rows) after the cells F(a) = sum a^k coef[k] with a = amps[:, 0], amps[:, 1], ... in this order. With
    unit=True they are divided by the norm after every cell."""
    start = np.atleast_2d(start).astype(complex)
    return _call("cell_lines", (np.moveaxis(coef, 0, 2).astype(complex), amps.T, start.T, [float(unit)]),
                 (3, len(amps)), complex).T


def quartic_lines(cheb, amps, back):
    """Unit jets u of the second-order equation after the cells, int y^4 scaled to u, and its part from the last cell:
    the columns u_1, u_2, P, last. See RandomCells.jl."""
    return _call("quartic_lines", (np.array(cheb).T, amps.T, [float(back)]), (4, len(amps)), float).T


def _request(op, eq, lam, frame, grid, discard, rtol):
    global _last
    y = np.asarray(frame, dtype=np.complex128)
    x = np.asarray(grid, dtype=np.float64)
    if isinstance(eq, Trig):
        kind, order, waves = "trig", eq.cosines.shape[0], eq.waves.size
        data = (eq.waves.astype(float).tobytes()
                + b"".join(m.astype(complex).tobytes(order="F") for m in (eq.cosines, eq.sines)))
    elif isinstance(eq, Table):
        kind, (waves, order, size) = "table", eq.series.shape
        data = np.array([size - 1, eq.a, eq.b], float).tobytes() + eq.series.astype(complex).tobytes()
    elif isinstance(eq, Bumps):
        kind, order, waves, data = "bump", 3, len(eq.terms), eq.terms.tobytes()
    elif eq in ("weak", "strong"):
        kind, order, waves, data = eq, 5, 0, b""
    else:
        raise ValueError("unknown equation")
    if y.ndim != 2 or y.shape[0] != order or not 1 <= y.shape[1] <= order:
        raise ValueError(f"expected a frame with {order} rows and 1..{order} columns")
    if x.ndim != 1 or not 2 <= x.size <= 1_000_000:
        raise ValueError("expected a grid with 2..1000000 points")
    if eq is _last:
        kind, data = "same", b""
    _last = None  # in case the request fails
    cols = y.shape[1]
    z = complex(lam)
    header = (f"{op} {kind} {z.real!r} {z.imag!r} {order} {cols} {x.size} {int(discard)} {waves} {float(rtol)!r}\n")
    size = {"step": y.nbytes, "samples": y.nbytes * x.size, "line": y.nbytes * x.size + 16 * (x.size - 1),
            "flow": y.nbytes + 8 * cols, "path": y.nbytes * (x.size + 1) + 8 * cols}[op]
    result = _exchange(header, [data + y.tobytes(order="F") + x.tobytes()], size)
    _last = eq
    return result


def step(eq, lam, frame, a, b, rtol=1e-10):
    """The frame carried from a to b."""
    data = _request("step", eq, lam, frame, (a, b), 0, rtol)
    return np.frombuffer(data, complex).reshape(-1, len(frame)).T.copy()


def samples(eq, lam, frame, grid, rtol=1e-10):
    """The frame at every grid point, without normalization: points x order x columns."""
    data = _request("samples", eq, lam, frame, grid, 0, rtol)
    return np.frombuffer(data, complex).reshape(len(grid), -1, len(frame)).transpose(0, 2, 1).copy()


def line(eq, lam, jet, grid, rtol=1e-10):
    """One solution along the grid: its unit jets (points x order) and the increments of log y between the points."""
    jet = np.asarray(jet, complex)
    data = _request("line", eq, lam, jet[:, None], grid, 0, rtol)
    count = len(grid) * jet.size
    return (np.frombuffer(data, complex, count).reshape(-1, jet.size).copy(),
            np.frombuffer(data, complex, offset=16 * count).copy())


def flow(eq, lam, frame, grid, *, discard=0, save=False, rtol=1e-10):
    """Return the final orthonormal frame, column rates and optional time-major frames."""
    data = _request("path" if save else "flow", eq, lam, frame, grid, discard, rtol)
    order, cols = frame.shape
    q = np.frombuffer(data, complex, order*cols).reshape(cols, order).T.copy()
    rates = np.frombuffer(data, float, cols, q.nbytes).copy()
    path = None
    if save:
        path = (np.frombuffer(data, complex, offset=q.nbytes+rates.nbytes)
                .reshape(-1, cols, order).transpose(0, 2, 1).copy())
    return q, rates, path
