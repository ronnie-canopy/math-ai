"""Map a function over many independent inputs (energies, points) on all cores of this computer.

The function must be defined at module level (it is sent to the worker processes by name), and so must everything it
receives: build objects such as potentials made of lambdas inside the function or in `initializer`, which runs once in
each worker. Results come back in the order of the inputs. With PARALLEL=0 in the environment everything runs in this
process, for debugging.
"""

import os
from collections.abc import Callable, Iterable
from concurrent.futures import ProcessPoolExecutor

import numpy as np


def pmap(func: Callable, items: Iterable, initializer: Callable | None = None) -> np.ndarray:
    items = list(items)
    if os.environ.get("PARALLEL") == "0":
        if initializer is not None:
            initializer()
        return np.array([func(v) for v in items])
    workers = os.cpu_count() or 1
    chunk = max(1, len(items) // (8 * workers))  # small chunks: the efficiency cores are slower, so balance the load
    with ProcessPoolExecutor(max_workers=workers, initializer=initializer) as ex:
        return np.array(list(ex.map(func, items, chunksize=chunk)))
