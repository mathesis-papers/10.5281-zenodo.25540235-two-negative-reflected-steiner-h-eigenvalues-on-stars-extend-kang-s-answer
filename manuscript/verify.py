"""Exact arithmetic for the star row equations. Run with Python 3."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def direct(n, k, t):
    x = [1+(n-1)*t] + [-t]*(n-1)
    y = [Q(2,n)-xi for xi in x]
    for i in (0, 1):
        row = 0
        for tail in product(range(n), repeat=k-1):
            vertices = {i, *tail}
            distance = len(vertices-{0}) if len(vertices)>1 else 0
            row += distance * prod(x[j] for j in tail[:-1]) * y[tail[-1]]
        yield row


def rows(n, k, t):
    h = Q(2,n)
    u = 1-(1+t)**(k-2)*(1-h-t)
    v = 1-t**(k-2)*(h+t)
    return (n-1)*u, (n-2)*u+v


def balance(n, k, t):
    c, d = rows(n,k,t)
    return d+c*(t/(1+(n-1)*t))**(k-1)


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O.")
    for n,k in [(3,4),(5,6),(24,4),(25,4),(48,4)]:
        for t in (Q(1,4),Q(1,2)):
            assert tuple(direct(n,k,t)) == rows(n,k,t)
    for s, expected in [(5,-85295770),(8,273617240)]:
        c,d = direct(30,4,Q(1,s))
        assert 30*s**3*(c+(s+29)**3*d)==expected
    print("Ten pairs of direct rows agree. Both Kang endpoint values agree.")
    for n in range(3,61):
        for k in range(4,27,2):
            for pivot in ([Q(1,4)] if n>=25 else [])+([Q(1,6)] if k>=20 else []):
                assert balance(n,k,Q(0))>0>balance(n,k,pivot)
                assert balance(n,k,1-Q(2,n))>0
                c,d=rows(n,k,pivot)
                assert (1+(n-1)*pivot)*c-(n-1)*pivot*d<0
            if n==48:
                c,d=rows(n,k,Q(1,2))
                assert 49*c-47*d<0 and balance(n,k,Q(1,2))<0
    print("Endpoint, interior and diagonal signs agree in the stated finite ranges.")
    # The shifted cubic identity follows from four evaluations.
    for t in map(Q, range(4)):
        z=t-Q(7,25)
        c,d=rows(24,4,t)
        assert d+c/92 == (Q(85,4)*z+Q(10049,240))*z**2-Q(23,250)*z+Q(229,18750)
    assert Q(23,250)**2-140*Q(229,18750)<0
    assert Q(10049,240)-Q(85,4)*Q(7,25)>35
    print("Quartic obstruction cubic and discriminant agree.")
    for lo,hi in [(Q(0),Q(1,4)),(Q(1,4),Q(23,25))]:
        f=lambda t: balance(25,4,t)
        for _ in range(48):
            mid=(lo+hi)/2
            if f(lo)*f(mid)<0:
                hi=mid
            else:
                lo=mid
        assert f(lo)*f(hi)<0
        print("n=25, k=4, root in",lo,hi)


if __name__ == "__main__":
    main()
