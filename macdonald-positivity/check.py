"""Exact sparse q,t checks of the marked-hook coefficient formula."""
from collections import Counter
from functools import cache
from itertools import combinations
from math import comb


def partitions(n, bound=None):
    if n == 0:
        yield ()
        return
    for part in range(min(n, bound if bound is not None else n), 0, -1):
        for rest in partitions(n-part, part):
            yield (part,) + rest


def sources(n, m):
    if not m:
        for tail in partitions(n):
            yield (), tail
        return
    for first in range(n+1):
        for rest, tail in sources(n-first, m-1):
            yield (first,)+rest, tail


def shifted(poly, q=0, t=0, factor=1):
    return Counter({(u+q,v+t):factor*c for (u,v),c in poly.items()})


def add(*terms):
    total = Counter()
    for term in terms:
        total.update(term)
    return Counter({key:c for key,c in total.items() if c})


def shape(parts):
    return tuple(sorted((x for x in parts if x), reverse=True))


def row_sum(s):
    return sum(i*length for i,length in enumerate(s))


@cache
def elementary(s, k):
    weights = [(c,-r) for r,length in enumerate(s) for c in range(length) if (r,c)!=(0,0)]
    poly = Counter()
    for choice in combinations(weights,k):
        poly[sum(x for x,y in choice),sum(y for x,y in choice)] += 1
    return poly


@cache
def ordinary_hook(s,k):
    # All hook coefficients at once via the classical product in a marker z.
    series = [Counter({(0,row_sum(s)):1})] + [Counter() for _ in range(k)]
    for r,length in enumerate(s):
        for c in range(length):
            if (r,c) != (0,0):
                for i in range(k,0,-1):
                    series[i] = add(series[i],shifted(series[i-1],c,-r))
    return series[k]


def rank(a, tail, j):
    return 1 + sum(v>a[j] for v in a+tail) + a[:j].count(a[j])


def formula(a,tail,j,k):
    s = shape(a+tail)
    inc = sum(x<y for i,x in enumerate(a) for y in a[i+1:])
    return shifted(elementary(s,k),sum(a)-a[j],row_sum(s)+inc+rank(a,tail,j)-j-1)


def boundary(a,tail,k):
    # Remove marked positions from the right, then use ordinary branching.
    qshift = tshift = 0
    while len(a)>1:
        last = a[-1]
        a = a[:-1]
        qshift += last
        tshift += sum(x<last for x in a)
        tail += (last,)
    positive = ordinary_hook(shape(tail+(a[0]+1,)),k)
    correction = shifted(ordinary_hook(shape(tail+a),k-1),a[0],0,-1) if k else {}
    return shifted(add(positive,correction),qshift,tshift)


def verify():
    count = 0
    pairs = 0
    for n in range(1,9):
        for m in range(1,5):
            for a,tail in sources(n,m):
                for k in range(n):
                    row = [formula(a,tail,j,k) for j in range(m)]
                    assert row[0] == boundary(a,tail,k)
                    for poly in row:
                        assert all(u>=0 and v>=0 and c>0 for (u,v),c in poly.items())
                        assert sum(poly.values()) == comb(n-1,k)
                    count += m
                    for i in range(m-1):
                        if a[i] == a[i+1]:
                            assert row[i] == row[i+1]
                            continue
                        if a[i] < a[i+1]:
                            continue  # Both orders are tested together from the descent.
                        swap = a[:i]+(a[i+1],a[i])+a[i+2:]
                        u = formula(swap,tail,i,k)
                        v = formula(swap,tail,i+1,k)
                        dq,dt = a[i]-a[i+1],rank(a,tail,i+1)-rank(a,tail,i)
                        def times_A(p):
                            return shifted(p,dq,dt)
                        def lhs(p):
                            return shifted(add(p,shifted(times_A(p),factor=-1)),t=1)
                        # Clear the denominator 1-A in both coefficient identities.
                        f = row[i]
                        assert lhs(row[i+1]) == add(times_A(f),shifted(times_A(f),t=1,factor=-1),
                                                   u,shifted(times_A(u),t=-1,factor=-1))
                        assert lhs(v) == add(shifted(u,t=1),shifted(u,factor=-1),
                                             shifted(f,t=1),shifted(times_A(f),t=2,factor=-1))
                        pairs += 1
    # All six applicable terms of Lapointe's Example 29, independently transcribed.
    published = [[{(0,2):1},{(1,2):1,(0,1):1},{(1,1):1}],
                 [{(1,2):1},{(2,2):1,(1,1):1},{(2,1):1}]]
    for j in range(2):
        for k in range(3):
            assert formula((1,0),(2,),j,k) == published[j][k]
    print(f"{count} exact coefficients, {pairs} descent/ascent pairs, 6 published coefficients verified.")


if __name__ == '__main__':
    verify()
