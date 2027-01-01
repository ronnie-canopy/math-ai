"""VII, thm:localizedslopes. Boundary determinant with prescribed interior zeros.

A cubic soliton and an insertion on a nonconstant smooth background. Test a real
embedded state on a short interval (long transfer destroys the small column),
a repeated and a close interpolation node on a nonconstant interval, the exterior
norm bound for sampled rows, and the disk kernel. These are finite tests, not tests
of ergodicity or the infinite-volume limit. Uses double precision.
"""
from itertools import combinations

import lax3
import numpy as np
from check_transform import COMPACT, Transformed
from scipy.integrate import quad, simpson, solve_ivp


def transfer(z, grid, pot):
    sol = solve_ivp(lax3.rhs, (grid[0], grid[-1]), np.eye(3, dtype=complex).ravel(), args=(-1j*z, pot),
                    t_eval=grid, method="DOP853", rtol=2e-12, atol=1e-13)
    assert sol.success
    return sol.y.T.reshape(-1, 3, 3)


def boundary(t):
    return np.vstack([t[0, 1:, :], t[-1, 0, :]])


def corrected(t, waves, grid):
    # waves has columns of solutions at the interpolation energies.
    col = waves[:, 0, :]
    gram = simpson(col.conj()[:, :, None]*col[:, None, :], x=grid, axis=0)
    obs = simpson(col.conj()[:, :, None]*t[:, 0, None, :], x=grid, axis=0)
    return boundary(t)-boundary(waves)@np.linalg.solve(gram, obs)


def inserted(base, name):
    # Independent construction of the normalized state at 1 using the
    # exact free tail on the right, integrated backwards.
    k = np.exp(2j*np.pi/3)
    reach = 7.
    grid = np.linspace(-2.5, 2.5, 501)

    def ode(x, v):
        return np.append(lax3.rhs(x, v[:3], -1j, base), -abs(v[0])**2)
    ini = np.exp(1j*k*reach)
    f = solve_ivp(ode, (reach, grid[0]), [ini, 1j*k*ini, -k*k*ini, abs(ini)**2/(2*k.imag)],
                  method="DOP853", dense_output=True, rtol=5e-13, atol=1e-15)
    assert f.success
    alpha = 1/(2*k.imag)
    dressed = Transformed(base, lambda x: f.sol(x)[:3], 0, lambda x: alpha+f.sol(x)[3].real)
    v = f.sol(grid)
    g, gx, gxx = v[:3]
    tau = alpha+v[3].real
    h = g/tau
    hx = (gx+h*abs(g)**2)/tau
    hxx = (gxx+2*hx*abs(g)**2+2*h*(gx*g.conj()).real)/tau
    w = np.stack([h, hx, hxx], axis=1)[:, :, None]
    if name == "free":
        assert np.max(abs(h - k.imag*np.exp(1j*k.real*grid)/np.cosh(k.imag*grid))) < 1e-9
    t = transfer(1., grid, dressed.potential())
    jet_err = np.max(abs((t@w[0])-w))
    mat = corrected(t, w, grid)
    err = np.linalg.norm(mat@w[0])
    print(f"{name}: state {jet_err:.2e}, corrected boundary residual {err:.2e}")
    assert jet_err < 1e-7 and err < 1e-7
    assert abs(np.linalg.det(boundary(t))) > 1e-4
    assert abs(np.linalg.det(mat)) < 1e-6


def many():
    grid = np.linspace(-1.5, 1.5, 301)
    # The three columns are finite-window solutions only. Their Gram is
    # nonsingular even when the two energies coincide.
    ts = [transfer(z, grid, COMPACT) for z in (0.7, 0.70000001)]
    waves = np.concatenate([ts[0][:, :, :2], ts[1][:, :, 2:]], axis=2)
    assert np.linalg.norm(corrected(ts[0], waves, grid)[:, :2]) < 2e-10
    assert np.linalg.norm(corrected(ts[1], waves, grid)[:, 2]) < 2e-10
    t = transfer(0.6+0.15j, grid, COMPACT)
    assert abs(np.linalg.det(boundary(t))-t[-1, 0, 0]) < 1e-12
    worst = 0.
    for i, j, k in combinations(range(0, 301, 20), 3):
        rows = np.stack([t[i, 0], t[j, 1], t[k, 2]])
        bound = abs(np.linalg.det(t[i]))
        for start, end, rank in ((i, j, 2), (j, k, 1)):
            s = np.linalg.svd(t[end]@np.linalg.inv(t[start]), compute_uv=False)
            bound *= np.prod(s[:rank])
        worst = max(worst, abs(np.linalg.det(rows))/bound)
    print(f"sampled determinant over exterior bound: max {worst:.4f}")
    assert 0 < worst < 1+1e-10


def disk():
    def kernel(t):
        return -np.log(t)-(1-t*t)/2
    assert abs(2*quad(kernel, 0, 1)[0]-4/3) < 1e-12
    for d in [0.02, 0.3, 0.999]:
        avg = quad(lambda r, d=d: 2*r*np.log(max(r, d)/d), 0, 1, points=[d])[0]
        assert abs(avg-kernel(d)) < 1e-12
    # Off-axis area mass contributes O(r^2), axial length contributes O(r).
    assert abs(quad(lambda r: 2*r*kernel(r), 0, 1)[0]-0.25) < 1e-12


def main():
    disk()
    inserted((lambda x: 0.,)*4, "free")
    inserted(COMPACT, "compact")
    many()
    print("ALL PASS")


if __name__ == "__main__":
    main()
