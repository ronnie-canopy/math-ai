"""#378. Moment obstruction for real coefficient perturbations of odd order.

Check the sign and constant by exact polynomial identities, real-axis
quadrature at complex spectral points and an independent two-variable
Fourier grid. The paired directions use the symmetric first derivative,
not f times the derivative alone. At n=3 absolute convergence fails.
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad_vec


def identities():
    p, q, a, b, c, s, t = sp.symbols('p q a b c s t', positive=True)
    m = [a, b, c]

    def moment(expr):
        return sum(value*m[i]*m[j] for (i, j), value in sp.Poly(expr, p, q).terms())

    assert sp.expand(moment((p-q)**2)-2*(a*c-b*b)) == 0
    assert sp.expand(moment(-(p+q)**2/4)+(a*c+b*b)/2) == 0
    assert moment(sp.I*(p+q)) == 2*sp.I*a*b
    # The integral at zero transfer by parts, u=k^(2n)
    derivative = sp.diff(t**s/(1+t), t)
    assert sp.simplify((1-t)/(1+t)**2-(1-2*s)/(1+t)-2*t**(1-s)*derivative) == 0
    # Dilation exponents of the two even moments agree.
    n = sp.symbols('n')
    assert (1/n-1)+(3/n-1) == 2*(2/n-1)
    print('Symbolic moments and dilation powers OK')


def moments(n, z):
    def f(x):
        return np.array([1, x, x*x])/((1j*x)**n-z)
    return quad_vec(f, -np.inf, np.inf, epsabs=1e-12, epsrel=1e-12)[0]


def ratio(n):
    theta = np.pi/(2*n)
    return np.sin(theta)*np.sin(3*theta)/np.cos(2*theta)**2


def compare(n, z):
    a, b, c = moments(n, z)
    t = ratio(n)
    assert 0 < t < 1
    assert abs(b*b+t*a*c) < 2e-10*abs(a*c)
    w = z if z.real > 0 else -z
    base = moments(n, 1.)
    want = base*w**(np.arange(1, 4)/n-1)
    if z.real < 0:
        want *= [-1, 1, -1]
    assert np.max(abs(np.array([a, b, c])/want-1)) < 1e-10
    return np.array([2*(a*c-b*b), -(a*c+b*b)/2, 2j*a*b])


def grid(n, z):
    # Midpoint quadrature on two independent momentum axes via p=tan(x).
    step = np.pi/360
    k = np.tan((np.arange(360)-179.5)*step)
    g = (1+k**2)*step/((1j*k)**n-z)
    p, q = k[:, None], k[None, :]
    weights = g[:, None]*g[None, :]
    return np.array([np.sum(weights*f) for f in ((p-q)**2, -(p+q)**2/4, 1j*(p+q))])


def kernels(xi, z):
    """n=5. Integrate over p by residues at p=r and p=r+xi, with dz."""
    n = 5
    roots = -1j*z**(1/n)*np.exp(2j*np.pi*np.arange(n)/n)
    r = roots[roots.imag > 0]
    rp = r/(n*z)
    total = np.zeros((2, 3), dtype=complex)
    for sign in (-1, 1):
        other = r+sign*xi
        avg = 1j*(r+other)/2
        # Cancel the constant analytically when the two poles approach.
        t = sign*xi/r
        den = z*t*(5+t*(10+t*(10+t*(5+t))))
        dz = t*(4+t*(6+t*(4+t)))
        f = 2j*np.pi*r/(n*z*den)
        fp = f*((1/n-1)/z-dz/den)
        u = np.array([np.ones_like(r), avg**2, 2*avg])
        up = np.array([np.zeros_like(r), 2j*rp*avg, 2j*rp])
        total += np.array([u@f, u@fp+up@f])
    return total


def combination():
    z = 1+.4j
    for xi in (.15, 1., 3.):
        def integrand(p, xi=xi):
            q = p-xi
            a, b = 1/((1j*p)**5-z), 1/((1j*q)**5-z)
            u = 1j*(p+q)/2
            return np.outer([a*b, a*b*(a+b)], [1, u*u, 2*u])
        ref = quad_vec(integrand, -np.inf, np.inf, epsrel=1e-11)[0]
        assert np.max(abs(ref-kernels(xi, z))) < 1e-9

    def integrated(w):
        def integrand(x):
            mult = kernels(x, w)
            return 2*np.column_stack((mult[:, 0]*x**2, mult[:, 1], mult[:, (0, 2)]*np.sqrt(x)))
        return quad_vec(integrand, 0., np.inf, epsrel=2e-9, epsabs=1e-10, limit=128)[0]

    vals, deriv = integrated(z)
    powers = np.array([4/5-2, 4/5-2, 2.5/5-2, 3.5/5-2])
    assert np.max(abs(vals-integrated(1.)[0]*z**powers)) < 1e-7
    assert np.max(abs(deriv-vals*powers/z)) < 1e-7
    signs = []
    for x in (.03, .5, 1., 2., 5.):
        a, b = kernels(x, z)
        f, g, cross = np.real(a+(.23-.37j)*b)
        signs.extend(np.linalg.eigvalsh([[f, cross/2], [cross/2, g]]))
    print(f'Nonreal combination with derivative: sample range {min(signs):.4f} to {max(signs):.4f}')
    assert min(signs) < -1e-3 < 1e-3 < max(signs)


def main():
    identities()
    combination()
    for n in (5, 7, 9, 11, 15):
        worst = 0.
        for z in (1., .8+.35j, -1.3+.4j, 2.-.2j):
            exact = compare(n, z)
            worst = max(worst, np.max(abs(grid(n, z)/exact-1)))
        print(f'n={n}, ratio={ratio(n):.8f}, largest relative grid error {worst:.2g}')
        assert worst < 2e-7
    # Algebraic sign change at the cubic threshold for the zero-transfer integral.
    for n in (3, 5, 7, 9):
        for j in (0, 1):
            def f(k, n=n, j=j):
                return k**(2*j)*(1-k**(2*n))/(1+k**(2*n))**2
            val = quad_vec(f, 0., np.inf)[0]
            a = (2*j+1)/(2*n)
            assert abs(val-(1-2*a)*np.pi/(2*n*np.sin(np.pi*a))) < 1e-10
    print('ALL PASS')


if __name__ == '__main__':
    main()
