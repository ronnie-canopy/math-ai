"""Exact endpoint checks for the single cubic field in dimensions 2-44."""
from fractions import Fraction as Q
from math import factorial


def check_ratio(d,w,beta,M,cap):
    v = Q(4*(d+4),81*d)+12*w*d*M/(d+2)**2*(Q(5,9)+Q(8*(d+4),81*(d+6)))
    # v [(1-beta/w)^(-n) - 1] < cap
    assert (1-beta/w)**(d+2) > (v/(v+cap))**2


def run():
    pi = Q('3.14159')
    for d,k in enumerate([319,385,451,515,579,642,705,768,830],2):
        radius2 = Q(k,1000)
        p = Q(d,2)
        j = d//2
        if d%2:
            bound = Q(factorial(2*j+2),4**(j+1)*factorial(j+1))**2/pi**(d-1)
        else:
            bound = factorial(j)**2/pi**d
        assert radius2**d > bound
        s4 = (5*p+6)/(256*p**4*(p+1)**2*(p+2)*(p+3))
        assert (p+1)**4 > s4*(radius2*d*(p*Q('7.9')+Q('1.45')))**4
        check_ratio(d,Q('7.9'),Q('1.45'),radius2/d,Q('0.998'))
    for d,w,cap,lim in [(14,10,76860,940),(23,14,70580,962),
                         (32,18,67650,974),(44,Q('23.5'),65510,976)]:
        M = Q(cap,10**6)
        # M_d^d = pi*d exp(1/(3d))/(2*pi*e)^d
        x = Q(1,3*d)
        assert (M*2*pi*Q('2.71828182'))**d > Q('3.14160')*d*(1+x+x*x/(2*(1-x)))
        check_ratio(d,w,Q('1.424'),M,Q(lim,1000))
    for d,w,L in [(18,6,Q('5.7')),(44,Q('5.5'),Q('5.37'))]:
        assert (d+2)*L > d*w+2*Q('1.424')
    print('PASS: nine small dimensions, two lower and four upper exterior endpoints')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    run()
