"""Part V, Theorem 3.7: one Green matrix at finitely many sites, every subset of a
finite list of energies as the exact point spectrum.

A. Background. Smooth compactly supported q_1, p (sums of bumps) are found by least
   squares so that at the energies LAMBDAS the right decaying solution (free
   e^{-conj(zeta) x} right of the support) vanishes at both SITES. This is an
   numerical example of the prescribed zeros. The jets at the sites are then multiples of
   (0, 0, 1) (the null-vector lemma), and the left coefficients of the solutions in
   the free basis show that neither energy is an eigenvalue. A scan of the right
   solution's left coefficients on [-30, 30] looks for other eigenvalues (evidence
   only: a finite window and a grid).
B. Insertion. Proposition 3.2 applied to every subset, in both orders for the pair:
   the transformed coefficients are evaluated from the solution and tau, which are
   integrated together, so the second insertion uses the right solution of the
   first transformed operator found by integration. Check the zeros of the new
   right solution, ||f/tau||^2 = 1/alpha and the additional left
   coefficient prediction (r_j - r_i)/(r_j + conj(r_i)).
C. Green matrices. All four entries G(x_j, x_k, z) at the two sites, for z = 2i and
   1 + 0.7i, by solving each equation separately (source jump in canonical jets) as in
   check_hidden_sites.py. They agree for the five constructions. Compare both
   coefficients after the two insertion orders on a mesh.

Traps: tail truncation at +-END is common to all computations; tau is started at END
with the free tail integral. Integrate the right solution leftwards (it is the
dominant direction there).
"""

import time

import numpy as np
from lax3 import lagrange_form
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

SITES = np.array([-3., 0.])
LAMBDAS = (2.0, -3.0)
END = 16.
LEFT, MIDDLE, RIGHT = (-4.5, -3.), (-3., 0.), (0., 3.)
LEFT_PAIR = (0.8, 0.5)   # fixed bump amplitudes on the left interval (no condition there)


def integrate(rhs, start, stop, v, dense=True):
    sol = solve_ivp(rhs, (start, stop), v, method='DOP853', rtol=1e-11,
                    atol=1e-13, max_step=.05, dense_output=dense)
    assert sol.success
    return sol


def bumps(x, interval):
    """Three smooth bumps with support in the closed interval, centres at its quarters."""
    a, b = interval
    t = (x-a-(b-a)*np.array([.25, .5, .75]))/((b-a)/4)
    out = np.zeros(3)
    inside = abs(t) < 1
    out[inside] = np.exp(1-1/(1-t[inside]**2))
    return out


def piece(params, interval):
    def pair(x):
        if not interval[0] < x < interval[1]:
            return 0., 0.
        phi = bumps(x, interval)
        return float(phi @ params[:3]), float(phi @ params[3:])
    return pair


def background(params):
    """Sum of the three pieces; params = (middle 6, right 6)."""
    pieces = [piece(np.array([0, LEFT_PAIR[0], 0, 0, LEFT_PAIR[1], 0]), LEFT),
              piece(params[:6], MIDDLE), piece(params[6:], RIGHT)]

    def pair(x):
        q, p = 0., 0.
        for pc in pieces:
            dq, dp = pc(x)
            q, p = q+dq, p+dp
        return q, p
    return pair


def roots(lam):
    """zeta (|arg| <= pi/6, grows to the right), ik, -conj(zeta) for real lam != 0."""
    z = -1j*lam
    rts = [abs(z)**(1/3)*np.exp(1j*(np.angle(z)+2*np.pi*m)/3) for m in range(3)]
    zeta = max(rts, key=lambda r: r.real)
    ik = min(rts, key=lambda r: abs(r.real))
    return zeta, ik, -zeta.conjugate()


def rhs_factory(pair, energy):
    def rhs(x, y):
        q, p = pair(x)
        return [y[1], y[2]-q*y[0]/2, -1j*(energy+p)*y[0]-q*y[1]/2]
    return rhs


def right_solution(pair, lam, with_tau=None):
    """Right decaying solution at real lam, normalized as e^{-conj(zeta) x} at END.
    With with_tau = alpha, also tau = alpha + int_x^inf |f|^2."""
    s = roots(lam)[2]
    v = [np.exp(s*END), s*np.exp(s*END), s*s*np.exp(s*END)]
    base = rhs_factory(pair, lam)
    if with_tau is None:
        return integrate(base, END, -END, v)
    tail = abs(v[0])**2/(-2*s.real)

    def rhs(x, y):
        return base(x, y[:3])+[-abs(y[0])**2]
    return integrate(rhs, END, -END, v+[with_tau+tail])


def left_coefficients(jet, lam, x):
    """Coefficients of a jet at x (where the coefficients vanish) in the free basis."""
    basis = np.array([[np.exp(r*x), r*np.exp(r*x), r*r*np.exp(r*x)] for r in roots(lam)]).T
    return np.linalg.solve(basis, jet)


def piece_residuals(params, interval, start_jet):
    """Three real coordinates per energy at the left end. The null relation
    gives 2 Re(v1/v3) = |v2/v3|^2, so Re(v1/v3) loses first-order accuracy."""
    pair = piece(params, interval)
    out = []
    for lam in LAMBDAS:
        y = integrate(rhs_factory(pair, lam), interval[1], interval[0], start_jet(lam),
                      dense=False).y[:, -1]
        out += [(y[0]/y[2]).imag, (y[1]/y[2]).real, (y[1]/y[2]).imag]
    return np.array(out)


def solve_piece(interval, start_jet, name):
    t0 = time.time()
    # Rounded initial guesses from continuing the +/-2 fit of check_hidden_weights to -3.
    guess = [16., -5., 16., .5, .29, .5] if interval == MIDDLE else [10.35, -.36, 8.54, .37, 1.12, .17]
    fit = least_squares(piece_residuals, guess, args=(interval, start_jet),
                        xtol=1e-14, ftol=1e-14, gtol=1e-14)
    print(f'A. {name} piece: residual {np.max(abs(fit.fun)):.1e}, '
          f'{time.time()-t0:.0f} s, amplitudes {np.round(fit.x, 3)}', flush=True)
    assert np.max(abs(fit.fun)) < 1e-11
    return fit.x


def find_background():
    def decaying(lam):
        s = roots(lam)[2]
        return [1+0j, s, s*s]
    middle = solve_piece(MIDDLE, lambda lam: [0j, 0j, 1+0j], 'middle (e_3 to e_3)')
    right = solve_piece(RIGHT, decaying, 'right (decaying to e_3)')
    return np.concatenate([middle, right])


def insert(pair, lam, alpha):
    """Proposition 3.2 at real lam with the right solution of pair."""
    sol = right_solution(pair, lam, with_tau=alpha)

    def new(x):
        q, p = pair(x)
        y = sol.sol(x)
        f, df, ddf, tau = y[0], y[1], y[2]-q*y[0]/2, y[3].real
        a2 = abs(f)**2
        dlog2 = -2*(df*f.conjugate()).real/tau-a2*a2/tau**2
        dim = (ddf*f.conjugate()).imag/tau+(df*f.conjugate()).imag*a2/tau**2
        return q+3*dlog2, p-3*dim
    return new, sol


def green(z, pair):
    def flow(start, stop, v, energy):
        return integrate(rhs_factory(pair, energy), start, stop, v).sol

    r = (-1j*z)**(1/3)
    s = -r.conjugate()
    left = flow(-END, SITES[-1], [1, r, r*r], z)(SITES)
    right = flow(END, SITES[0], [1, s, s*s], z.conjugate())(SITES)
    result = np.empty((len(SITES), len(SITES)), complex)
    for j, t in enumerate(SITES):
        v, u = left[:, j], right[:, j]
        c = 1j*u[0].conjugate()/lagrange_form(v, u, 0.)
        result[:j+1, j] = c*left[0, :j+1]
        if j+1 < len(SITES):
            after = c*v-np.array([0, 0, 1j])
            result[j+1:, j] = flow(t, SITES[-1], after, z)(SITES[j+1:])[0]
    return result


def main():
    params = find_background()
    pair0 = background(params)
    xl, xr = LEFT[0], RIGHT[1]
    for lam in LAMBDAS:
        sol = right_solution(pair0, lam)
        jets = sol.sol(SITES)
        assert np.max(abs(jets[:2]))/np.min(abs(jets[2])) < 1e-8
        c = left_coefficients(sol.sol(xl), lam, xl)
        print(f'   lambda={lam}: jets at sites ~ (0,0,1), left coefficients |zeta|,|ik|,|-zeta*|: '
              f'{np.round(abs(c), 4)}')
        assert abs(c[1])+abs(c[2]) > 1e-2
    worst = np.inf
    for mu in np.linspace(-30, 30, 601):
        if abs(mu) < 1e-9:
            continue
        sv = roots(mu)[2]
        jet = integrate(rhs_factory(pair0, mu), xr, xl, [1, sv, sv*sv], dense=False).y[:, -1]
        # Normalize each wave to one at xl. Global coefficients scale exponentially
        # under translation. Use the global basis only for the left factor below.
        c = left_coefficients(jet, mu, 0.)
        worst = min(worst, (abs(c[1])+abs(c[2]))/sum(abs(c)))
    print(f'   eigenvalue scan on [-30, 30]: min relative non-L2 left part {worst:.3f}')
    assert worst > 1e-3

    alphas = {LAMBDAS[0]: 1.0, LAMBDAS[1]: 1.5}
    operators = {'{}': pair0}
    for order in ((LAMBDAS[0],), (LAMBDAS[1],), LAMBDAS, LAMBDAS[::-1]):
        pair = pair0
        for step, lam in enumerate(order):
            pair, sol = insert(pair, lam, alphas[lam])
            f = sol.sol(SITES)[0]
            rel = np.max(abs(f))/abs(sol.sol(SITES[0])[2])
            xs = np.linspace(-END, END, 8001)
            y = sol.sol(xs)
            norm = np.trapezoid(abs(y[0])**2/y[3].real**2, xs)
            print(f'B. order {order}, step {step}: |f(sites)|/|f\'\'| {rel:.1e}, '
                  f'||f/tau||^2 alpha {norm*alphas[lam]:.6f}')
            assert rel < 1e-7 and abs(norm*alphas[lam]-1) < 1e-4
            if step == 1:
                other = order[0]
                ri, rj = roots(other)[2], roots(lam)[2]
                c0 = left_coefficients(right_solution(pair0, lam).sol(xl), lam, xl)[2]
                c1 = left_coefficients(right_solution(operators[str((other,))], lam).sol(-END+.5),
                                       lam, -END+.5)[2]
                predicted = (rj-ri)/(rj+ri.conjugate())
                print(f'   left factor {c1/c0:.6f}, predicted {predicted:.6f}')
                assert abs(c1/c0-predicted) < 1e-4
        operators[str(order)] = pair

    forward, reverse = (operators[str(order)] for order in (LAMBDAS, LAMBDAS[::-1]))
    order_error = max(np.max(abs(np.subtract(forward(x), reverse(x)))) for x in np.linspace(-8., 6., 351))
    print(f'B. max coefficient difference between orders {order_error:.1e}')
    assert order_error < 1e-7, order_error
    green_error = 0.
    for z in (2j, 1+.7j):
        base = green(z, pair0)
        for name, pair in operators.items():
            err = np.max(abs(green(z, pair)-base))
            green_error = max(green_error, err)
            print(f'C. z={z}, operator {name}: max Green difference {err:.1e} '
                  f'(entries ~{np.max(abs(base)):.2f})')
            assert err < 1e-7
    print(f'ALL PASS (Green error {green_error:.2e}, order error {order_error:.2e})')


if __name__ == '__main__':
    main()
