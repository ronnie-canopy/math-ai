"""Paper II, Proposition 5.5: mu_1(x) lies on no conic if q_1, p have first harmonics only and p is not zero.

The roots are computed at finite h (three-point determinant of the monodromy, Newton's method), independently of the
frame used in the proof. 1. The second-order coefficients at frequencies 2 and -2 against the closed formulas,
for random complex harmonics. 2. The best conic through 48 points: residual divided by h against its predicted limit. 3.
p = 0 stays on a line. 4. Codex's example with a sixth harmonic (issue 340).
"""
import numpy as np
from scipy.linalg import expm

T = 2*np.pi/np.sqrt(3)
W = np.exp(2j*np.pi/3)
A, B = W*T/8/np.sqrt(3), -3*W**2*T/8/np.sqrt(3)
K = 6
STEPS = 384


def monodromies(lam, q, dq, p, n):
    """Monodromy from x_j = j/n over one period, for all j, by fourth-order Magnus steps with shared pieces."""
    s = 1/STEPS
    g = np.sqrt(3)/6
    mid = (np.arange(STEPS)+.5)*s
    a = []
    for x in (mid-g*s, mid+g*s):
        m = np.zeros((STEPS, 3, 3), complex)
        m[:, 0, 1] = m[:, 1, 2] = 1
        m[:, 2, 0] = -1j*lam-1j*p(x)-dq(x)/2
        m[:, 2, 1] = -q(x)
        a.append(m)
    om = s/2*(a[0]+a[1])+np.sqrt(3)/12*s*s*(a[1]@a[0]-a[0]@a[1])
    pieces = np.array([expm(o) for o in om])
    prefix = [np.eye(3, dtype=complex)]
    for e in pieces:
        prefix.append(e@prefix[-1])
    out = []
    for j in range(n):
        f = prefix[j*STEPS//n]
        out.append(f@prefix[-1]@np.linalg.inv(f))
    return np.array(out)


def roots(h, c, q1=.5, p1=-1j*T/8, n=48):
    """(mu_1(x)-i t^3)/h. First harmonics Q^(1) = q1, P^(1) = p1; c is the coefficient of cos(2 pi K x) in P."""
    def q(x):
        return 2*h*(q1*np.exp(2j*np.pi*x)).real

    def dq(x):
        return 2*h*(2j*np.pi*q1*np.exp(2j*np.pi*x)).real

    def p(x):
        return h*(2*(p1*np.exp(2j*np.pi*x)).real+c*np.cos(2*np.pi*K*x))

    def det(lam):                                   # e_1, e_1 M, e_1 M^2 dependent
        m = monodromies(lam, q, dq, p, n)
        m2 = m@m
        return m[:, 0, 1]*m2[:, 0, 2]-m[:, 0, 2]*m2[:, 0, 1]
    # The determinant is analytic in lam. Interpolate it on a circle about i t^3, common to all x.
    r = 2.5*h
    node = np.exp(2j*np.pi*np.arange(8)/8)
    vals = np.array([det(1j*T**3+r*e) for e in node])
    coef = np.array([np.mean(vals*node[:, None]**-j, axis=0) for j in range(5)])
    w = -coef[0]/coef[1]
    for _ in range(30):
        f = sum(coef[j]*w**j for j in range(5))
        w = w-f/sum(j*coef[j]*w**(j-1) for j in range(1, 5))
    return w*r/h


def conic(h, c, q1=.5, p1=-1j*T/8):
    """Smallest singular value of the six monomials at the roots, in the coordinate where the ellipse is the circle."""
    a, b = leading(q1, p1)
    w = roots(h, c, q1, p1)
    u = (np.conj(a)*w-b*np.conj(w))/(abs(a)**2-abs(b)**2)
    x, y = u.real, u.imag
    mat = np.stack([x*x, x*y, y*y, x, y, np.ones_like(x)], 1)/np.sqrt(len(x))
    return np.linalg.svd(mat)[1][-1]


def leading(q1, p1):
    """A and B of the leading ellipse A z + B/z."""
    return W*(T/2*q1-1j*p1)/np.sqrt(3), -W**2*(T/2*np.conj(q1)-1j*np.conj(p1))/np.sqrt(3)


def second(q1, p1):
    """Coefficients of z^2 and z^-2 in the second-order term G, from the frame equation."""
    a, b = leading(q1, p1)
    qm, pm = np.conj(q1), np.conj(p1)
    r = 3*np.sqrt(3)
    plus = (1j*(T/2*q1+1j*p1)-1j*W*(T/2*q1-1j*p1))/r+((-.5+1j*np.sqrt(3))*T*q1+1j*p1)*W**2/18
    minus = (-1j*(T/2*qm+1j*pm)+1j*W**2*(T/2*qm-1j*pm))/r+((-.5-1j*np.sqrt(3))*T*qm+1j*pm)*W/18
    assert abs(minus-np.conj(plus)-W*pm*(1j-2*np.sqrt(3))/9) < 1e-13
    return a*plus/T**3, b*minus/T**3


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    z = np.exp(2j*np.pi*np.arange(48)/48)
    worst = 0
    for _ in range(6):
        q1, p1 = rng.normal(size=2)+1j*rng.normal(size=2)
        h = .02
        plus, minus = roots(h, 0, q1, p1), roots(-h, 0, q1, p1)
        a, b = leading(q1, p1)
        assert np.max(abs((plus+minus)/2-a*z-b/z)) < 1e-3
        g = (plus-minus)/(2*h)
        l2, lm2 = second(q1, p1)
        worst = max(worst, abs(np.mean(g/z**2)-l2)/abs(l2), abs(np.mean(g*z**2)-lm2)/abs(lm2))
    print(f"1. frequencies 2 and -2 of the second-order term: relative error {worst:.1e}")
    assert worst < 2e-3
    a, b = leading(.5, -1j*T/8)
    assert abs(a-A)+abs(b-B) < 1e-14
    limit = np.sqrt(2/3)*abs(np.conj(a)*b*T/8*(1j-2*np.sqrt(3))/(9*T**3))/abs(abs(a)**2-abs(b)**2)
    for h in (.4, .1, .05):
        print(f"2. h={h:4.2f}  residual/h = {conic(h, 0.)/h:.6f}   predicted limit {limit:.6f}")
    assert abs(conic(.05, 0.)/.05/limit-1) < 1e-2
    # Segments: Q = 0 (P = cos) against P = 0 (Q = cos).
    w = roots(.05, 0, 0., .5)
    f, y = w.real, w.imag/.05
    mat = np.stack([f*f, f*y, y*y, f, y, np.ones_like(f)], 1)
    mat /= np.linalg.norm(mat, axis=0)
    low = np.linalg.svd(mat)[1][-1]
    line = np.max(abs(roots(.4, 0, .5, 0.).real))
    print(f"3. q_1=0, p=h cos: smallest singular value in the coordinates (Re, Im/h) {low:.4f};  p=0: distance to the axis {line:.1e}")
    assert low > .02 and line < 1e-9
    d = -30j*sum(sg/((rt*T+2j*np.pi*K)**3-T**3) for sg, rt in ((1, W), (-1, W**2)))
    lower = 2*np.sqrt(2/3)*abs(d)*(abs(A)**2+abs(B)**2)/abs(abs(A)**2-abs(B)**2)/1
    print(f"4. sixth harmonic, coefficient 60: residual/h = {conic(.05, 60.)/.05:.6f}, at least {lower:.6f}")
    assert conic(.05, 60.)/.05 > .97*lower
    print("ALL PASS")
