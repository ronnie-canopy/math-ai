"""Opt-in local bridge to BoussinesqTransfer.jl. Use tools/run_checks.py --julia."""
import atexit
import os
import subprocess
import threading
from pathlib import Path

import numpy as np

ENABLED = os.environ.get("BSQ_TRANSFER") == "julia"
_worker = None
_lock = threading.Lock()


@atexit.register
def _close():
    global _worker
    if _worker is not None:
        worker, _worker = _worker, None
        worker.stdin.close()
        worker.wait()
        worker.stdout.close()


def _request(op, kind, lam, frame, grid, discard, rtol):
    global _worker
    if kind not in ("weak", "strong"):
        raise ValueError("unknown fifth-order family")
    y = np.asarray(frame, dtype=np.complex128)
    x = np.asarray(grid, dtype=np.float64)
    if y.ndim != 2 or y.shape[0] != 5 or not 1 <= y.shape[1] <= 5:
        raise ValueError("expected a frame of size 5 by 1..5")
    if x.ndim != 1 or not 2 <= x.size <= 1_000_000:
        raise ValueError("expected a grid with 2..1000000 points")
    cols = y.shape[1]
    z = complex(lam)
    header = f"{op} {kind} {z.real} {z.imag} {cols} {x.size} {int(discard)} {float(rtol)}\n"
    size = y.nbytes * (x.size if op == "samples" else 1)
    if op in ("flow", "path"):
        size += 8 * cols
    if op == "path":
        size += y.nbytes * x.size
    with _lock:
        if _worker is None:
            path = Path(__file__).with_name("transfer_worker.jl")
            _worker = subprocess.Popen(["julia", "--startup-file=no", "--threads=1", str(path)],
                                       stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        _worker.stdin.write(header.encode("ascii") + y.tobytes(order="F") + x.tobytes())
        _worker.stdin.flush()
        result = _worker.stdout.read(size)
        if len(result) != size:
            raise RuntimeError(f"Julia transfer failed during {op} at energy {z}. See worker stderr.")
    return result


def step(kind, lam, frame, a, b, rtol=1e-10):
    data = _request("step", kind, lam, frame, (a, b), 0, rtol)
    return np.frombuffer(data, complex).reshape(-1, 5).T.copy()


def samples(kind, lam, frame, grid, rtol=1e-10):
    data = _request("samples", kind, lam, frame, grid, 0, rtol)
    return np.frombuffer(data, complex).reshape(len(grid), -1, 5).transpose(0, 2, 1).copy()


def flow(kind, lam, frame, grid, *, discard=0, save=False, rtol=1e-10):
    """Return the final orthonormal frame, column rates and optional time-major frames."""
    data = _request("path" if save else "flow", kind, lam, frame, grid, discard, rtol)
    cols = frame.shape[1]
    q = np.frombuffer(data, complex, 5*cols).reshape(cols, 5).T.copy()
    rates = np.frombuffer(data, float, cols, q.nbytes).copy()
    path = None
    if save:
        path = np.frombuffer(data, complex, offset=q.nbytes+rates.nbytes).reshape(-1, cols, 5).transpose(0, 2, 1).copy()
    return q, rates, path
