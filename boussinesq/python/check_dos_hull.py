"""Almost periodic pairs with the constant background density of states.

Compare successive scalar transformations in all orders with direct Gram
formulas. Inserting a pure exponential must recover both old coefficients
after changing the old amplitude ratios. Test nonconstant modes separately.
"""
from itertools import permutations

import numpy as np


def samples(t, amplitudes, theta):
    alpha = np.sqrt((t**2+2)/3)
    roots = -alpha[:, None] + 1j*t[:, None]*np.array([-1, 1])
    a = np.column_stack((np.ones(len(t)), amplitudes*np.exp(1j*theta)))
    # Jets and half-line Gram matrix at the origin, where phase is theta.
    jet = np.array([(a*roots**j).sum(axis=1) for j in range(3)]).T
    gram = np.sum(-a[:, None, :, None]*a.conj()[None, :, None, :] /
                  (roots[:, None, :, None]+roots.conj()[None, :, None, :]), axis=(2, 3))
    return roots, jet, gram


def direct(jet, gram):
    f, d, dd = jet.T
    inv = np.linalg.inv(gram)
    h = inv@f
    dh = inv@d + h*np.vdot(f, h)
    q = -3*(np.vdot(d, h)+np.vdot(f, dh)).real
    p = -3*(np.vdot(h, dd)+np.vdot(dh, d)).imag
    return np.array([q, p])


def recursive(jet, gram):
    answer = np.zeros(2)
    while len(jet):
        answer += direct(jet[:1], gram[:1, :1])
        f, d, _ = jet[0]
        tau = gram[0, 0].real
        a = gram[1:, 0]/tau
        da = (-jet[1:, 0]*f.conjugate()+a*abs(f)**2)/tau
        dda = (-jet[1:, 1]*f.conjugate()-jet[1:, 0]*d.conjugate()
               + 2*da*abs(f)**2 + 2*a*(d*f.conjugate()).real)/tau
        new = jet[1:]-a[:, None]*jet[0]
        new[:, 1] -= da*f
        new[:, 2] -= 2*da*d + dda*f
        jet = new
        gram = gram[1:, 1:]-a[:, None]*gram[0, 1:]
    return answer


def main():
    t = np.sqrt([1, 5, 31])
    amps = np.array([0.01, -0.025, 0.003])
    rng = np.random.default_rng(160)
    for theta in rng.normal(size=(12, 3)):
        roots, jet, gram = samples(t, amps, theta)
        val = direct(jet, gram)
        for order in permutations(range(3)):
            got = recursive(jet[list(order)], gram[np.ix_(order, order)])
            assert np.linalg.norm(got-val) < 1e-9
        new = roots[-1, 0]
        factors = (roots[:-1]-new)/(roots[:-1]+new.conjugate())
        changed = np.r_[amps[:-1]*factors[:, 0]/factors[:, 1], 0]
        old = direct(jet[:2], gram[:2, :2])
        assert np.linalg.norm(direct(*samples(t, changed, theta)[1:])-old) < 1e-9
    angles = 2*np.pi*np.arange(12)/12
    grid = np.stack(np.meshgrid(angles, angles, angles, indexing="ij"), axis=-1)
    q = np.array([direct(*samples(t, amps, x)[1:])[0] for x in grid.reshape(-1, 3)])
    assert min(abs(np.mean(q[:, None]*np.exp(-1j*grid.reshape(-1, 3)), axis=0))) > 1e-5
    print("ALL PASS")


if __name__ == "__main__":
    main()
