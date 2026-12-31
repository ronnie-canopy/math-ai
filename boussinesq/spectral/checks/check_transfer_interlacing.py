"""#305. Dirichlet transfers by interlacing and changes of norming constants.
Check transformation signs, the positive Cauchy kernel, and triangular
factorization exactly. Test the full transfer after three changes by
independent integration (including the lower left entry). No numerical
inference about exact surjectivity or regularity of the endpoint map.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.optimize import root


def algebra():
    c, f, u, v, y, z, q, e, nu = sp.symbols('c f u v y z q e nu')
    variables = [f, u, v, y, z]
    rhs = [c*u**2, v, (q-nu)*u, z, (q-e)*y]

    def derivative(expr):
        return sum(expr.diff(x)*r for x, r in zip(variables, rhs, strict=True))

    new = y-c*u*(u*z-v*y)/(f*(nu-e))
    potential = q-2*derivative(c*u**2/f)
    assert sp.cancel(derivative(derivative(new))-(potential-e)*new) == 0
    assert sp.cancel(derivative(new).subs(u, 0)-z-c*v**2/(f*(nu-e))*y) == 0
    for m in range(1, 9):
        es = [(2*j+2)**2 for j in range(m)]
        ns = [(2*j+1)**2 for j in range(m+1)]
        mat = sp.Matrix([[sp.S.One/(n-i) for n in ns] for i in es])
        kernel = sp.Matrix([sp.prod(n-i for i in es)*sp.S.One/sp.prod(n-k for k in ns if k != n) for n in ns])
        assert all(w > 0 for w in kernel)
        assert mat*kernel == sp.zeros(m, 1) and mat[:, :m].det() != 0
    a, b, d, h, j, l = sp.symbols('a b d h j l', nonzero=True)
    middle = sp.Matrix([[h, j], [(h*l-1)/j, l]])
    right = sp.Matrix([[1, 0], [(a*j/b-h)/j, 1]])
    left = sp.Matrix([[b/j, 0], [(d-l*j/b)/j, j/b]])
    assert (left*middle*right-sp.Matrix([[a, b], [(a*d-1)/b, d]])).applyfunc(sp.cancel) == sp.zeros(2)
    print('exact transformed equation, endpoints, Cauchy ranks through 8 and product OK')


def numerical():
    # Free (0, pi), normalized sine basis. Cumulative norming changes
    # use the Gram determinant, independently of the endpoint shear formula.
    ns = np.array([1., 3., 5.])
    es = np.array([4., 16.])
    a = 2*ns**2/np.pi
    mat = 1/(ns[None, :]**2-es[:, None])
    target = np.array([1.1, -.37])
    kernel = np.array([np.prod(n**2-es)/np.prod(n**2-ns[ns != n]**2) for n in ns])
    start = 150*kernel/a

    def residual(first):
        c = np.r_[first, start[-1]]
        return mat@(a*c*c/(1+c))+target

    result = root(residual, start[:2], tol=1e-12)
    c = np.r_[result.x, start[-1]]
    assert min(c) > 0 and max(abs(residual(result.x))) < 1e-10, (c, residual(result.x))

    energies = np.r_[es, -1., 0., 2.5, 12.]
    count = len(energies)

    def rhs(x, state):
        u = np.sqrt(2/np.pi)*np.sin(ns*x)
        v = np.sqrt(2/np.pi)*ns*np.cos(ns*x)
        gram = x/np.pi*(np.sinc(np.subtract.outer(ns, ns)*x/np.pi)
                       - np.sinc(np.add.outer(ns, ns)*x/np.pi))
        w = np.linalg.solve(np.diag(1/c)+gram, u)
        potential = -4*v@w+2*(u@w)**2
        m = state.reshape(count, 2, 2)
        return np.stack((m[:, 1], (potential-energies)[:, None]*m[:, 0]), axis=1).ravel()

    sol = solve_ivp(rhs, [0, np.pi], np.tile(np.eye(2).ravel(), count),
                    method='DOP853', rtol=1e-12, atol=1e-14, max_step=.02)
    assert sol.success
    actual = sol.y[:, -1].reshape(count, 2, 2)
    expected = np.tile(np.eye(2), (2, 1, 1))
    expected[:, 1, 0] = target
    err = np.max(abs(actual[:2]-expected))
    print('Dirichlet transfer error', err)
    assert err < 1e-9, err
    for energy, observed in zip(energies[2:], actual[2:], strict=True):
        free = expm(np.array([[0, np.pi], [-energy*np.pi, 0]]))
        shifts = a*c/(ns**2-energy)
        right = np.array([[1., 0.], [-sum(shifts), 1.]])
        left = np.array([[1., 0.], [sum(shifts/(1+c)), 1.]])
        prediction = left@free@right
        error = np.max(abs(observed-prediction)/(1+abs(prediction)))
        assert error < 1e-9, (energy, error)
        assert prediction[0, 1] == free[0, 1]
    print('off-spectrum endpoint shears including zero and negative energy OK')


def main():
    algebra()
    numerical()
    print('ALL PASS')


if __name__ == '__main__':
    main()
