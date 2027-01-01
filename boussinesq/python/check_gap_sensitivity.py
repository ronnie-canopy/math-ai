"""#391. Genus-three numeric check with a simultaneous three-variable solve.

Reuse Claude's curve. Change quadrature order, compare the shrinking oval
to an enclosing contour using the elliptic equation directly, and check
velocity jets by Cauchy's formula. Differentiate in log d to resolve the
narrow gap. This does not certify existence or a period basis.
"""
import check_gap_transfer as gap
import numpy as np
from scipy.optimize import root


def equations(p):
    c = gap.Curve(p[0], p[1], np.exp(p[2]))
    v = c.jets()
    return np.array([v[1]/v[0], v[2]/v[0], c.oval()/abs(c.period())-1])


def contours(c):
    # Right and bottom edges of a period parallelogram enclosing
    # the four marked points, with no branch point on the boundary.
    L, w = c.P.L, c.P.w
    right = (L+c.u[2])/2
    s = np.linspace(0, 1, 1025)
    for edge, winding in [(right+(s-.5)*w, 1), (right+(s-1)*L-w/2, 0)]:
        x, y = c.P(edge)
        angle = np.unwrap(np.angle(y-c.y3-c.be*(x-c.x3)))
        assert abs(angle[-1]-angle[0]-2*np.pi*winding) < 1e-9
    # Enclose exactly two simple branch values. Follow the square root
    # continuously around both instead of sampling through the slit.
    phase = np.exp(2j*np.pi*np.arange(513)/512)
    radius = .035*c.P.L
    x, y = c.P(c.m+radius*phase)
    X = y-c.y3-c.be*(x-c.x3)
    E = np.sqrt(abs(X))*np.exp(.5j*np.unwrap(np.angle(X)))
    assert abs(E[-1]-E[0]) < 1e-10
    integral = 2j*np.pi*radius*np.mean(((y+c.al*x+c.b)*phase/E)[:-1])
    assert abs(integral.imag) < 1e-9 and abs(abs(integral)-c.oval()) < 1e-9
    x, y = c.P(c.u[2]+radius*phase[:-1])
    v = (6*x*x-c.P.g2/2-c.be*y)/(2*(y+c.al*x+c.b))
    coeff = np.fft.fft(v)[:4]/len(v)
    jet = coeff*np.array([1, 1, 2, 6])/.035**np.arange(4)
    assert np.max(abs(jet-c.jets())) < 1e-7 and jet[3].real > 600


def main():
    p = np.array([3.25, .21, np.log(.0006)])
    for n in (40, 60, 90):
        t, w = np.polynomial.legendre.leggauss(n)
        gap.SG, gap.HG = (t+1)/2, w/2
        sol = root(equations, p, tol=2e-10)
        assert sol.success and np.max(abs(sol.fun)) < 1e-8
        p = sol.x
        d = np.exp(p[2])
        assert abs(d-.00059220983575) < 1e-10
        c = gap.Curve(*p[:2], d)
        assert abs(c.period()-1.99171432116) < 1e-8
        contours(c)
        for h in (1e-5, 1e-6):
            J = np.column_stack([(equations(p+h*e)-equations(p-h*e))/(2*h) for e in np.eye(3)])
            # Solve the first two conditions for ph and m at fixed log d.
            slope = J[2, 2]-J[2, :2]@np.linalg.solve(J[:2, :2], J[:2, 2])
            det = np.linalg.det(J)
            assert abs(det-3945.79) < .2 and abs(slope-.179604) < 1e-5
            print(n, h, d, det, slope)
    print(f'ALL PASS d={d:.12g} det={det:.6g} slope={slope:.6g}')


if __name__ == '__main__':
    main()
