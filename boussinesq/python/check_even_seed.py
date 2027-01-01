"""IX.5.7. Controls for the two-source argument, including endpoint sums."""
from math import factorial

import numpy as np
from flint import acb, arb, ctx

ctx.prec = 112
pi = arb.pi()
for a, num in [(3, 255), (-2, 195), (-4, 210)]:
    x = arb(num)/100
    values = []
    for n in range(11, 23, 2):
        h = 2*pi/n
        val = arb(1)/2
        for l in range(1, (n+1)//2):
            t = l*h
            val += (-x*t.sin()).exp()*(a*t+x*(t.cos()-1)).cos()
        assert h*val < -arb("0.03")
        values.append(round(float(h*val), 5))
    ix = acb(0, x)
    total = acb(0)
    for m in range(19):
        b = m+a
        integral = pi if b == 0 else acb(0, (1-(-1)**b))/b
        total += ix**m/factorial(m)*integral
    integral = ((-ix).exp()*total).real
    assert integral+pi*x**19/factorial(19) < -arb("0.09")
    print(a, values, integral)
s = (pi/11).sin()**2
assert 1/(5-20*s+16*s*s)**2-s/2 < arb("0.042")
assert (2*pi/23)**4*(2200*pi+600)/720 < arb("0.081")
for n in range(9, 202, 2):
    w = np.exp(2j*np.pi*np.arange(1, (n+1)//2)/n)
    for j in range(2, n-2, 2):
        x = {2: 2.55, n-3: 1.95, n-5: 2.1}.get(j, 3*np.pi/4)
        if n == 9:
            x = {2: 2.4, 4: 2.18, 6: 1.98}[j]
        assert .5+(w**(j+1)@np.exp(1j*x*(w-1))).real < 0
print("PASS even indices through order 201")

# Cross-check the pulse signs with jets (D^l u), D=-i d/dx, at energy 1.


def test_transfer():
    from scipy.linalg import expm
    from scipy.optimize import brentq

    errors = []
    for n in (9, 11, 17, 25):
        k = n//2
        roots = np.exp(2j*np.pi*np.arange(n)/n)
        basis = roots[None, :]**np.arange(n)[:, None]
        shift = np.roll(np.eye(n), -1, axis=0)
        for m in range(1, k):
            upper = roots[1:k+1]

            def kernel(x, upper=upper, m=m, n=n):
                return 1j*(.5+np.sum(upper**(2*m+1)*np.exp(1j*x*(upper-1))))/n

            x0 = {1: 2.55, k-1: 1.95, k-2: 2.1}.get(m, 3*np.pi/4)
            if n == 9:
                x0 = [0, 2.4, 2.18, 1.98][m]
            length = brentq(lambda x: kernel(x).imag, x0, 20.)
            strength = -1/(kernel(0)-kernel(length)).real
            jump = np.eye(n, dtype=complex)
            jump[n-1-m, m] -= 1j*strength
            transfer = jump @ expm(1j*length*shift) @ jump
            match = np.column_stack((transfer@basis[:, k+1:], basis[:, 1:k+1]))
            errors.append(np.linalg.svd(match, compute_uv=False)[-1])
    print("maximum matching residual", max(errors))
    assert max(errors) < 1e-9


test_transfer()
