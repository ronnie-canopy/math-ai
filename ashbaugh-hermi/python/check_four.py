"""Exact rational checks for Lotfi Hermi, notes/four-moments.md."""
from check_moments import Q, atan_inv, exp_sum


def check():
    pi0, pi1 = Q("3.1415926535"), Q("3.1415926536")
    assert pi0 < 16*atan_inv(5, 9)-4*atan_inv(239, 4)
    assert pi1 > 16*atan_inv(5, 10)-4*atan_inv(239, 3)
    x = Q(".9108")
    r0, r1 = Q("2.392221807"), Q("2.392221808")
    assert r0**2 < 2*pi0*x < 2*pi1*x < r1**2
    # The three expressions are affine in r, hence endpoint checks suffice.
    for r in [r0, r1]:
        m, n, l, k = r/2, 5*x/3, 15*x*r/16, 221*x*x/63
        assert 0 < (25-80*m+94*n-48*l+9*k)/25 < Q(".005833")
        assert 0 < (25*n-30*l+9*k)/4 < Q(".715135")
        assert 0 < (1170*m-2961*n+2412*l-621*k)/100 < Q(".244140")
    assert exp_sum(Q(-1), 14) < Q(".367880")
    assert exp_sum(Q(-5, 3), 14) < Q(".188876")
    bound = Q(".005833")+Q(".715135")*Q(".367880")+Q(".244140")*Q(".188876")
    assert bound < Q(".315030") < Q(".315040") < 2*exp_sum(x/6-2, 15)
    assert 4*x*Q("2.02817") < exp_sum(Q(2), 12)

    y = Q(".911")
    r0, r1 = Q("2.39248"), Q("2.39249")
    assert r0**2 < 2*pi0*y < 2*pi1*y < r1**2
    m0, m1, n = r0/2, r1/2, 5*y/3
    a0 = (4*n-15*y*r1/16)/(4*m1-n)
    a1 = (4*n-15*y*r0/16)/(4*m0-n)
    assert 4*m0 > n and Q("1.2336") < a0 < a1 < Q("1.234")
    assert (4*m0-n)/(a1*(4-a0)) > Q(".957")
    assert (4*m1-n)/(a0*(4-a1)) < Q(".958")
    assert n > a1*m1 and (n-a0*m0)/(4*(4-a1)) < Q(".004")
    assert Q(".038")+Q(".957")*exp_sum(Q("-1.234"), 13) > Q(".316")
    assert 2*exp_sum(y/6-2, 14) < Q(".316")
    assert exp_sum(Q(2), 12)+Q(7, 6)*Q(2**13, 6227020800) < 4*y*Q("2.028")
    print("Four-moment comparison and three-moment obstruction passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
