"""IV.4.1. Verify the Hermitian cancellation for complex zeta and the Jensen slope.

The phase of tau matters. Replacing the entries by their moduli before
computing the characteristic polynomial destroys the zero eigenvalue.
"""
import sympy as sp
from flint import arb, ctx


def main():
    x, y, q, p, t = sp.symbols("x y q p t", real=True)
    inv = x+sp.I*y
    u, v = -q*inv/2, -sp.I*p*inv**2
    E = sp.Matrix([[0, 0, 0], [u, 0, 0], [v, u, 0]])
    H = (E+E.H)/2
    s = x*x+y*y
    assert ((t*sp.eye(3)-H).det()-t*(t*t-(q*q*s/2+p*p*s*s)/4)).expand() == 0

    ctx.prec = 160
    k, R, rho = arb(5)/4, arb(3), arb(42)/125

    def eta(s):
        return (s/2+s*s).sqrt()/2

    c = (2*(1/(4*k*k)+1/k**4)).sqrt()/3
    gap = 3*k/2-1/(3*k)-eta(1/k**2)
    margin = rho*gap-c*(1+rho*rho)
    assert margin > arb(95)/100000 and 3*k*k > 2
    nu = 1/(3*k)+rho*c
    a = (arb(3).sqrt()*k/(2*R)).acos()
    mean = (arb(3).sqrt()*R*(arb(1)/2+a.sin())-3*k/2*(arb.pi()/6+a))/arb.pi()
    slope = 2*(mean+eta(1/(R*R-k*k))+nu)/(R/k).log()
    print("cone margin", margin, "slope", slope)
    assert arb(427684)/100000 < slope < arb(427685)/100000
    print("ALL PASS")


if __name__ == "__main__":
    main()
