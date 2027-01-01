"""#372. Exact reduction of the velocity and speed gap to two variances.

Check the algebra symbolically, then integrate over the real oval with
the arcsine coordinate. The limiting constant wave has zero variance,
so strictness cannot be inferred from a non-strict discriminant.
"""
import numpy as np
import sympy as sp
from scipy.special import ellipe, ellipk


def main():
    y, u, var, a, b = sp.symbols('y u var a b')
    g2 = 12*(var+u**2)
    v = (3*y**2-g2/4)/(y-u)
    assert sp.cancel(v-3*(y+u-var/(y-u))) == 0
    assert sp.cancel(sp.diff(v, y)-3-3*var/(y-u)**2) == 0
    gap = (v.subs(y, b)-v.subs(y, a))/(3*(b-a))
    assert sp.cancel(gap-1+var/((b-u)*(u-a))) == 0
    assert sp.expand((y-a)*(b-y)+(y-u)**2-(b-u)*(u-a)-(a+b-2*u)*(y-u)) == 0
    t = np.pi*(np.arange(8192)+.5)/16384
    for m in (0., .001, .1, .5, .97, .9999):
        e3 = -(1+m)/3
        w = e3+m*np.sin(t)**2
        wt = 1/np.sqrt(1-m*np.sin(t)**2)
        wt /= wt.sum()
        mean = wt@w
        v0 = wt@((w-mean)**2)
        g = 4*(1-m+m**2)/3
        assert abs(mean-(e3+1-ellipe(m)/ellipk(m))) < 1e-12
        assert abs(v0+mean**2-g/12) < 1e-12
        if m == 0:
            assert v0 < 1e-24
            continue
        rem = wt@((w-e3)*(e3+m-w))
        assert v0 > 0 and rem > 0
        assert abs(v0+rem-(mean-e3)*(e3+m-mean)) < 1e-14
        print(f'm={m}: variance {v0:.9g}, endpoint remainder {rem:.9g}')
    print('ALL PASS')


if __name__ == '__main__':
    main()
