"""Paper II #340. Integrate the original jet equation to second order."""
import numpy as np
from scipy.integrate import solve_ivp

t = 2*np.pi/np.sqrt(3)
w = np.exp(2j*np.pi/3)
A, B = w*t/8/np.sqrt(3), -w**2*3*t/8/np.sqrt(3)
k = 7


def second(x, segment=False):
    z = np.exp(2j*np.pi*x)
    a1, b1 = (C, C.conjugate()) if segment else (A, B)
    free = np.array([[0, 1, 0], [0, 0, 1], [t**3, 0, 0]], complex)
    start = np.zeros((4, 3, 3), complex)
    start[0] = np.eye(3)

    def ode(s, y):
        y = y.reshape(start.shape)
        angle = 2*np.pi*(s+x)
        p = t/4*np.sin(angle)+100*np.cos(k*angle)
        q, dq = np.cos(angle), -2*np.pi*np.sin(angle)
        if segment:
            q, dq, p = 0, 0, np.cos(angle)+100*np.cos(k*angle)
        v = np.array([-dq/2-1j*(p+a1*z+b1/z), -q, 0])
        out = free @ y
        out[1:3, 2] += v @ y[:2]
        out[3, 2] -= 1j*y[0, 0]
        return out.ravel()

    sol = solve_ivp(ode, (0, 1), start.ravel(), method="DOP853", atol=2e-13, rtol=2e-13)
    assert sol.success
    m, a, b, c = sol.y[:, -1].reshape(start.shape)

    def det(u, v):
        return u[0, 1]*v[0, 2]-u[0, 2]*v[0, 1]

    def linear(u):
        return det(u, m@m)+det(m, u@m+m@u)

    assert abs(linear(a)/linear(c)) < 1e-8
    return -(linear(b)+det(a, a@m+m@a)+det(m, a@a))/linear(c)


x = np.arange(32)/32
z = np.exp(2j*np.pi*x)
g = np.array([second(s) for s in x])
r = np.real((np.conj(A)*g-B*g.conj())/z)
d = -50j*sum(sign/((root*t+2j*np.pi*k)**3-t**3)
             for sign, root in [(1, w), (-1, w**2)])
pred = (abs(A)**2+abs(B)**2)*d
obs = np.mean(r/z**k)
print("seventh harmonic", obs, "predicted", pred)
assert abs(pred) > 1e-5 and abs(obs-pred) < 1e-8

C = -1j*w/(2*np.sqrt(3))
transverse = np.array([second(s, True).imag for s in x])
obs = np.mean(transverse/z**(k+1))
pred = C*d/1j
print("segment transverse harmonic", obs, "predicted", pred)
assert abs(pred) > 1e-5 and abs(obs-pred) < 1e-8
