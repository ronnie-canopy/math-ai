"""The two-sided form of the projection bound in notes/mean-multiplicity.md (#228).

H = i d^3 + i q d + i q'/2 - p, z = E + i/L, jets (y, y', y'').
P = P(z) projects onto the left Weyl space V(z) along the right one. G_-(z), G_+(z) are the means of |y|^2 over [-L,
0] and [0, L] for solutions at the energy z itself, and gamma is the least eigenvalue of (I + G_-)^(-1) + (I +
G_+)^(-1). Claim: c / |P|^2 <= gamma <= C / |P| at every real E, L >= 1.

Coefficients: the pair with the embedded eigenvalue 8/(3 sqrt 3) of check_mean_multiplicity.py, and two bumps with no
symmetry. Tested: the flux identity behind the lower bound (w*G_-w <= B(w,w)/2 on V, the same on the right),
the lower bound with the constant that the proof gives, and the upper bound,
whose constant is only bounded over the sample. P is computed from the exact exponentials at |x| = 18.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp

NODES, WEIGHTS = leggauss(160)
CUT = 18.0


def sech(x):
    return 1/np.cosh(x)


def soliton(x):
    q = 3*sech(x)**2
    return q, -2*q*np.tanh(x), -q/np.sqrt(3)      # q, q', p


def bumps(x):
    a, b = sech(x+1.3), sech(1.7*(x-2))
    q = 2.1*a*a-1.4*b*b
    dq = -4.2*a*a*np.tanh(x+1.3)+4.76*b*b*np.tanh(1.7*(x-2))
    return q, dq, 1.2*a*a+.5*b*b


def matrix(x, z, pot):
    q, dq, p = pot(x)
    return np.array([[0, 1, 0], [0, 0, 1], [-1j*(z+p)-dq/2, -q, 0]])


def solve(z, pot, side, start, data, points=None):
    def rhs(x, y):
        return (matrix(x, z, pot)@y.reshape(3, -1)).ravel()
    end = 0. if points is None else points[-1]
    sol = solve_ivp(rhs, (start, end), data.astype(complex).ravel(), method="DOP853", rtol=1e-11, atol=1e-13,
                    t_eval=points)
    assert sol.success
    return sol.y


def weyl(z, pot, side):
    """An orthonormal basis of the jets at 0 of the solutions that are square integrable at side * infinity."""
    k = np.roots([1, 0, 0, -z])                      # y = exp(i k x): H y = k^3 y
    k = k[side*k.imag > 0]
    data = (1j*k)**np.arange(3)[:, None]
    y = solve(z, pot, side, side*CUT, data)[:, -1].reshape(3, -1)
    return np.linalg.qr(y)[0]


def flux(pot):
    """B with (Hf) conj(g) - f conj(Hg) = i B(f, g)', at x = 0, as g* B f."""
    q = pot(0.)[0]
    return np.array([[q, 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)


def main():
    worst = [np.inf, 0.]
    for name, pot, energies in (("soliton", soliton, [8/(3*np.sqrt(3)), 1., -1.]),
                                ("bumps", bumps, [-2., -.3, .4, 1.5])):
        b = flux(pot)
        for energy in energies:
            for length in (1, 2, 4, 8, 16):
                z = energy+1j/length
                left, right = weyl(z, pot, -1), weyl(z, pot, 1)
                assert left.shape[1]+right.shape[1] == 3
                inverse = np.linalg.inv(np.hstack((left, right)))
                proj = left@inverse[:left.shape[1]]
                p = np.linalg.norm(proj, 2)
                carrier, gram = np.zeros((3, 3), complex), []
                for side in (-1, 1):
                    t = side*length*(NODES+1)/2
                    y = solve(z, pot, side, 0., np.eye(3), t)[:3].T
                    rows = np.sqrt(WEIGHTS[:, None]/2)*y
                    _, s, vh = np.linalg.svd(rows, full_matrices=False)
                    carrier += (vh.conj().T/(1+s*s))@vh
                    gram.append(rows)
                for space, rows, sign in ((left, gram[0], 1), (right, gram[1], -1)):
                    gap = sign*space.conj().T@b@space/2-(rows@space).conj().T@(rows@space)
                    assert np.linalg.eigvalsh(gap)[0] > -1e-7
                gamma = np.linalg.eigvalsh(carrier)[0]
                # the decomposition v = Pv + (v - Pv) costs at most (1 + |B|/2)(p^2 + (1 + p)^2)
                bound = 1/((1+np.linalg.norm(b, 2)/2)*(p*p+(1+p)**2))
                assert gamma >= bound
                assert gamma*p < 20
                worst = [min(worst[0], gamma*p*p), max(worst[1], gamma*p)]
                print(f"{name:8s} E={energy:7.4f} L={length:3d} |P|={p:8.3f} gamma={gamma:.3e} gamma|P|={gamma*p:.3f} gamma|P|^2={gamma*p*p:.3f}")
    print("min gamma |P|^2, max gamma |P|:", np.round(worst, 4))


if __name__ == "__main__":
    main()
