"""Breadth-first search on Cayley graphs of S_n (pure Python).

A permutation is a tuple p with p[i] = image of i (0-based).  A generator g
acts on the right: the neighbour of p is the arrangement q with
q[i] = p[g[i]] (the generator permutes positions).  Words are not assumed to
contain inverses: pass the inverses explicitly for the undirected graph.
"""
import sys
from itertools import permutations

def bfs(n, gens):
    """Return (layer sizes, list of elements of the last layer)."""
    start = tuple(range(n))
    seen = {start}
    frontier = [start]
    layers = [1]
    last = frontier
    while True:
        nxt = []
        for p in frontier:
            for g in gens:
                q = tuple([p[i] for i in g])
                if q not in seen:
                    seen.add(q); nxt.append(q)
        if not nxt: break
        layers.append(len(nxt)); last = nxt; frontier = nxt
    return layers, last

def inv(g):
    r = [0] * len(g)
    for i, x in enumerate(g): r[x] = i
    return tuple(r)

def cyc(n, *cycles):
    g = list(range(n))
    for c in cycles:
        for a, b in zip(c, c[1:] + c[:1]): g[a] = b
    return tuple(g)

def with_inverses(gens):
    out = []
    for g in gens:
        for h in (g, inv(g)):
            if h not in out: out.append(h)
    return out

FAMILIES = {
    # name: n -> generators (directed list)
    "LX":  lambda n: [cyc(n, list(range(n))), cyc(n, [0, 1])],
    "LRX": lambda n: with_inverses([cyc(n, list(range(n))), cyc(n, [0, 1])]),
    "coxeter": lambda n: [cyc(n, [i, i + 1]) for i in range(n - 1)],
    "cyclic_coxeter": lambda n: [cyc(n, [i, (i + 1) % n]) for i in range(n)],
    "star": lambda n: [cyc(n, [0, i]) for i in range(1, n)],
    "pancake": lambda n: [tuple(list(range(k, -1, -1)) + list(range(k + 1, n))) for k in range(1, n)],
}

if __name__ == "__main__":
    name, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    for n in range(lo, hi + 1):
        layers, last = bfs(n, FAMILIES[name](n))
        print(f"{name} n={n} diameter={len(layers)-1} last layer={len(last)} "
              f"example={last[0] if len(last) else None}", flush=True)
