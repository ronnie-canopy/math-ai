"""Block transport. Compare flux with a cell Bloch derivative, and the
two-site jump with independently computed decaying spaces. Nonunitary
hoppings need two conjugations. A pendant orbital changes the mass.
"""
import numpy as np
import sympy as sp
from scipy.linalg import block_diag


def exact():
    k, e, c = sp.symbols("k e c", real=True)
    assert [v for a in (1, 2) for v in
            [sp.diff(2*a*sp.cos(k), k).subs(k, t) for t in (sp.pi/2, -sp.pi/2)]] == [-2, 2, -4, 4]
    assert sp.diff(e-c**2/e, e) == 1+c**2/e**2


def periodic():
    rng = np.random.default_rng(311)
    d, count = 2, 5
    eye = np.eye(d)
    zero = np.zeros_like(eye)
    flux = np.block([[zero, -1j*eye], [1j*eye, zero]])

    def noise():
        return (rng.normal(size=(count, d, d))+1j*rng.normal(size=(count, d, d)))*0.11

    a = np.diag([1, 2])+noise()
    b = noise()
    b += b.conj().transpose(0, 2, 1).copy()
    c = eye+noise()

    def bloch(k):
        mat = np.zeros((2*d*count,)*2, complex)
        for n in range(count):
            i = slice(2*d*n, 2*d*n+d)
            j = slice(i.stop, i.stop+d)
            l = (n+1) % count
            mat[i, i] = b[n]/2
            mat[i, j] = c[n]
            mat[i, 2*d*l:2*d*l+d] = a[n]*np.exp(1j*k)
        return mat+mat.conj().T

    k, step = 0.37, 1e-5
    levels, vectors = np.linalg.eigh(bloch(k))
    speed = (np.linalg.eigvalsh(bloch(k+step))-np.linalg.eigvalsh(bloch(k-step)))/(2*step)
    err = wrong = 0
    for e, vec, v in zip(levels, vectors.T, speed, strict=True):
        u = vec.reshape(count, 2*d)[:, :d]
        mass = sum(np.linalg.norm(x)**2+np.linalg.norm(g.conj().T@x/e)**2
                   for x, g in zip(u, c, strict=True))
        for n in range(count):
            jet = np.r_[a[n]@u[(n+1) % count]*np.exp(1j*k), u[n]]
            current = np.vdot(jet, flux@jet).real*count
            err = max(err, abs(current/mass-v))
            wrong = max(wrong, abs(current/np.linalg.norm(u)**2-v))
    print("speed error and omitted-mass error", err, wrong)
    assert err < 2e-6 and wrong > 0.1

    z = 0.4+0.52j
    t = np.eye(2*d)
    for n in range(1, count+1):
        j = n % count
        inv = np.linalg.inv(a[n-1])
        t = np.block([[(z*eye-b[j]-c[j]@c[j].conj().T/z)@inv, -a[n-1].conj().T],
                      [inv, zero]])@t
    lam, y = np.linalg.eig(t)
    p = y@np.diag(abs(lam) < 1)@np.linalg.inv(y)
    ix = [2*d, 2*d+1, 0, 1]
    avg = np.zeros((2*d, 2*d), complex)
    for theta in np.arange(256)*2*np.pi/256:
        r = np.linalg.inv(bloch(theta)-z*np.eye(len(levels)))
        gauge = np.diag([np.exp(1j*theta)]*d+[1]*d)
        avg += gauge@r[np.ix_(ix, ix)]@gauge.conj().T/256
    scale = block_diag(a[0], eye)
    residual = np.linalg.norm(p-block_diag(zero, eye)+1j*scale@avg@scale.conj().T@flux)
    print("jump residual", residual)
    assert residual < 1e-10


def main():
    exact()
    periodic()
    print("ALL PASS")


if __name__ == "__main__":
    main()
