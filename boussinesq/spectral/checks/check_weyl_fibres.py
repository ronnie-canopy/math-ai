"""V.5.5. Half-line pairs giving the same scalar observation of the Weyl line.

Check the transformed differential equation with independent formal jets, the two
endpoint maps, a free closed form and the Taylor factors in I.6.4(ii). Then
integrate two different equations from a distant left endpoint for a nonconstant
background. Impose free data there in BOTH integrations, without transforming
the initial vector. This truncation checks the limiting identities, not exact
equality at finite length. The sign of tau' and conjugation of h matter.
"""

import numpy as np
import sympy as sp
from lax3 import rhs, zeta_plus
from scipy.integrate import solve_ivp

I = sp.I


def symbolic():
    u, v, w, f, g, k, F, G, K, q, dq, p, z, e, E, r, X = sp.symbols(
        "u v w f g k F G K q dq p z e E r X"
    )
    # Capital F,G,K,E denote conjugates. Here r = 1/tau.
    deriv = {u: v, v: w, w: -I*(z+p)*u - q*v - dq*u/2,
             f: g, g: k, k: -I*(e+p)*f - q*g - dq*f/2,
             F: G, G: K, K: I*(E+p)*F - q*G - dq*F/2,
             q: dq, r: r**2*f*F, X: -F*u}

    def d(expr):
        return sp.expand(sum(sp.diff(expr, j)*val for j, val in deriv.items()))

    B = w*F - v*G + u*K + q*u*F
    Bf = k*F - g*G + f*K + q*f*F
    assert sp.expand(d(B) + I*(z-E)*u*F) == 0
    assert sp.expand(d(Bf) + I*(e-E)*f*F) == 0
    t = u - f*X*r
    Q = q - 3*d(f*F*r)
    P = p - 3*d((g*F - f*G)*r/(2*I))
    residual = sp.expand(I*(d(d(d(t))) + Q*d(t) + d(Q)*t/2) - (z+P)*t)
    assert sp.expand(residual - f*r*((z-E)*X + I*B) + f*X*r*(e-E + I*Bf*r)) == 0

    h, H, a, b, m, n = sp.symbols("h H a b m n")
    base = {u: 1, v: m, w: n, f: 0, F: 0}
    for values, want in [
        ({g: 0, G: 0, k: 1, K: 1, E: a}, (1, m, n+I*r/(z-a))),
        ({g: 1, G: 1, k: h, K: H, E: a-I*r/2},
         (1, H+(z-a-I*r/2)*(m-H)/(z-a+I*r/2), n-I*h*r*(m-H)/(z-a+I*r/2))),
    ]:
        sub = base | values
        sub[X] = (-I*B/(z-E)).subs(sub)
        for jet, target in zip((t, d(t), d(d(t))), want, strict=True):
            assert sp.cancel(jet.subs(sub, simultaneous=True)-target) == 0
    # Free double zero, f=x^2/2 at e=0. Check the actual solution directly.
    x, s = sp.symbols("x s")
    tau = b-x**5/20
    wave = 1+x**2*(1-s*x+s**2*x**2/2)/(2*tau*s**3)
    pot = 3*sp.diff(sp.log(tau), x, 2)
    assert sp.cancel(sp.diff(wave, x, 3) + 3*s*sp.diff(wave, x, 2)
                     + (3*s**2+pot)*sp.diff(wave, x) + (pot*s+sp.diff(pot, x)/2)*wave) == 0
    assert [sp.diff(wave, x, j).subs(x, 0) for j in range(3)] == [1, 0, 1/(b*s**3)]
    print("Exact transformed equation, endpoint jets and free wave passed")


def moments():
    omega = (-1+I*sp.sqrt(3))/2
    for j in range(13):
        a, b = (1-omega)**j, (1-omega.conjugate())**j
        coef = (omega**2*a-omega*b)/sp.sqrt(3)
        expected = -2*I*sp.sqrt(3)**(j-1)*sp.sin((j+4)*sp.pi/6)
        assert sp.expand(coef-expected) == 0
    print("Taylor factors of the p term in delta m2 through degree 12 passed")


def numerical():
    def profile(x):
        return np.exp(-0.4/(x+1)**2) if x > -1 else 0.

    def derivative(x):
        return profile(x)*0.8/(x+1)**3 if x > -1 else 0.

    pot = (profile, derivative, lambda x: 0.3*profile(x)*np.cos(4*x), None)
    opts = {"method": "DOP853", "rtol": 2e-12, "atol": 2e-14}
    alpha, tau0 = 0.37, 1.2
    for h in (None, 0, 0.6-0.4j):
        nu = 0 if h is None else 1/(2*tau0)
        init = [0, 0, 1] if h is None else [0, 1, h]

        def system(x, y, nu=nu):
            return np.r_[rhs(x, y[:3], nu-1j*alpha, pot), -abs(y[0])**2]

        seed = solve_ivp(system, (0, -16), np.array(init+[tau0], complex), dense_output=True, **opts)
        assert seed.success and seed.t[-1] == -16

        def sharp(x, y, z, seed=seed):
            f, g, k, tau = seed.sol(x)
            R = abs(f)**2/tau.real
            S = g*f.conjugate()/tau.real
            dR = 2*S.real+R**2
            dS = (k*f.conjugate()+abs(g)**2)/tau.real + S*R
            ddR = 2*dS.real+2*R*dR
            jet = rhs(x, y, z, pot)
            jet[2] += 3*dR*y[1] + (1.5*ddR + 3j*dS.imag)*y[0]
            return jet

        errors = []
        for length in (4, 16):
            worst = 0.
            for lam in (alpha+1j/(2*tau0), -1.3+1.7j, 1.1+1.6j):
                s = zeta_plus(lam)
                data = np.array([1, s, s*s], complex)
                z = -1j*lam
                before = solve_ivp(rhs, (-length, 0), data, args=(z, pot), **opts)
                after = solve_ivp(sharp, (-length, 0), data, args=(z,), **opts)
                assert before.success and after.success
                m, n = before.y[1:, -1]/before.y[0, -1]
                if h is None:
                    want = [m, n+1j/(tau0*(lam-alpha))]
                else:
                    d = -2j*nu*(m-np.conj(h))/(lam-alpha+1j*nu)
                    want = [m+d, n+h*d]
                worst = max(worst, np.max(abs(after.y[1:, -1]/after.y[0, -1] - want)))
            errors.append(worst)
        print(f"h={h}: maximum endpoint error from -4 and -16: {errors[0]:.2e}, {errors[1]:.2e}")
        assert errors[1] < 2e-7 and errors[1] < errors[0]/1000


def main():
    symbolic()
    moments()
    numerical()
    print("ALL PASS")


if __name__ == "__main__":
    main()
