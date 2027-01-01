"""Two-pole irrational cusp limits in notes/irrational-cusp.md.

Verify the third-order trigonometric solution directly, independently of the
elliptic matching curve. Compare both asymmetric terms using theta derivatives.
"""
import mpmath as mp
import sympy as sp


def exact():
    u, c, d = sp.symbols("u c d")
    # c = cot(z-pi/4), cot(z+pi/4) = -1/c, d = b/(3*pi)
    i = sp.I
    kappa = sp.Rational(2, 3)-d**2
    U, V = c**2+sp.Rational(2, 3), c**-2+sp.Rational(2, 3)
    q = 3*(kappa-U-V)
    f = 1-c/(i*u+d)+1/(c*(i*u-d))

    def deriv(g):
        return -(1+c**2)*sp.diff(g, c)

    def shifted(g):
        return i*u*g+deriv(g)

    energy = i*((2+3*kappa)*u-u**3)
    assert sp.cancel(shifted(shifted(shifted(f)))+q*shifted(f)
                     + (deriv(q)/2+3*d*(U-V)-energy)*f) == 0
    transfer = f.subs(c, -i)/f.subs(c, i)
    assert sp.cancel(transfer-((u+1)**2-1+d**2)/((u-1)**2-1+d**2)) == 0
    for sign in (-1, 1):
        p = sign/sp.sqrt(3)
        assert sp.simplify((1+p)**2-1+sp.Rational(2, 3)-2*(1+p)+1) == 0
        assert (1+p)*(1-p) != 0


def theta():
    with mp.workdps(140):
        tau, r = mp.mpc(0, 40), mp.mpf(2)/9
        nome = mp.exp(mp.pi*1j*tau)
        w = mp.exp(2j*mp.pi*r)
        for sign in (-1, 1):
            s = (1+sign/mp.sqrt(3))/2
            z = mp.pi*(r+s*tau)
            # theta logarithmic derivative and its derivative in units pi=1
            a, b, c = [mp.jtheta(1, z, nome, j) for j in range(3)]
            eta = -mp.jtheta(1, 0, nome, 3)/(3*mp.jtheta(1, 0, nome, 1))
            X = -b/a-2j*s
            P = (b/a)**2-c/a-eta
            height = min(s, 1-s)
            lead = 8*height*w**(-sign)*nome**(2*height)
            error = abs((X**2-P)/lead-1)
            assert error < mp.mpf("1e-20"), error
            print(sign, mp.nstr(error, 5))


def main():
    exact()
    theta()
    print("ALL PASS trigonometric equation, transfer and both irrational leading terms")


if __name__ == "__main__":
    main()
