"""Are f-hat, g-hat second log-derivatives of one tau function?

Flows (2.34): q1_{t_m} = 3 f_{n+1}', q0_{t_m} = 3 g_{n+1}', m = 3n + eps, homogeneous coefficients.
Claim: f_{n+1} = d_x d_{t_m} log tau and g_{n+1} = (1/2) d_{t_2} d_{t_m} log tau. Necessary and checkable:
  (a) d_{t_k} f[m] = d_{t_m} f[k]          (b) d_{t_2} f[m] = 2 g[m]'
"""

import sympy as sp
from check2 import recursion
from jetlib import dx, jet

N = 3
f1, g1 = recursion(1, N)
f2, g2 = recursion(2, N)
ff = {3 * n + 1: f1[n + 1] for n in range(N)} | {3 * n + 2: f2[n + 1] for n in range(N)}
gg = {3 * n + 1: g1[n + 1] for n in range(N)} | {3 * n + 2: g2[n + 1] for n in range(N)}


def dt(e: sp.Expr, m: int) -> sp.Expr:
    v1, v0 = [3 * dx(ff[m])], [3 * dx(gg[m])]
    out = sp.Integer(0)
    for s in e.free_symbols:
        n, k = s.name.split("_")
        v = v1 if n == "q1" else v0
        while len(v) <= int(k):
            v.append(dx(v[-1]))
        out += sp.diff(e, s) * v[int(k)]
    return sp.expand(out)


print("f[1] =", ff[1], " f[2] =", ff[2])
for m in (1, 2, 4, 5, 7):
    print("m =", m, "| d_t2 f[m] - 2 g[m]' =", sp.expand(dt(ff[m], 2) - 2 * dx(gg[m])), flush=True)
for k, m in ((2, 4), (2, 5), (4, 5), (1, 5), (2, 7)):
    print((k, m), "| d_tk f[m] - d_tm f[k] =", sp.expand(dt(ff[m], k) - dt(ff[k], m)), flush=True)
_ = jet
