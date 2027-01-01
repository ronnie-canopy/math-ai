"""Part VII. Two almost resonant cubic waves in the weighted coordinate.

Check the coordinate identity symbolically, then use finite Fourier data with
the actual frequencies (1,sqrt(2)) in cycles per unit length. Never evaluate
the small energy splitting by subtracting rounded double precision values.
The residual is taken on the full finite support of the product, without
discarding output modes. These checks do not establish spectral type.
"""
import mpmath as mp
import sympy as sp


def coordinate():
    x, c, d = sp.symbols('x c d')
    u = sp.Function('u')(x)
    s = sp.Function('s')(x)
    f = sp.Function('f')(s)
    q = (c+u.diff(x)**2-2*u*u.diff(x, 2))/u**2
    h = sp.I*((u*f).diff(x, 3)+q*(u*f).diff(x)+q.diff(x)*u*f/2)+d*f/u**2
    subs = {s.diff(x, j): (1/u).diff(x, j-1) for j in (1, 2, 3)}
    result = h.subs(subs, simultaneous=True)
    assert sp.simplify(result-(sp.I*(f.diff(s, 3)+c*f.diff(s))+d*f)/u**2) == 0


def add(i, j):
    return (i[0]+j[0], i[1]+j[1])


def dot(a, b):
    return sum(v*b.get(i, 0) for i, v in a.items())


def multiply(w, a):
    out = {}
    for j, b in w.items():
        for i, v in a.items():
            l = add(i, j)
            out[l] = out.get(l, 0)+b*v
    return out


def beat(detuning):
    zero = (0, 0)
    h = (-1, 1)

    def freq(i):
        return 2*mp.pi*(i[0]+mp.sqrt(2)*i[1])

    beta = freq(h)+detuning
    left = -(2*beta + mp.pi)/3
    middle = left + beta
    right = middle + mp.pi

    def poly(k):
        return (k-left)*(k-middle)*(k-right)

    k = mp.findroot(lambda z: poly(z)-poly(z+freq(h)), left)
    energy = poly(k)
    small = mp.mpf('1e-6')
    w = {zero: 1, h: small, (1, -1): small, (2, 1): mp.mpf('0.02'), (-2, -1): mp.mpf('0.02')}

    def symbol(i):
        return poly(k+freq(i))

    assert abs(symbol(h)-energy) < mp.mpf('1e-65')
    states = []
    levels = []
    for sign in (1, -1):
        level = energy/(1+sign*small)
        v = {zero: 1, h: sign}
        wv = multiply(w, v)
        for i, b in wv.items():
            if i not in v:
                v[i] = level*b/symbol(i)
        residual = {i: symbol(i)*v.get(i, 0)-level*b for i, b in multiply(w, v).items()}
        assert mp.sqrt(dot(residual, residual)) < abs(energy)**2
        norm = mp.sqrt(dot(v, multiply(w, v)))
        states.append({i: b/norm for i, b in v.items()})
        levels.append(level)
    a, b = states
    assert abs(dot(a, multiply(w, b))) < abs(energy)
    entry = dot(a, {i: mp.diff(poly, k+freq(i))*v for i, v in b.items()})
    expected = (mp.diff(poly, left)-mp.diff(poly, middle))/(2*mp.sqrt(1-small**2))
    assert abs(entry-expected) < 20*abs(energy)
    gap = abs(levels[0]-levels[1])
    assert gap > abs(energy)*small
    assert abs(energy)**2/gap < mp.mpf('1e-6')
    # Orthogonal spectral windows about the two targets have disjoint support.
    # For fixed averaging time the off-diagonal survives as the gap closes.
    assert abs(energy)**2 < gap/4
    for time in (1, 10**6):
        mean = mp.expm1(1j*gap*time)/(1j*gap*time)
        assert abs(mean-1) <= gap*time
        assert abs(entry*mean) > 1
    assert abs(2*entry/mp.pi) > 1


def main():
    coordinate()
    with mp.workdps(90):
        for n in (14, 24, 36):
            beat(mp.mpf(10)**(-n))
    print("ALL PASS")


if __name__ == "__main__":
    main()
