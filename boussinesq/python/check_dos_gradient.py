"""Check the gradient remainder in the cubic density-of-states inequality.
Use a periodic Riccati variable with zero mean so that the positive
ground state is periodic. Verify the exact integrated remainder by Fourier
quadrature without estimating the spectral bottom by truncation.
"""
import numpy as np
import sympy as sp


def main():
    x, y = sp.symbols("x y")
    # x = a'', y = a a'. The leftover quadratic form has determinant zero.
    quadratic = (x/2-y)**2 + 3*y**2
    assert sp.expand(28*quadratic - 4*(x-5*y)**2 - 3*(x+2*y)**2) == 0
    rng = np.random.default_rng(159)
    t = 2*np.pi*np.arange(256)/256
    for period in (1, 5, 32):
        freq = np.arange(1, 9)[:, None]
        for m in (-10, 0, 3):
            for _ in range(10):
                amps = rng.normal(size=(8, 1)) + 1j*rng.normal(size=(8, 1))
                terms = np.exp(1j*freq*t)*amps/freq**2
                a, da, dda = ((terms*(2j*np.pi*freq/period)**j).sum(axis=0).real for j in range(3))
                b = 3*a*a+m
                q = -3*da-b
                dq = -3*(dda+2*a*da)
                grad = np.mean(dq**2)
                invariant = np.mean(0.75*dq**2-q**3)+q.mean()**3
                slack = invariant-3*m*q.var()-(9/28)*grad
                expected = (27/7)*np.mean((dda-5*a*da)**2)
                expected += np.mean((b-b.mean())**2*(b+2*b.mean()-3*m))
                assert expected > 0 and np.isclose(slack, expected, rtol=1e-10)
                assert grad >= (2*np.pi/period)**2*q.var()
    print("ALL PASS")


if __name__ == "__main__":
    main()
