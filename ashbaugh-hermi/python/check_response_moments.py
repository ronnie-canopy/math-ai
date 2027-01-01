"""Codex. Independent comparisons for Field and Layer in the heat draft."""
from math import log, pi, sin

from check_critical_layer import hankel
from check_polarizability import ball, disk_series, first_zero, identities
from scipy.integrate import quad


def main():
    identities()
    for d in (1, 2, 3, 4, 6, 10, 30):
        j2 = first_zero(d/2-1)**2
        moment = (j2 + d*(d-4)/2)/3
        field = (d*j2 + (d-6)*moment)/8
        values, second = ball(d, [0.])
        assert abs(values[0]/field-1) < 1e-10
        assert abs(second/moment-1) < 1e-10
        if d == 2:
            assert abs(disk_series()-field) < 1e-10
            print("Disk constant", field)
    # With s = exp(u), the fractional integral has exponential tails.
    from math import exp
    for gap in (.2, 1., 7.):
        for beta in (.25, .5, .75):
            result = quad(lambda u: exp((1-beta)*u)/(gap+exp(u)),
                          -160, 160, epsabs=1e-12, epsrel=1e-12)[0]
            assert abs(result*sin(pi*beta)/pi-gap**(-beta)) < 1e-11
    norm, boundary = hankel()
    ell = 2*.9961930199283631
    for h in (1e-3, 1e-4, 1e-5):
        # Shift the two thresholds together and differentiate the rate.
        derivative = (log(hankel(-h)[0])-log(hankel(h)[0]))/(2*h)
        assert abs(derivative-boundary) < 1e-7
    print("Critical rate and correction", -log(norm)/pi, ell*boundary/pi)
    print("PASS")


if __name__ == "__main__":
    main()
