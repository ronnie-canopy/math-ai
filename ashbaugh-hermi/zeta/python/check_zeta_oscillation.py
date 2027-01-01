"""Exact rational coefficient checks and numerical asymptotics for Lotfi Hermi."""
import mpmath as mp
from flint import fmpq as Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def coefficient(n, a):
    # Logarithmic differentiation of B^(-n-1-a), from zeta-top.md.
    H = [Q(1)]
    for k in range(1, n+1):
        H.append(-sum(((a+n)*j+k)*B[j]*H[k-j] for j in range(1, k+1))/k)
    return H[-1]


def real(x):
    return mp.mpf(int(x.p))/int(x.q)


mp.mp.dps = 60
r = mp.findroot(lambda t: mp.sinh(2*t)-2*t, 1.38+3.75j)
v = mp.sinh(r)**2/2
R, theta = abs(v), mp.arg(v)
print("critical r, V", mp.nstr(r, 17), mp.nstr(v, 17))
print("radius, angle, sign-change density", *(mp.nstr(x, 16) for x in (R, theta, theta/mp.pi)))
B = [Q(1)]
for j in range(1, 241):
    B.append(B[-1]*Q(-12*j, 2*j+3))


def V(t):
    return (t*mp.coth(t)-1)/2


def U(t):
    return mp.sinh(t)**2/6


g, h = mp.diff(V, r, 3), mp.diff(V, r, 4)
b = mp.sqrt(-2*v)
c = -g*b*b/6
e = b**3*(5*g*g/72-h/24)
u0 = U(r)
u1 = b*mp.diff(U, r)
u2 = c*mp.diff(U, r)+b*b*mp.diff(U, r, 2)/2
u3 = e*mp.diff(U, r)+b*c*mp.diff(U, r, 2)+b**3*mp.diff(U, r, 3)/6
for alpha in [Q(1, 2), Q(1), Q(1, 3)]:
    a = real(alpha)
    A = r/(3*mp.sqrt(-2*v))*3**(-a)*mp.exp(2j*mp.pi*a)
    D = -mp.mpf(1)/8-(3*u3/u1+a*(1+3*u2/u0)+a*(a-1)/2*(u1/u0)**2)/2
    print("a =", alpha, "correction", mp.nstr(D, 10))
    for n in (40, 80, 120, 180, 240):
        exact = real(coefficient(n, alpha))
        scaled = exact*R**n*mp.sqrt(mp.pi*n)/(2*abs(A))
        predicted = mp.cos(mp.arg(A)-n*theta)
        two = mp.re(mp.exp(1j*(mp.arg(A)-n*theta))*(1+D/n))
        print(n, *(mp.nstr(t, 9) for t in (scaled, predicted, two, n*n*(scaled-two))))

        if n >= 80:
            assert abs(two-scaled) < abs(predicted-scaled)
        if n == 240:
            assert abs(two-scaled) < mp.mpf('0.002')
# Bracket predicted positive roots by exact polynomial values.
n = 240
phase = mp.arg(r/(3*b))-n*theta
brackets = []
for j in range(-110, -90):
    root = (mp.pi/2+j*mp.pi-phase)/(2*mp.pi)
    if 0 < root < 1:
        def correction(a):
            return -mp.mpf(1)/8-(3*u3/u1+a*(1+3*u2/u0)+a*(a-1)/2*(u1/u0)**2)/2
        est = root-mp.im(correction(root))/(2*mp.pi*n)
        m = int(mp.nint(1000*est))
        lo, hi = Q(m-1, 1000), Q(m+1, 1000)
        print("root", mp.nstr(root, 8), mp.nstr(est, 8), "bracket", lo, hi)
        brackets.append((lo, hi))
        assert coefficient(n, lo)*coefficient(n, hi) < 0
assert brackets == [(Q(380, 1000), Q(382, 1000)), (Q(875, 1000), Q(877, 1000))]
print("PASS")
