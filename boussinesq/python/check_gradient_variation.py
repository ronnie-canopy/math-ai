"""III #344. Exact rational lower certificate and integer upper example.

No optimizer or floating-point inputs. See notes/review-344.md for the proof.
"""
from math import comb, factorial

import numpy as np
from sympy import QQ
from sympy.polys.rings import ring

R, r, u = ring("r,u", QQ)


def polynomial(w, d, sign, side, C):
    # D=1 section of the homogeneous residual, with t=|v|.
    a = QQ(1, 4)-C/3
    x = side*r*u
    y = r*(1-u)
    S = (1-y+x)/2
    A = (1-y-x)/2
    t = 4*y
    H = (3+4*a)*S*t**2+(1-2*a)*sign*t**3+x**2*(S+2*A)+3*sign*w[0]*t*x*A
    G = R.zero
    # Terms from differentiating the primitive. G is its t-derivative divided by a(x).
    co = iter(w[1:])
    for j in range(d+1):
        for i in range(d+1-j):
            if i+j < 2:
                continue
            f = x**i*y**j
            c = next(co)
            H += sign*t*c*(f+2*S*((2-i-j)*f+i*x**max(i-1, 0)*y**j))
            G += QQ(1, 4)*c*((2-i-j)*f+j*x**i*y**max(j-1, 0))
    return (4*a*H-S*G**2).exquo(r**2)


def bernstein(p):
    den, z = p.clear_denoms()
    assert den > 0
    m, n = z.degrees()
    # Positive factorial scaling clears every Bernstein denominator.

    def change(d):
        return np.array([[comb(i, j)*factorial(j)*factorial(d-j) for j in range(d+1)] for i in range(d+1)], object)
    M = np.zeros((m+1, n+1), object)
    for (i, j), val in z.items():
        M[i, j] = int(val)
    return change(m)@M@change(n).T


def halves(mat):
    n = len(mat)-1
    l, r = [], []
    for j in range(n+1):
        l.append(mat[0]*2**(n-j))
        r.append(mat[-1]*2**(n-j))
        mat = mat[:-1]+mat[1:]
    return np.array(l), np.array(r[::-1])


def verify(mat, depth=0):
    if mat.min() >= 0:
        return 1, depth
    assert depth < 40 and mat[0, 0] > 0, depth
    p, q = halves(mat.T)
    i, j = verify(p, depth+1)
    k, l = verify(q, depth+1)
    return i+k, max(j, l)


DEGREE = 10
LOWER = QQ(4052, 10000)
SCALE = 10**8
# Shared coefficients first. Then negative and positive slope tails.
CERTIFICATE = [
    119077340, -112943313, -638716189, 755280689, 1846725227, -2242122258, -1920057538,
    2487090315, 762575603, -1011776726, -78409681, -2029846268, 1977204142, 7822888922,
    -5769737876, -18854550195, 14616986926, 14686521480, -12628636230, 1014723830, -18323660663,
    39112899330, 9164615911, -82962690397, 1330792974, 99744682051, -23728843792, -27509262549,
    -23225180256, 138852985431, -219773845924, -45227132345, 269729184954, -6344581470, -132189460536,
    8419972186, 101845062344, -494213881431, 643661034264, 62620834345, -434166477894, 48447516837,
    47754455377, -258345223618, 1030046454879, -1094411536814, -29131887749, 364396342349, -45823645918,
    415533555087, -1325261260801, 1083919018791, 576437385, -127795254223, -431545468234, 1037006196138,
    -579364813311, 414826392, 281199146759, -452637593138, 129109593708, -104762519336, 84482445264,
    17053459203, -466047374, 617145319, 11547749091, -9717080214, -40572610375, 30287080287,
    40530865986, -24231488955, -7730864770, 119019211, 3460359214, -283306394, -98051891109,
    46453341074, 318861402747, -127674569687, -264932690239, 113036715225, -3645603194, -31439973187,
    -51470931225, 526656714283, 60548222849, -1170427682484, -174857258795, 743828933630, 40441891705,
    -92027683262, 232497982712, -913655524170, -170738610854, 863293959310, 526135618613, -114359893863,
    1183843402508, -460474761127, -163491849026, -642590406400, 609154348229, 58912921378, -3505114325953,
    999150275194, 1287280673357, 1079986778365, 358770673493, 4764830827031, -1730661833860, -704113828582,
    -773198688322, -3137823308234, 1133108652175, 600635217570, 789116048482, -162787033083,
]

SINES = [
    349154105, 30666502, 113533984, 42369137, 65452962, 40270328, 44576532,
    33831754, 32818304, 27307178, 25165252, 21810741, 19722268, 17410041,
    15643319, 13928115, 12494630, 11172073, 10022745, 8982458, 8062726,
    7235752, 6498815, 5837422, 5245750, 4714795, 4238821, 3811511,
    3427973, 3083466, 2773997, 2495883, 2245911, 2021172, 1819088,
    1637340, 1473859, 1326789, 1194466, 1075398, 968248, 871813,
    785016, 706887, 636556, 573241, 516239, 464918, 418709,
    377102, 339637, 305900, 275519, 248160, 223522, 201332,
    181349, 163350, 147140, 132540, 119390, 107546, 96878,
    87268, 78613, 70817, 63794, 57468, 51770, 46637,
    42013, 37848, 34096, 30716, 27671, 24929, 22458,
    20232, 18227, 16420, 14793, 13327, 12007, 10817,
    9745, 8779, 7909, 7126, 6420, 5784, 5211,
    4694, 4229, 3810, 3433, 3093, 2786, 2510,
    2262, 2038, 1836, 1654, 1490, 1343, 1210,
    1090, 982, 885, 797, 718, 647, 583,
    525, 473, 426, 384, 346, 312, 281,
    253, 228, 205, 185, 167, 150, 135,
    122, 110, 99, 89, 80, 72, 65,
    59, 53, 48, 43, 39, 35, 31,
    28, 26, 23, 21, 19, 17, 15,
    14, 12, 11, 10, 9, 8, 7,
    7, 6, 5, 5, 4, 4, 4,
    3, 3, 3, 2, 2, 2, 2,
    2, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 1,
]


def lower():
    d = DEGREE
    size = (d+1)*(d+2)//2-2
    assert len(CERTIFICATE) == 2*size-d
    w = [QQ(v, SCALE) for v in CERTIFICATE]
    for sign, weights in [(-1, w[:size]), (1, w[:d]+w[size:])]:
        for side in (-1, 1):
            poly = polynomial(weights, d, sign, side, LOWER)
            count, depth = verify(bernstein(poly))
            print("signs", sign, side, "boxes", count, "max depth", depth)


def upper():
    n = len(SINES)
    scale = 2*SCALE
    # a_j = i*p_j / scale. q_j = q[j] / scale**2.
    p = {j: SINES[abs(j)-1]*(1 if j > 0 else -1) for j in range(-n, n+1) if j}
    q = {j: 3*(scale*j*p.get(j, 0)+sum(w*p.get(j-l, 0) for l, w in p.items()))
         for j in range(-2*n, 2*n+1)}
    cube = sum(x*y*q.get(-j-l, 0) for j, x in q.items() for l, y in q.items())-q[0]**3
    grad = sum(j*j*x*x for j, x in q.items())*scale**2
    ratio = QQ(3, 4)-QQ(cube, grad)
    assert LOWER < ratio < QQ(405379088, 10**9)
    print("periodic quotient", ratio)


if __name__ == "__main__":
    assert __debug__, "run without optimization"
    lower()
    upper()
    print("PASS gradient bounds")
