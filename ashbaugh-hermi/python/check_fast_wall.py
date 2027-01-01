"""Cosine range for k >= 4. See notes/cosine-fast-referee.md. Requires python-flint."""
import certify_cosine_closed as closed
from certify_cosine_range import PI, ball, errors, taylor
from flint import acb, arb


def wall(n, w):
    L = PI/2
    z = n*n
    s = acb(-z, w).sqrt()
    t = acb(-z, 2*w).sqrt()
    if n % 2:
        l = s/(s*L).tanh()
        m = t*(t*L).tanh()
        dl = -l/(2*s*s)+L/(2*(s*L).sinh()**2)
    else:
        l = s*(s*L).tanh()
        m = t/(t*L).tanh()
        dl = -l/(2*s*s)-L/(2*(s*L).cosh()**2)
    u = l.real
    H = 2*(l*(l*m-s*s)).real+6*u*u/L+2*z*u+8*z*u*dl.real/L
    return 2*z*H/L*(2/(PI*w*w))**4


def compare():
    for n in (1, 2, 3, 4, 7, 10):
        for x in ('0.5', '2', '11.0861343', '40', '100'):
            w = arb(x)
            b = taylor(n, 256, w)[1][0]+ball(errors(n, 256)[1])
            v = wall(n, w)
            if not b.contains(v):
                raise ArithmeticError((n, w, b, v))
    print('30 boundary values inside spatial enclosures')
    print('limiting scaled coefficient', -64*(2-arb(2).sqrt())/PI**5)


def middle():
    # Enclose unnormalized mean B from above for all k >= 4.
    todo = [(arb('11.119'), arb(40))]
    count = 0
    while todo:
        a, b = todo.pop()
        w = a.union(b)
        alpha = 8*PI/w
        upper = wall(1, w) + arb('0.2')*(-48*alpha).exp()
        for n in range(2, 7):
            upper += arb(0).union((alpha*(1-n*n)).exp())*wall(n, w)
        if upper < 0:
            count += 1
            continue
        if b-a < arb('1e-6'):
            raise ArithmeticError((w, upper))
        mid = (a+b)/2
        todo.extend([(a, mid), (mid, b)])
    print('Middle range covered in', count, 'boxes')


def pair_test(a, b, derivative):
    """Independent test on Z^2 F via the unnormalized pair variance."""
    w = arb(a).union(arb(b))
    alpha = 8*PI/arb(w.upper())
    data = closed.levels(a, b)
    data.append((ball(arb(1)/3), ball(arb(1)/10), None, None))
    # Each final row bounds the entire tail, including its weighted first moment.
    rows = []
    for n, (A, B, dA, dB) in enumerate(data, 1):
        y = alpha*(n*n-1)
        tail = n == 6
        weight = (-y).exp()*(2 if tail else 1)
        rows.append((A, B, ball(1) if tail else w*dA, ball(1) if tail else w*dB, y, weight))
    bound = arb(0)
    for i, (A, B, U, V, y, q) in enumerate(rows):
        for j, (C, D, W, J, z, p) in enumerate(rows):
            if not i and not j:
                continue
            # Sum over ordered pairs, including both tails.
            if derivative:
                bound += p*q*(max(arb(0), V.upper())+(y+z)*max(arb(0), B.upper()))
            else:
                bound += p*q*max(arb(0), (-B).upper())
            diff = arb(abs(A-C).upper())
            penalty = diff*diff
            if derivative:
                penalty = 2*diff*abs(U-W)  # omitted term has factor 1-y-z < 0
            bound += p*q*alpha*penalty/4
    return rows[0][3]+bound < 0 if derivative else rows[0][1]-bound > 0


if __name__ == '__main__':
    compare()
    w = arb('11.0861342').union(arb('11.0861344'))
    a, b = [taylor(n, 128, w)[0][0]+ball(errors(n, 128)[0]) for n in (1, 2)]
    assert b-a > arb('0.00038')
    # Overlap adjacent real Taylor boxes by 0.002 to cover float rounding.
    for j in range(5):
        data = closed.levels(10.699+0.1*j, 10.801+0.1*j)
        for level in (1, 2):
            assert data[0][1]-data[level][1] > arb('2e-10')
    print('First two excited quartic gaps positive')
    middle()
    pieces = [(j/2, min((j+1)/2, 10.7), False) for j in range(22)]
    pieces += [(10.7, 10.9, True), (10.9, 11.12, True)]
    print('Small range covered in', sum(map(closed.small, pieces)), 'boxes')
    todo = pieces.copy()
    count = 0
    while todo:
        a, b, diff = todo.pop()
        if pair_test(a, b, diff):
            count += 1
            continue
        if b-a < 1e-5:
            raise ArithmeticError((a, b, diff))
        mid = (a+b)/2
        todo.extend([(a, mid, diff), (mid, b, diff)])
    print('Independent pair test passed in', count, 'boxes')
