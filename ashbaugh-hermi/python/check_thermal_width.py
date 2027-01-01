"""Codex. Unit interval tests for the static force and partial translation."""
import numpy as np
from check_moving_traps import box_cost
from scipy.special import logsumexp

g = 3*np.pi**2


def pressure(t, force, size):
    i = np.arange(1, size+1)
    diff = i[:, None]-i
    pos = np.where(diff % 2, 2/((i[:, None]+i)*np.pi)**2
                   - 2/(np.where(diff, diff, 1)*np.pi)**2, 0.)
    levels = np.linalg.eigvalsh(np.diag((np.pi*i)**2)-force*pos)
    return logsumexp(-t*levels)/t


def run():
    margins = []
    errors = []
    for t in (.02, .16, 1.2):
        # Intermediate times also test the conjectural stronger choice.
        gamma2 = max(24/t, g*g)
        for q in (1., 10., 50., 200., 900.):
            shifts = [pressure(t, q, n)-pressure(t, 0., n) for n in (30, 48)]
            assert abs(shifts[1]-shifts[0]) < 1e-5
            assert 0 < shifts[1] <= q*q/gamma2
        for scale in (.25, 1.):
            c = scale*min(t, 1.)*np.array([[.7, -.12], [.2, .08]])
            nu = 2*np.pi*np.arange(1, 3)/t
            h = c*gamma2/(gamma2+nu**2)
            r = c-h
            primal = t/8*np.sum(nu**2*h**2+gamma2*r**2)
            dual = t/8*np.sum(nu**2*h**2+2*nu**2*h*r-nu**4*h**2/gamma2)
            assert abs(primal-dual) < 1e-12
            costs = [box_cost(c, t, n, steps)[0] for n, steps in
                     ((24, 1000), (32, 2000))]
            errors.append(abs(costs[0]-costs[1])/costs[1])
            margins.append(costs[1]/primal)
    print("15 forces, 6 motions. Max relative change", max(errors),
          "minimum cost / bound", min(margins))
    assert max(errors) < .002 and min(margins) > 1


if __name__ == "__main__":
    run()
