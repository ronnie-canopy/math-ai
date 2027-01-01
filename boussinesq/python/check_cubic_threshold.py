"""#228. Exact free cubic test at E=0 and z=i/L. Avoid growing exponentials."""

import sympy as sp


def main():
    t, x = sp.symbols("t x", positive=True)
    omega = (sp.sqrt(3)*sp.I-1)/2
    jets = sp.Matrix([[sp.expand((t*r)**j) for r in (1, omega, omega**2)]
                      for j in range(3)])
    row = sp.Matrix([[t**2, t, 1]])
    assert (row*jets).applyfunc(sp.expand) == sp.Matrix([[3*t**2, 0, 0]])
    p = jets[:, 0]*row/(3*t**2)
    assert p*p == p or (p*p-p).applyfunc(sp.simplify).is_zero_matrix
    assert sp.simplify((p.T*p).trace()-(1+t**2+t**4)**2/(9*t**4)) == 0
    # At real energy zero, scale x to [0,1] and conjugate by diag(1,L,L^2).
    for side in (-1, 1):
        y = sp.Matrix([1, side*x, x**2/2])
        gram = (y*y.T).applyfunc(lambda a: sp.integrate(a, (x, 0, 1)))
        assert gram.is_positive_definite and gram.inv()[2, 2] == 720
    print("ALL PASS")


if __name__ == "__main__":
    main()
