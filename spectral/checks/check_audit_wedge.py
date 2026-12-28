"""Two-ray variable layer. Compare the additive compound with independently
propagated columns. Check slow row comparison via two tilted paths for both
signs, including bounded holomorphic coefficients flat at the split.
Floating diagnostics only, not a test of analytic interpolation.
"""
from itertools import pairwise

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

omega = np.exp(2j*np.pi/3)
roots = np.array([1, omega, omega**2])
basis = np.vstack([np.ones(3), roots, roots**2])
pairs = [(0, 1), (0, 2), (1, 2)]
mu = np.array([roots[i]+roots[j] for i, j in pairs])


def matrix(x, z):
    flat = np.exp(-0.05/x) if x else 0
    q = 1+x+flat
    dq = 1+0.05*flat/x**2 if x else 1
    p = 2-x*x
    v = np.zeros((3, 3), complex)
    v[2, :2] = [(-1j*p-dq/2)/z**2, -q/z]
    return np.diag(z*roots)+basis.conj().T@v@basis/3


def compound(a):
    # In coordinates (01,02,12) the wedge is the signed reversed cross product.
    j = np.diag([1, -1, 1])[::-1]
    return np.trace(a)*np.eye(3)-j@a.T@j


def run(path, z, shift, wedge=True, free=False):
    y = np.eye(3, dtype=complex)
    for start, end in pairwise(path):
        def rhs(t, vec, x0=start, dx=end-start):
            a = np.diag(z*roots) if free else matrix(x0+t*dx, z)
            if wedge:
                a = compound(a)
            return dx*((a-shift*np.eye(3))@vec.reshape(3, 3)).ravel()
        sol = solve_ivp(rhs, (0, 1), y.ravel(), method="DOP853", atol=2e-14, rtol=3e-13)
        assert sol.success
        y = sol.y[:, -1].reshape(3, 3)
    return y


def cofactor():
    a = sp.Matrix(3, 3, sp.symbols("x:9"))

    def exterior(t):
        return sp.Matrix([[t.extract(i, j).det() for j in pairs] for i in pairs])

    # In the chosen ordering, even the fixed permutation cancels.
    assert (exterior(exterior(a))-a.det()*a).applyfunc(sp.expand).is_zero_matrix
    x, y = sp.symbols("x y", real=True)
    for sign in (-1, 1):
        root = (-1-sign*sp.I*sp.sqrt(3))/2
        assert sp.simplify(x-2*sp.re((x+sp.I*y)*(1+root))+sign*sp.sqrt(3)*y) == 0


def main():
    cofactor()
    for sign in (-1, 1):
        k = int(sign > 0)
        tip = 0.4+sign*0.05j
        z = 3*np.exp(0.31j*sign)
        a = run([0, tip], z, 0, False)
        minors = np.array([[np.linalg.det(a[np.ix_(i, j)]) for j in pairs] for i in pairs])
        assert np.linalg.norm(run([0, tip], z, 0)-minors) < 1e-10
        exact = np.diag(np.exp(z*tip*(mu-mu[k])))
        assert np.linalg.norm(run([0, tip], z, z*mu[k], free=True)-exact) < 1e-11
        assert (tip*(mu[k]-mu[1-k])).real > 0
        assert (tip.conjugate()*(mu[k]-mu[1-k])).real < 0
        errors, areas = [], []
        for r in (20, 40, 80, 160):
            z = r*np.exp(0.31j*sign)
            assert (z*(mu[k]-mu[1-k])).real > 0
            s = z*mu[k]
            shared = run([0, 0.2], z, s)
            sv = np.linalg.svd(shared, compute_uv=False)
            areas.append(float(sv[0]*sv[1]))
            straight = run([0, tip], z, s)[k]
            bent = run([0, 0.2, tip], z, s)[k]
            obs = run([0, 0.6], z, s)[k]
            assert np.linalg.norm(straight-bent) < 1e-10
            errors.append(np.linalg.norm(straight/straight[k]-obs/obs[k]))
            row = run([0, tip], r, r*mu[k])[k]
            assert np.linalg.norm(row-np.eye(3)[k]) < 2/r
        assert max(errors[-2:]) < errors[0]/1000
        assert all(y < x/2 for x, y in pairwise(areas))
        print(sign, "areas", areas, "row distances", list(map(float, errors)))
    print("ALL PASS")


if __name__ == "__main__":
    main()
