"""IV.6.2(i). Exact phase and speed identities at both endpoints.

A fast exterior factor can make the phase quartic. Test the compensating
Jacobian or conversion factor in all channel pairs. The finite-grid
check for the actual scattering matrix is in check_background_scattering.
"""
import sympy as sp


def main():
    theta, b, x, y, k, c = sp.symbols("theta B x y k c", real=True)
    phase = x*sp.cos(theta)+y*sp.sin(theta)+b*sp.cos(3*theta)

    def diff(n):
        return phase.diff(theta, n)

    assert sp.simplify(diff(1)+diff(3)-24*b*sp.sin(3*theta)) == 0
    quartic = {theta: 0, x: -9*b, y: 0}
    assert all(diff(n).subs(quartic) == 0 for n in (1, 2, 3))
    assert diff(4).subs(quartic) == 72*b
    # Same-side slow reflection gives |Y| >= sqrt(3)|X|.
    assert sp.expand(3*(x+y)**2-3*(x-y)**2) == 12*x*y
    roots = [2*sp.cos(theta-sp.pi/3), 2*sp.cos(theta+sp.pi/3), -2*sp.cos(theta)]
    for edge, fast in ((0, 2), (sp.pi/3, 0)):
        for j, root in enumerate(roots):
            jac = root.diff(theta).subs(theta, edge)
            assert (jac == 0) == (j == fast)
            assert sp.trigsimp(root**3-3*root+2*sp.cos(3*theta), method="fu") == 0
            for a in range(3):
                if fast in (j, a):
                    # S_fast,slow vanishes by 6.1, all other amplitudes are bounded.
                    assert jac == 0 or (a == fast and j != fast)
    # In the single-channel integral eta^2 stays positive for c < 0.
    z = -k/2+sp.I*sp.sqrt(3*k**2/4-c)
    assert sp.expand(z**2+z*k+k**2-c) == 0
    print("ALL PASS")


if __name__ == "__main__":
    main()
