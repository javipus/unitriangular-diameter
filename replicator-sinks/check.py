"""Verify graph sinks and the diagonal replicator equation using exact integers."""
from itertools import product
from math import comb

# Layers indexed by player 3, rows by player 1, columns by player 2.
layers = [
    [[(0,0,0), (2,2,2), (1,1,1)],
     [(2,2,2), (0,0,0), (0,3,1)],
     [(-1,2,1), (3,1,1), (2,0,1)]],
    [[(2,2,2), (0,0,0), (2,1,0)],
     [(0,0,0), (2,2,2), (0,-1,0)],
     [(3,1,0), (-1,0,0), (1,2,0)]],
]
profiles = list(product(range(3), range(3), range(2)))
def payoff(p):
    x,y,z = p
    return layers[z][x][y]

edges = {p:set() for p in profiles}
for p in profiles:
    for q in profiles:
        changes = [i for i in range(3) if p[i] != q[i]]
        if len(changes) == 1:
            i, = changes
            assert payoff(p)[i] != payoff(q)[i]
            if payoff(q)[i] > payoff(p)[i]:
                edges[p].add(q)

def reachable(start):
    seen = {start}
    todo = [start]
    while todo:
        new = edges[todo.pop()] - seen
        seen.update(new)
        todo.extend(new)
    return seen

reach = {p:reachable(p) for p in profiles}
components = {frozenset(q for q in reach[p] if p in reach[q]) for p in profiles}
sinks = [s for s in components if all(edges[p] <= s for p in s)]
a,b = (0,0,0),(1,1,1)
assert {frozenset({b}),frozenset(reach[a])} == set(sinks) and len(reach[a]) == 12

# Coefficients of the advantage of action 1 over action 0 when both
# opponents play 1 with probability w, in ascending powers of w.
for i in range(3):
    poly = [0]*3
    for other in product(range(2),repeat=2):
        def profile(action):
            return other[:i]+(action,)+other[i:]
        delta = payoff(profile(1))[i]-payoff(profile(0))[i]
        k = sum(other)
        for j in range(3-k):
            poly[k+j] += delta * comb(2-k,j) * (-1)**j
    assert poly == [2,-8,8]
print("Two graph sinks of sizes 12 and 1; diagonal advantage 2(1-2w)^2 for all three players.")
