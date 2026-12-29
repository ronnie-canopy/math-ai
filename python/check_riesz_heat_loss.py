"""Numerical checks for riesz-heat-loss.tex. No step of the proof uses these."""
from mpmath import mp


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def log_prefactor(p, s):
    m = p + s
    return (p + s * mp.log(s) - m * mp.log(m)
            + mp.loggamma(m + 1) - mp.loggamma(s + 1))


def check_identity():
    # Multiple levels, a repeated level and endpoints of the truncated power.
    levels = [mp.mpf(x) for x in ("2", "3.5", "3.5", "6", "17")]
    count = 0
    for d in (3, 12, 101):
        p = mp.mpf(d) / 2
        for s in map(mp.mpf, ("1", "1.5", "12", "300")):
            m = p + s
            L = mp.beta(s + 1, p) / (mp.gamma(p) * (4 * mp.pi)**p)
            D = mp.mpf("1.25")
            for z in map(mp.mpf, ("3.5", "5", "20")):
                R = mp.fsum(max(z - E, 0)**s for E in levels)
                for t in (mp.mpf("0.4"), m / (z - D)):
                    weights = [mp.exp(-t * E) for E in levels]
                    T = (4 * mp.pi * t)**p * sum(weights)
                    b = t * z - s
                    X = [t * E - b for E in levels]
                    avg = mp.fsum(w * mp.exp(x) * max(1 - x/s, 0)**s
                                  for w, x in zip(weights, X)) / sum(weights)
                    lhs = mp.log(R / L) - m * mp.log(m / (mp.e*t)) - t*(z-D)
                    rhs = log_prefactor(p, s) + t*D + mp.log(T * avg)
                    require(abs(lhs - rhs) < mp.mpf("1e-60"), (d, s, z, t))
                    count += 1
    print(count, "direct comparisons of the two sides of the kernel identity passed")


def check_density():
    # The unrounded density at q = 1/(1-a), with a chosen on the predicted
    # scale. For integer p its binomial expansion is a finite gamma mixture.
    # The integral of X^j exp(-X) k_s(X) is s^(j+1) B(j+1,s+1).
    for d in (1000, 10000, 100000):
        p = mp.mpf(d) / 2
        a = d**(-mp.mpf(2)/5)
        orders = [mp.one, p/(d**mp.mpf("0.2")-1), p, p**4]
        mass = moment = mp.zero
        means = [mp.zero] * len(orders)
        factors = [s/(1+s) for s in orders]
        weight = mp.one
        for j in range(int(p)):
            mass += weight
            moment += weight * (j+1)*(j+2)
            for i, s in enumerate(orders):
                means[i] += weight * factors[i]
                factors[i] *= s/(s+j+2)
            weight *= (p-1-j)*(1-a)/p
            if weight < mp.mpf("1e-65"):
                break
        ratios = []
        for s, total in zip(orders, means):
            ell = mp.log1p(p/s)/2
            avg = total/mass
            require(0 < avg <= 1, (d, s, avg))
            if s >= 4:
                require(1 - avg <= moment/(s*mass), (d, s, avg))
            require(abs(log_prefactor(p, s) - ell) <= 1/(12*s), (d, s))
            ratio = (log_prefactor(p, s) + mp.log(avg))/min(mp.log(d)/10, ell)
            ratios.append(mp.nstr(ratio, 7))
        print("d =", d, "a^2 E[X^2] =", mp.nstr(a*a*moment/mass, 7),
              "log(P E[k])/M at 1, crossover, p, p^4 =", *ratios)


if __name__ == "__main__":
    mp.dps = 85
    check_identity()
    check_density()
