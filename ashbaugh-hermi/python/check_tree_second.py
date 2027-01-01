"""Checks of the second tree correction. Run with NumPy, SciPy and SymPy."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial

import numpy as np
import sympy as sp
from check_graph_rate import transform
from check_heat_graph import queue_polynomial
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ai_zeros

if not __debug__:
    raise SystemExit("Enable assertions")


def algebra():
    x, w = sp.symbols("x w")
    # Express A^(j) in the basis (A,A'), then retain just A' at a zero.
    deriv = [0, 1, 0]
    for j in range(1, 7):
        deriv.append(sp.expand(-x*deriv[j]-j*deriv[j-1]))
    p = x*w**2/2-w**4/12
    term = sp.Poly(sp.I*(x*w**3/6-w**5/60)+p**2/2, w)
    at_zero = sum(sp.I**j*deriv[j]*term.nth(j) for j in range(9))
    assert sp.simplify(at_zero + 23*x**2/120) == 0
    shift = 5*x**2/72-at_zero
    assert sp.simplify(2*shift-x**2/2-x**2/45) == 0

    def D(f):
        return x*sp.diff(f, x)/(1-x)
    du = x**3/(2*(1-x)**2)
    b = x**4*(6-x)/(24*(1-x)**3)
    assert sp.factor((1-x)*D(b)+b-(D(du)-3*du+du**2)/2) == 0


def directed():
    # Enumerate oriented simple graphs, removing sources to test acyclicity.
    for q in (Fraction(1, 2), Fraction(2, 3)):
        v = 1/q - 1
        counts, traces = [1], [0]
        for n in range(1, 6):
            edges = list(combinations(range(n), 2))
            total = 0
            for orientation in product((-1, 0, 1), repeat=len(edges)):
                parents = [0]*n
                for (i, j), sign in zip(edges, orientation):
                    if sign == 1:
                        parents[j] |= 1 << i
                    elif sign == -1:
                        parents[i] |= 1 << j
                live = (1 << n)-1
                while live:
                    remaining = sum(1 << j for j in range(n)
                                    if live & (1 << j) and parents[j] & live)
                    if live == remaining:
                        break
                    live = remaining
                if not live:
                    total += v**(len(edges)-orientation.count(0))
            counts.append(total*q**comb(n, 2)/factorial(n))
            trees = sum(c*q**j for j, c in queue_polynomial(n).items())
            traces.append(trees*(1-q)**(n-1)/factorial(n-1))
            assert n*counts[n] == sum(traces[k]*counts[n-k] for k in range(1, n+1))


def moments(n):
    counts = queue_polynomial(n)
    m = sum(j*c for j, c in counts.items())
    f = sum(j*(j-1)*c for j, c in counts.items())
    k = n-1
    assert 12*f+28*n*m == (5*k**3-k**2-4*k)*n**(n-2)


def scaled_integral(x, h):
    # Symmetry permits integrating the real part on the right half-line.
    c = 2**(1/3)
    b = 1/(1+x)
    delta = x*h*h/c

    def integrand(t):
        v = c*h*(t+1j*b)
        exponent = (1j*v-v*v/2-(1+delta)*np.expm1(1j*v))/h**3
        return np.exp(exponent).real

    return quad(integrand, 0, 16/np.sqrt(b), epsabs=1e-10, limit=500)[0]/np.pi


def zero_test(alpha):
    c = 2**(1/3)
    errors = []
    for h in (.04, .02, .01, .005, .0025):
        x = brentq(scaled_integral, alpha-.12, alpha+.12, args=(h,), xtol=1e-12)
        est = (x-alpha+c*h/6)/(c*h*alpha)**2
        errors.append(float(abs(est-47/180)))
    print("Airy zero", alpha, "coefficient errors", errors)
    assert errors[-1] < .003 and errors[-1] < errors[0]


def laplace(tau, zeros):
    a = (2*tau)**(1/3)
    weights = np.exp(-a*zeros)
    limit = np.sqrt(8*np.pi*tau)*weights.sum()
    b = 49*tau/18+1/12-a*a*(weights @ (zeros**2))/(45*weights.sum())
    errors = []
    for n in (128, 512, 2048):
        ratio = transform(n, tau)/limit
        errors.append(float(n*(ratio-1-7*np.sqrt(tau/n)/3)-b))
    print("tau", tau, "B", b, "coefficient errors", errors)
    assert all(.35 < abs(y/x) < .65 for x, y in zip(errors, errors[1:]))


if __name__ == "__main__":
    algebra()
    directed()
    for n in range(2, 21):
        moments(n)
    zeros = -ai_zeros(300)[0]
    for alpha in zeros[:4]:
        zero_test(alpha)
    for tau in (.1, 1., 4.):
        laplace(tau, zeros)
    print("PASS symbolic identities, 10 DAG checks, 19 exact moment checks, 20 roots, 9 transforms")
