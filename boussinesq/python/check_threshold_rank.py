"""A2 (#360). Outgoing resolvent vs flux-normalized density at both edges.
Use ordinary jets in lax3 and transform to D jets (the flux changes sign).
Test the exact free and genus-one diagonal formulas, the ranks of the odd
coefficients on a spatial grid, a smooth resonant layer with unequal tail
moduli, and the open/closed Fourier phases. Use differences only above
1e-3 in the square root coordinate to limit loss at the double root.
"""
import numpy as np
from lax3 import b_matrix, constant, rhs
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import ellipj, ellipk

e1, e2, e3 = 1.2, -.2, -1.
g2 = -4*(e1*e2+e1*e3+e2*e3)
g3 = 4*e1*e2*e3
r = np.sqrt(g2/12)
ec = np.sqrt(2*r**3+g3/4)
m = (e2-e3)/(e1-e3)
period = 2*ellipk(m)/np.sqrt(e1-e3)
change = np.diag([1, -1j, -1])


def bump(x):
    if abs(x) >= .999:
        return 0., 0., 0.
    v = 1-x*x
    b = np.exp(1-1/v)
    return b, -2*x*b/v**2, b*(4*x*x/v**4-2/v**2-8*x*x/v**3)


def background(elliptic, kind, sign):
    length = period if elliptic else 2.

    def zero(x):
        return 0.

    def layer(x):
        return bump(2*x/length-1)[0]

    def parts(x):
        sn, cn, dn, _ = ellipj(x*np.sqrt(e1-e3), m)
        return e3+(e2-e3)*sn**2, 2*(e2-e3)*np.sqrt(e1-e3)*sn*cn*dn

    pot = constant(3.)
    if elliptic:
        pot = (lambda x: -3*parts(x)[0], lambda x: -3*parts(x)[1], zero, zero)
    if kind == "regular":
        pot = (*pot[:2], layer, zero)
    if kind == "step":
        assert not elliptic

        def step(x):
            b, db, ddb = bump(x-1.)
            return 3-2*db-b*b, -2*ddb-2*b*db, -sign*(db+2*b*b)
        pot = (lambda x: step(x)[0], lambda x: step(x)[1], lambda x: step(x)[2], zero)
    return length, pot


def modes(elliptic, sign, s):
    energy = sign*(s*s-(ec if elliptic else 2))
    if elliptic:
        roots = np.roots([1, 0, -g2/4, energy**2-g3/4])

        def jet(y):
            return np.array([1., -energy/(y-e3), -y-2*e3])
        fast = np.argmin(roots.real)
        slow = np.delete(roots, fast)
        order = np.argsort(((slow-r)/s).real)
        return energy, jet(slow[order[0]]), jet(slow[order[1]]), jet(roots[fast])
    roots = np.roots([1, 0, -3, -energy])
    fast = np.argmax(abs(roots-sign))
    slow = np.delete(roots, fast)
    order = np.argsort((sign*(slow-sign)/s).real)
    return energy, *(np.array([1., k, k*k]) for k in (slow[order[1]], slow[order[0]], roots[fast]))


def fundamental(energy, pot, length):
    sol = solve_ivp(rhs, (0, length), np.eye(3, dtype=complex).ravel(), args=(-1j*energy, pot),
                    t_eval=np.linspace(0, length, 13), method="DOP853", atol=3e-14, rtol=2e-13)
    assert sol.success
    return change@sol.y.T.reshape(-1, 3, 3)@change.conj().T


def test(elliptic, kind, sign):
    length, pot = background(elliptic, kind, sign)
    b = -change@b_matrix(pot[0](0))@change.conj().T
    energy = -sign*(ec if elliptic else 2)
    basis = fundamental(energy, pot, length)
    p = np.array([1, -energy/(r-e3), -r-2*e3]) if elliptic else np.array([1, sign, 1])
    beta = 6*r*np.sqrt(2*ec/(3*r))/(r-e3) if elliptic else 2*np.sqrt(3)
    psi = basis[:, 0]@p
    tau = psi[-1]
    if kind == "step":
        assert abs(abs(tau)-np.exp(quad(lambda x: bump(x)[0], -1, 1)[0])) < 1e-9
    coeffs = []
    for s in (.006, .003, .0015, .02j*sign):
        energy, plus, minus, fast = modes(elliptic, sign, s)
        y = fundamental(energy.real, pot, length)
        t = y[-1]
        assert np.max(abs(t.conj().T@b@t-b)) < 1e-10
        a = np.column_stack([t@minus, -plus, -fast])
        inc = np.column_stack([-t@plus, minus, -t@fast])
        out = np.linalg.solve(a, inc)
        states = y[:, 0]@(np.column_stack([plus, np.zeros(3), fast])+np.outer(minus, out[0]))
        modes_in = (fast,) if np.iscomplex(s) else (plus, minus, fast)
        weights = np.array([abs(v.conj()@b@v) for v in modes_in])
        states = states[:, -len(weights):]
        density = (states/weights)@states.conj().T/(2*np.pi)
        u = y[:, 0]
        v = np.linalg.inv(y)[:, :, 2].T
        proj = np.outer(minus, np.linalg.solve(a, t)[0])
        kernel = 1j*(np.tril(u@v)-u@proj@v)
        assert np.max(abs((kernel-kernel.conj().T)/(2j*np.pi)-density)) < 2e-7
        if kind == "unchanged" and np.isreal(s):
            if elliptic:
                root = -minus[2]-2*e3
                exact = 1j*(root-e3)/(3*root**2-g2/4)
            else:
                exact = -1j/(3*minus[1]**2-3)
            assert abs(kernel[0, 0]-exact) < 1e-7
        if np.iscomplex(s):
            continue
        other = np.column_stack([t@plus, -minus, -fast])
        reverse = np.outer(plus, np.linalg.solve(other, t)[0])
        odd = -0.5j*u@(proj-reverse)@v
        coeffs.append(odd/s if kind == "regular" else odd*s)
    approx = (4*coeffs[2]-coeffs[1])/3
    assert np.max(abs(approx-(4*coeffs[1]-coeffs[0])/3)) < 3e-6
    sv = np.linalg.svd(approx, compute_uv=False)
    if kind == "regular":
        assert sv[1] > 1e-3 and sv[2] < 1e-7
    else:
        predicted = 2j*np.outer(psi, psi.conj())/(beta*(1+abs(tau)**2))
        assert abs(approx-predicted).max() < 1e-7 and sv[1] < 1e-7
    print(elliptic, kind, sign, sv[:3])


def higher_orders(elliptic, kind):
    """Recover odd Taylor coefficients by a contour, without differencing.
    Check the predicted ranks on the grid and the right-hand annihilator.
    """
    length, pot = background(elliptic, kind, 1)
    pole = int(kind != "regular")
    b = -change@b_matrix(pot[0](0))@change.conj().T
    circle = .08*np.exp(2j*np.pi*np.arange(32)/32)
    kernels, right = [], []
    for s in circle:
        energy, plus, minus, fast = modes(elliptic, 1, s)
        y = fundamental(energy, pot, length)
        t = y[-1]
        matrix = np.column_stack([t@minus, -plus, -fast])
        proj = np.outer(minus, np.linalg.solve(matrix, t)[0])
        inv = np.linalg.inv(y)[:, :, 2].T
        kernels.append(1j*(np.tril(y[:, 0]@inv)-y[:, 0]@proj@inv))
        right.append(y[:, 0]@np.linalg.solve(t, minus))
        # Transpose, not the Hermitian adjoint at a complex parameter.
        assert np.max(abs(proj-np.outer(minus, minus@b@t)/(minus@b@t@minus))) < 2e-9
    for j in (1, 3):
        g = np.einsum("i,ijk->jk", circle**(-j), kernels)/len(circle)
        n = j+1+pole
        singular = np.linalg.svd(g, compute_uv=False)
        rows = np.array([np.mean(np.array(right)*circle[:, None]**(-k), axis=0) for k in range(n)])
        q = np.linalg.qr(rows.T)[0]
        err = np.linalg.norm(g-(g@q)@q.conj().T)
        print(kind, "rank", n, "last kept", singular[n-1], "residual", err)
        assert singular[n-1] > 1e-7 and singular[n] < 1e-8 and err < 1e-7


def unequal_leads():
    """A smooth transition from k^3-3k to k^3-12k+14.
    Both minima equal -2. The exact slow wave is exp(i integral k(x)dx).
    """
    def step(x):
        z = x-1
        if abs(z) > .99:
            return (1. if z < 0 else 2.), 0., 0.
        d = 1-z*z
        th = np.tanh(z/d)
        a = (1+z*z)/d**2
        da = 2*z*(3+z*z)/d**3
        return 1.5+.5*th, .5*(1-th*th)*a, .5*(1-th*th)*(da-2*th*a*a)

    def coefficients(x):
        k, dk, ddk = step(x)
        return 3*k*k, 6*k*dk, 2-2*k**3-ddk

    pot = (lambda x: coefficients(x)[0], lambda x: coefficients(x)[1],
           lambda x: coefficients(x)[2], lambda x: 0.)
    b = -change@b_matrix(12.)@change.conj().T
    u = fundamental(-2, pot, 2)
    psi = u[:, 0]@np.ones(3)
    assert abs(psi[-1]-np.exp(3j)) < 1e-10
    assert abs(u[-1]@np.ones(3)-psi[-1]*np.array([1, 2, 4])).max() < 1e-10
    expected = 1j*np.outer(psi, psi.conj())/(np.sqrt(3)+np.sqrt(6))

    def residue(s):
        energy, _, minus, _ = modes(False, 1, s)
        roots = np.sort(np.roots([1, 0, -12, 14-energy]))
        rp = np.array([1., roots[-1], roots[-1]**2])
        rm = np.array([1., roots[1], roots[1]**2])
        fast = np.array([1., roots[0], roots[0]**2])
        if s < 0:
            rp, rm = rm, rp
        y = fundamental(energy, pot, 2)
        t = y[-1]
        row = np.linalg.solve(np.column_stack([t@minus, -rp, -fast]), t)[0]
        assert abs(row-rm@b@t/(rm@b@t@minus)).max() < 1e-7
        return -1j*s*np.outer(y[:, 0]@minus, row@np.linalg.inv(y)[:, :, 2].T)
    approx = [(residue(s)+residue(-s))/2 for s in (.006, .003)]
    assert abs((4*approx[1]-approx[0])/3-expected).max() < 1e-7


def simple_edge():
    """Nonconstant periodic coefficients, independent Floquet computation."""
    pot = (lambda x: 3+.2*np.sin(2*np.pi*x), lambda x: .4*np.pi*np.cos(2*np.pi*x),
           lambda x: .1*np.cos(2*np.pi*x), lambda x: -.4*np.pi**2*np.cos(2*np.pi*x))
    b = -change@b_matrix(pot[0](0))@change.conj().T

    def disc(energy):
        ev = np.linalg.eigvals(fundamental(energy, pot, 1)[-1])
        value = np.linalg.det(np.vander(ev))**2
        assert abs(value.imag) < 1e-9
        return value.real

    for sign in (-1, 1):
        center = -2*sign
        edge = brentq(disc, center-.1, center+.1)
        assert abs(disc(edge+.0001)-disc(edge-.0001)) > 1e-4
        fluxes = []
        for s in (.01, .005, .0025):
            closed = np.linalg.eigvals(fundamental(edge-sign*s*s, pot, 1)[-1])
            assert abs(closed).min() < 1-.1*s and abs(closed).max() > 1+.1*s
            ev, vectors = np.linalg.eig(fundamental(edge+sign*s*s, pot, 1)[-1])
            assert np.max(abs(abs(ev)-1)) < 1e-8
            vectors /= vectors[0].copy()
            flux = np.sort(np.diag(vectors.conj().T@b@vectors).real)
            assert flux[0] < 0 < flux[1] and flux[2] > 1
            fluxes.append(flux[:2]/s)
        assert np.max(abs(fluxes[-1]-fluxes[-2])) < .04
        assert abs(sum(fluxes[-1])) < .04


def main():
    simple_edge()
    unequal_leads()
    for elliptic in (False, True):
        for kind in ("unchanged", "regular"):
            higher_orders(elliptic, kind)
    for sign in (-1, 1):
        for elliptic in (False, True):
            for kind in ("unchanged", "regular"):
                test(elliptic, kind, sign)
        test(False, "step", sign)
        for j in range(-1, 8):
            phase = np.exp(-1j*sign*np.pi*(1+j/2)/2)
            assert abs(phase+phase.conjugate()*(-1j*sign)**j) < 1e-12
            assert abs(phase+phase.conjugate()*(1j*sign)**j-2*(j % 2)*phase) < 1e-12
    print("ALL PASS")


if __name__ == "__main__":
    main()
