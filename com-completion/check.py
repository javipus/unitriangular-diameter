"""Finite checker for the lexicographic completion, using only tope bitstrings."""
from collections import Counter
from functools import lru_cache


@lru_cache(maxsize=None)
def submasks(mask):
    return tuple(i for i in range(mask + 1) if i & mask == i)


def traces(topes, mask):
    return {t & mask for t in topes}


def shattered(topes, n):
    return {s for s in range(1 << n) if len(traces(topes,s)) == 1 << s.bit_count()}


def complete(topes, n):
    # The most significant coordinate has highest priority, and 1 denotes +.
    old = shattered(topes, n)
    forbidden = {}
    for s in range(1, 1 << n):
        if s in old:
            continue
        if all((s ^ (1 << i)) in old for i in range(n) if s & (1 << i)):
            forbidden[s] = max(set(submasks(s)) - traces(topes,s))
    return {v for v in range(1 << n)
            if all(v & mask != pattern for mask,pattern in forbidden.items())}


def verify(topes, n):
    result = complete(topes, n)
    old = shattered(topes, n)
    # Independent ampleness test: for each direction set find an actual cube.
    strong = {s for s in range(1 << n)
              if any(all(v ^ m in result for m in submasks(s)) for v in result)}
    assert topes <= result and old == shattered(result,n) == strong
    assert len(result) == len(old)
    return len(result)


def is_com(topes, n):
    # Isometry: from each x take a step toward any other y, then induct.
    for x in topes:
        directions = [1 << i for i in range(n) if x ^ (1 << i) in topes]
        if any(x != y and not any((x ^ y) & d for d in directions) for y in topes):
            return False
    # Knauer-Marc Thm 1.1. Convex antipodal subgraphs are cube-face traces.
    # An antipodal pair spans that entire trace by isometry and convexity.
    # Its gate, if it exists, preserves precisely the free coordinates.
    full = (1 << n) - 1
    for free in range(1, full + 1):
        possible = traces(topes, free)
        for fixed in traces(topes, full ^ free):
            face = {v & free for v in topes if v & (full ^ free) == fixed}
            if all((v ^ free) in face for v in face) and face != possible:
                return False
    return True


def exhaustive(n):
    counts = Counter()
    for family in range(1, 1 << (1 << n)):
        topes = {v for v in range(1 << n) if family & (1 << v)}
        if is_com(topes,n):
            size = verify(topes,n)
            counts['COM families'] += 1
            counts['strict enlargements'] += size > len(topes)
    print(f"Q{n}: {dict(counts)}")


if __name__ == '__main__':
    for n in range(1,5):
        exhaustive(n)
    # Figure 10 of Chepoi-Knauer-Philibert: an isometric C8 times a P3.
    cycle = {0, 1, 3, 7, 15, 14, 12, 8}
    prism_pair = {base | layer << 4 for base in cycle for layer in (0,1,3)}
    assert is_com(prism_pair,6)
    assert max(s.bit_count() for s in shattered(prism_pair,6)) == 3
    print(f"C8 x P3: {len(prism_pair)} -> {verify(prism_pair,6)} topes, VC dimension 3")
