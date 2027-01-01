"""Best radius that the obstruction of Theorem 5.1 (isospectral_1_free_operator) can give.

A real completion of p requires <p'^2> - 8/3 <p^3> = 3 <q^2> >= 0. Scaling p = t*phi shows that the smallest norm
||p'|| excluded by this condition is 3/(8C), C = sup <phi^3> / ||phi'||^3 over real mean-zero phi of period one.
The maximizer solves phi'' + mu (phi^2 - <phi^2>) = 0 (a cnoidal wave). It is found by the fixed point
phi -> normalize((-d^2)^(-1) P(phi^2)) from several starts. Controls: one cosine gives C = 0, and the example
cos(2 pi x) + cos(4 pi x)/2 of the note gives a larger radius, 8 pi^3. Floating point; global maximality is not proved.
"""

import numpy as np

N = 4096
X = np.arange(N)/N
K = 2*np.pi*np.fft.fftfreq(N, 1/N)
K2 = np.where(K == 0, 1, K**2)


def h1(f):
    return np.sqrt(np.mean(np.fft.ifft(1j*K*np.fft.fft(f)).real**2))


def ratio(f):
    return np.mean(f**3)/h1(f)**3


def extremal(start):
    f = start - start.mean()
    for _ in range(5000):
        g = f*f
        new = np.fft.ifft(np.fft.fft(g - g.mean())/K2).real
        new = 0.5*new/h1(new) + 0.5*f/h1(f)
        if np.max(abs(new - f/h1(f))) < 1e-14:
            return new
        f = new
    raise AssertionError("no convergence")


def main():
    r = np.random.default_rng(0)
    starts = [np.cos(2*np.pi*X)] + [sum(r.normal()/m**2*np.cos(2*np.pi*m*X + 6.3*r.random()) for m in range(1, 9))
                                     for _ in range(6)]
    values = []
    for s in starts:
        f = extremal(s)
        values.append(abs(ratio(f)))
    c = max(values)
    f = extremal(starts[int(np.argmax(values))])
    f = f if ratio(f) > 0 else -f
    d2 = np.fft.ifft(-K**2*np.fft.fft(f)).real
    g = f*f - np.mean(f*f)
    mu = -np.dot(d2, g)/np.dot(g, g)
    residual = np.max(abs(d2 + mu*g))/np.max(abs(d2))
    radius = 3/(8*c)
    print(f"C = {c:.10f}, radius 3/(8C) = {radius:.6f}, Euler-Lagrange residual {residual:.1e}")
    print("all starts:", " ".join(f"{v:.10f}" for v in values))
    example = ratio(np.cos(2*np.pi*X) + 0.5*np.cos(4*np.pi*X))
    assert abs(ratio(np.cos(2*np.pi*X))) < 1e-15
    assert abs(3/(8*example) - 8*np.pi**3) < 1e-9
    assert residual < 1e-8 and abs(radius - 204.6889) < 1e-3 and radius < 8*np.pi**3
    assert max(values) - min(values) < 1e-9
    print("ALL PASS")


if __name__ == "__main__":
    main()
