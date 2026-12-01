"""Exact finite-support search for Berry's conjecture B (undiscounted horizon)."""
from functools import cache
from itertools import combinations, product


def scan(support, weights, denominator=6):
    @cache
    def mass(wins, losses):
        return sum(w*p**wins*(denominator-p)**losses for p,w in zip(support,weights))

    @cache
    def value(a,b,c,d,h):
        return max(actions(a,b,c,d,h)) if h else 0

    def actions(a,b,c,d,h):
        # Both values scaled by mass(a,b)*mass(c,d)*denominator**h.
        immediate = denominator**(h-1)
        right = (mass(a+1,b)*mass(c,d)*immediate + value(a+1,b,c,d,h-1)
                 + value(a,b+1,c,d,h-1))
        left = (mass(c+1,d)*mass(a,b)*immediate + value(a,b,c+1,d,h-1)
                + value(a,b,c,d+1,h-1))
        return right,left

    tested = ties = 0
    for a,b,c,d in product(range(5),repeat=4):
        if not (a+b < c+d <= 4):
            continue
        if mass(a+1,b)*mass(c,d) < mass(c+1,d)*mass(a,b):
            continue
        for h in range(1,8):
            right,left = actions(a,b,c,d,h)
            if right < left:
                raise ValueError((support,weights,(a,b,c,d),h,right,left))
            tested += 1
            ties += right == left
    value.cache_clear()
    return tested,ties


if __name__ == '__main__':
    total = ties = 0
    for support in combinations(range(1,6),3):
        for weights in [(1,1,1),(1,3,1),(3,1,2),(2,1,3)]:
            n,t = scan(support,weights)
            total += n
            ties += t
    print(f"{total} eligible prior/history/horizon cases; {ties} ties; no strict reversal.")
