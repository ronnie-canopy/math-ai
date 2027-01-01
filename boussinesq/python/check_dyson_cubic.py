"""Dyson singularity of the density of states of H = i L_3 at zero energy (note dyson-cubic.md, #237).

p = 0, q_1 = a or b on unit cells, a = -pi^2 with probability P, b = pi^2 otherwise. At zero energy T(a) has the
eigenvalues exp(+-pi/2) with the lines (1, +-pi/2), and T(b) exchanges them. With v = kappa^2 P/(1-P):
log(1/h) Re w(ih) -> 4v, hence log^2(1/h) nu((-h,h)) -> 4v, and log(1/delta) Gamma[delta] -> v for the
exponent Gamma of -d^2-q_1/4 at i delta.
The cell matrices are written in the eigenbasis as an exact monomial part plus a small part computed with mpmath,
so that the exchange is exact in floating point and h = 1e-120 can be used.
Averages of the Green's function are at cell boundaries (fixed phase, not the phase average that defines nu), over
correlated snapshots. The printed spread is only an indication. The test of the constant 4v is the one for Re w.
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 160
K = mp.pi/2
SIDE = mp.matrix([[1, 1], [K, -K]])                      # columns e1 (expanding for a), e2


def square(m):
    """Action X -> m X m^T on (X11, X12, X22)."""
    a, b, c, d = m[0, 0], m[0, 1], m[1, 0], m[1, 1]
    return mp.matrix([[a*a, 2*a*b, b*b], [a*c, a*d+b*c, b*d], [c*c, 2*c*d, d*d]])


def cubic(q, h):
    """Transfer of L_3 g = h g over a unit cell with constant q, on (g, g'/2, (g''+q g/2)/2)."""
    j = mp.matrix([[0, 1, 0], [-q/2, 0, 1], [h, -q/2, 0]])
    s = mp.diag([1, mp.mpf(1)/2, mp.mpf(1)/2])
    return s*mp.expm(j)*mp.inverse(s)


def second(q, delta):
    """Transfer of -y'' - q y/4 = i delta y."""
    return mp.expm(mp.matrix([[0, 1], [-q/4-(1j*delta if delta else 0), 0]]))


def cells(h):
    """Float cell matrices in the eigenbasis: exact monomial part plus the correction."""
    out3, out2 = [], []
    inv, delta = mp.inverse(SIDE), mp.sqrt(h)
    s3, s3i = square(SIDE), square(inv)
    for q in (-mp.pi**2, mp.pi**2):
        zero2 = inv*second(q, 0)*SIDE
        for i in range(2):
            for j in range(2):
                if abs(zero2[i, j]) < mp.mpf(10)**(-140):
                    zero2[i, j] = 0
        off = [(0, 1), (1, 0)] if q < 0 else [(0, 0), (1, 1)]
        assert all(zero2[i, j] == 0 for i, j in off)
        zero3 = square(zero2)
        c3 = s3i*(cubic(q, h)-cubic(q, 0))*s3
        c2 = inv*(second(q, delta)-second(q, 0))*SIDE
        assert mp.norm(s3i*cubic(q, 0)*s3-zero3) < mp.mpf(10)**(-140)
        out3.append(np.array((zero3+c3).tolist(), float))
        out2.append(np.array((zero2+c2).tolist(), complex))
    return np.array(out3), np.array(out2)


def chain(mats, letters, start, shots=24):
    """Propagate normalized columns; letters has shape (steps, samples).

    Returns states at several times of the second half and the mean log growth there."""
    x, growth, count, kept = start.copy(), 0., 0, []
    half = len(letters)//2
    for n, row in enumerate(letters):
        x = np.einsum("sij,sj->si", mats[row], x)
        size = np.abs(x).sum(axis=1)
        x /= size[:, None]
        if n >= half:
            growth += np.log(size).mean()
            count += 1
            if (n-half) % max(half//shots, 1) == 0:
                kept.append(x)
    return np.array(kept), growth/count


def run(h, p, rng, samples, steps):
    m3, m2 = cells(mp.mpf(h))
    inverse3 = []
    for q in (-mp.pi**2, mp.pi**2):
        # right solutions solve the equation at -ih and are carried to the left
        inv = mp.inverse(SIDE)
        zero = mp.inverse(inv*second(q, 0)*SIDE)
        for i, j in ([(0, 1), (1, 0)] if q < 0 else [(0, 0), (1, 1)]):
            zero[i, j] = 0
        corr = square(inv)*(mp.inverse(cubic(q, -mp.mpf(h)))-mp.inverse(cubic(q, 0)))*square(SIDE)
        inverse3.append(np.array((square(zero)+corr).tolist(), float))
    # Preserve the seeded stream while avoiding two full float64 allocations.
    letters = np.empty((2, steps, samples), dtype=np.int8)
    for side in letters:
        for i in range(0, steps, 512):
            batch = side[i:i+512]
            batch[:] = rng.random(batch.shape) > p
    one = np.tile([1., 0, 1.], (samples, 1))
    x, rate = chain(m3, letters[0], one)
    y, _ = chain(np.array(inverse3), letters[1], one)
    assert x[..., [0, 2]].min() > 0 and y[..., [0, 2]].min() > 0
    # original first component g = X11+2X12+X22 in the basis (1,k),(1,-k); the pairing scales by det^2 = pi^2.
    # Left and right are independent, so all pairs may be used.
    means = []
    for u, v in zip(x, y, strict=True):
        gu, gv = u[:, 0]+2*u[:, 1]+u[:, 2], v[:, 0]+2*v[:, 1]+v[:, 2]
        pair = float(mp.pi**2)*(np.outer(u[:, 0], v[:, 2])+np.outer(u[:, 2], v[:, 0])-2*np.outer(u[:, 1], v[:, 1]))
        means.append((float(h)*np.outer(gu, gv)/(2*pair)).mean())
    means = np.array(means)
    z, gamma = chain(m2, letters[0], np.ones((samples, 2), complex))
    # The two heights are h and sqrt(h). Compare with uniform quantiles
    # using one sample per independent trajectory, not shared snapshots.
    length = float(-mp.log(h))
    ratios = [np.log(x[-1, :, 0]/x[-1, :, 2])/length,
              2*np.log(abs(z[-1, :, 0])/abs(z[-1, :, 1]))/length]
    midpoints = (2*np.arange(samples)+1)/samples-1
    distances = [np.mean(abs(np.sort(r)-midpoints)) for r in ratios]
    print("   log ratio distances to uniform (cubic, second)", np.round(distances, 4))
    if length > 250:
        # Finite length and sampling diagnostic, not an asymptotic error bound.
        assert max(distances) < .13
    return means.mean(), means.std(), rate/2, gamma


def smooth_profile():
    """A smooth symmetric bump: b with tr T(b) = 0, then a < 0 with slope 1/T(b)_12, exchange the lines."""
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq

    def bump(x):
        t = (x-0.5)/0.35
        return np.exp(-1/(1-t*t)) if abs(t) < 1 else 0.

    def cell(a):
        f = solve_ivp(lambda x, y: [y[1], -a*bump(x)*y[0]/4, y[3], -a*bump(x)*y[2]/4], (0, 1), [1, 0, 0, 1],
                      rtol=1e-11, atol=1e-13, max_step=0.02).y[:, -1]
        return np.array([[f[0], f[2]], [f[1], f[3]]])

    b = brentq(lambda c: np.trace(cell(c)), 1, 120, xtol=1e-11)
    tb = cell(b)
    a = brentq(lambda c: np.sqrt(cell(c)[1, 0]/cell(c)[0, 1])-1/tb[0, 1], -4000, -1, xtol=1e-9)
    ta, m = cell(a), 1/tb[0, 1]
    up, down = np.array([1, m]), np.array([1, -m])

    # Positive determinant with the expanding vector first.
    frame = np.column_stack((up, -down))/np.sqrt(2*m)
    assert abs(np.linalg.det(frame)-1) < 1e-12
    assert np.linalg.norm(np.linalg.solve(frame, tb@frame)-np.array([[0, 1], [-1, 0]])) < 1e-8
    assert np.linalg.solve(frame, ta@frame)[0, 0] > 1

    def wedge(u, v):
        return abs(u[0]*v[1]-u[1]*v[0])/np.linalg.norm(u)/np.linalg.norm(v)

    err = max(wedge(ta@up, up), wedge(ta@down, down), wedge(tb@up, down), wedge(tb@down, up))
    print(f"smooth symmetric profile: b = {b:.5f}, a = {a:.5f}, kappa = {np.arccosh(np.trace(ta)/2):.4f}, error {err:.1e}")
    assert err < 1e-8 and b > 0 > a


def main():
    # the exchange for the constant profile
    t = second(mp.pi**2, 0)
    assert abs(t[0, 0]+t[1, 1]) < 1e-100 and abs(1/t[0, 1]-K) < 1e-100
    smooth_profile()
    rng = np.random.default_rng(237)
    for p, powers in ((0.5, (10, 40, 80, 120)), (0.8, (10, 40, 80, 120))):
        v = float(K)**2*p/(1-p)
        rows = []
        for e in powers:
            lam = e*np.log(10)
            steps = int(8*(lam/(4*float(K)))**2*max(p/(1-p), (1-p)/p)+400)
            val, err, rate, gamma = run(mp.mpf(10)**-e, p, rng, 2500, steps)
            rows.append((lam, val*lam**2, err*lam**2, 2*rate, gamma))
            print(f"P={p} h=1e-{e:<3d} log^2 * h E Im G at cell ends = {rows[-1][1]:.2f} (spread {rows[-1][2]:.2f})   "
                  f"log(1/h) Re w = {rows[-1][3]*lam:.3f} (limit {4*v:.3f})   "
                  f"log(1/delta) Gamma = {gamma*lam/2:.3f} (limit {v:.3f})", flush=True)
        r = np.array(rows)
        # 1/Re w is linear in log(1/h) with slope 1/(4v), and 1/Gamma in log(1/delta) with slope 1/v
        cubic_slope = np.polyfit(r[1:, 0], 1/r[1:, 3], 1)[0]*4*v
        second_slope = np.polyfit(r[1:, 0]/2, 1/r[1:, 4], 1)[0]*v
        print(f"   slopes relative to the prediction: {cubic_slope:.3f}, {second_slope:.3f}")
        assert abs(cubic_slope-1) < .07 and abs(second_slope-1) < .07
        assert r[1:, 1].max()/r[1:, 1].min() < 1.6
    print("ALL PASS")


if __name__ == "__main__":
    main()
