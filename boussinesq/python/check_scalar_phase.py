"""IX.6.3, thm:scalarphase. Test the null-column reconstruction.

Exact checks for all affine phase arcs, plus DOP853 propagation of the
full matrix over a broken path, compared to independent quadrature.
The free segment uses lax3. Jumps of logarithmic speed are additive in
the real part of v/u only after converting back from log coordinates.
Tolerance 2e-9 allows amplification of 2e-13 step errors by the chart.
"""
import numpy as np
import sympy as sp
from lax3 import b_matrix, constant, monodromy
from scipy.integrate import quad, solve_ivp


def shear(z, t):
    return np.array([[1, 0, 0], [z, 1, 0], [abs(z)**2/2+1j*t, z.conjugate(), 1]])


def main():
    l = sp.Symbol("l", real=True)
    d = 3*l**2/4-1
    z = 1+sp.I*l/2
    m = z*z+d*z/2
    assert sp.expand(sp.re(m)-z*sp.conjugate(z)/2) == 0
    assert sp.expand(sp.re((d+z)*m)) == 0
    # Sharp length threshold on the positive real ray, including A=B=1.
    a, b, t = sp.symbols("a b t", positive=True)
    loss = 1-1/b
    length_ratio = 1-loss*(1-t)
    cost = loss*(1/t-1)
    assert sp.simplify(((1+cost)*b-1)*length_ratio-(cost+b-1)) == 0
    assert sp.factor(1-(a+b-2)/(a*b-1)) == (a-1)*(b-1)/(a*b-1)
    for A0, B0 in [(1, 1), (2, 1), (1, 2), (3, 4)]:
        tau = (B0-1)/(A0*B0-1) if B0 > 1 else 1.
        T0 = shear(B0-1, 0) @ monodromy(0, 0, constant(), 2) @ shear(A0-1, 0)
        if tau < 1:
            T0 = (monodromy(0, 0, constant(), 2*(1-tau)/B0)
                  @ shear((B0-1)/tau, 0) @ monodromy(0, 0, constant(), 2*tau))
        assert abs(T0[0, 2]-2)+abs(T0[0, 1]-2*A0)+abs(T0[1, 2]-2*B0) < 2e-9
    J = b_matrix(0)
    for slopes in [(0., 0., 0.), (.4, -.7, .25), (1.2, -.6, -1.)]:
        s, beta, theta, A = -1.5, 0., 0., 1.
        length = 2*np.exp(s)
        predicted = length
        T = monodromy(0, 0, constant(), length)
        for slope, jump in zip(slopes, [0., .17, .06], strict=True):
            beta += jump if any(slopes) else 0
            k = .75*slope**2
            Z = 1+.5j*slope
            M = Z*Z+(k-1)*Z/2
            b0 = np.exp(beta-s)
            u, v, w = T[:, 2]
            delta = b0*Z-v/u
            assert delta.real > -2e-9
            T = shear(delta, (b0*b0*M-w/u-delta.conjugate()*v/u).imag) @ T

            def rhs(t, vec, b0=b0, k=k, Z=Z, M=M):
                b = b0*np.exp((k-1)*t)
                r = b**3*((k-1+Z)*M).imag
                P = np.array([[0, 1, 0], [0, 0, 1], [1j*r, 0, 0]])
                return (2/b*P @ vec.reshape(3, 3)).ravel()

            sol = solve_ivp(rhs, (0, .5), T.ravel(), method="DOP853", rtol=2e-13, atol=2e-14)
            assert sol.success
            T = sol.y[:, -1].reshape(3, 3)
            A += quad(lambda t, s=s, beta=beta, k=k, theta=theta, slope=slope: np.exp(-s-t)
                      * (1-np.exp(-beta-k*t)*np.cos(3*(theta+slope*t))), 0, .5)[0]
            length += 2*np.expm1((1-k)/2)/(b0*(1-k))
            predicted += quad(lambda t, s=s, beta=beta, k=k: 2*np.exp(s+t-beta-k*t), 0, .5)[0]
            beta += k/2
            theta += slope/2
            s += .5
        assert abs(predicted-length) < 2e-12 and length <= 2+2e-12
        C = T[0, 2]
        assert abs(C-2*np.exp(1j*theta)) < 2e-9
        assert abs((T[0, 1]/C).real-A) < 2e-9
        assert abs((T[1, 2]/C).real-np.exp(beta)) < 2e-9
        assert np.max(abs(T.conj().T@J@T-J)) < 2e-9
        P = shear(-1j*(T[1, 2]/C).imag, -(T[2, 2]/C-1j*(T[1, 2]/C).imag*(-T[1, 2]/C)).imag)
        Q = shear(1j*(T[0, 1]/C).imag, -(T[0, 0]/C+1j*(T[0, 1]/C).imag*T[0, 1]/C).imag)
        W = np.array([[0, 0, C], [0, -C.conjugate()/C, 0], [1/C.conjugate(), 0, 0]])
        assert np.max(abs(P@T@Q-shear(np.exp(beta), 0)@W@shear(A, 0))) < 2e-9
        print("A B phase length", A, np.exp(beta), theta, length)
    print("ALL PASS")


if __name__ == "__main__":
    main()
