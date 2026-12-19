"""VII.2.12. Test the exact velocity domain and high energy remainder.

On each Bloch fibre use D=-i d/dx and H=s D^n+{a,D^(n-2)}/2,
a=1+0.6 cos(x). Compare current expectation to a band derivative.
Use the free momentum of the *same energy* in the leading term.
Check both signs and enlarge the Fourier window to control truncation.
The constant example tests sharpness, the free tails test the domain.
"""
import numpy as np
import sympy as sp


def free_and_constant(n):
    s = (-1)**((n+1)//2)
    x = sp.Symbol("x", positive=True)
    # Squared Fourier amplitude (1+|x|)^(-2n) on the line.
    density = (1+x)**(-2*n)
    assert sp.integrate(n*n*x**(2*n-2)*density, (x, 0, sp.oo)) == sp.Rational(n*n, 2*n-1)
    assert sp.limit(x**(2*n)*density, x, sp.oo) == 1
    # At either sign of momentum, |E| = x^n(1+s/x^2) for x > 1.
    alpha = sp.Rational(n-1, n)
    difference = s*n*x**(n-1)*(1-(1+s/x**2)**alpha)+(n-2)*x**(n-3)
    assert sp.limit(difference*x**(3-n), x, sp.oo) == -1


def band(n, k, width):
    # Fourier frequencies k+j. Follow the simple eigenvalue at j=0.
    s = (-1)**((n+1)//2)
    q = k+np.arange(-width, width+1)
    assert np.min(abs(q)) > 1

    def matrix(main, lower):
        off = 0.15*(lower[1:]+lower[:-1])
        return np.diag(main+lower)+np.diag(off, 1)+np.diag(off, -1)

    H = matrix(s*q**n, q**(n-2))
    A = matrix(s*n*q**(n-1), (n-2)*q**(n-3))
    values, basis = np.linalg.eigh(H)
    j = np.argmax(abs(basis[width]))
    assert j == width and abs(basis[width, j]) > .95
    u = basis[:, j]
    return values[j], u @ A @ u


def periodic(n):
    s = (-1)**((n+1)//2)
    h = .025
    worst, truncation, remainders = 0., 0., []
    for k in [sign*(j+.23) for sign in (-1, 1) for j in (16, 32, 64)]:
        e, a = band(n, k, 7)
        small_e, small_a = band(n, k, 5)
        truncation = max(truncation, abs(small_e/e-1), abs(small_a/a-1))
        em2, em, ep, ep2 = (band(n, k+i*h, 7)[0] for i in (-2, -1, 1, 2))
        derivative = ((em2-ep2)+8*(ep-em))/(12*h)
        worst = max(worst, abs(derivative/a-1))
        r = abs(e)**(1/n)
        remainders.append((a-s*n*r**(n-1))/r**(n-3))
    assert worst < 1e-9 and truncation < 1e-11
    assert max(abs(x+1) for x in remainders) < .02
    print(f"n={n} derivative {worst:.3g}, truncation {truncation:.3g}, "
          f"scaled remainder [{min(remainders):.6f},{max(remainders):.6f}]")


def main():
    for n in (3, 5, 7):
        free_and_constant(n)
        periodic(n)
    print("ALL PASS")


if __name__ == "__main__":
    main()
