"""Check Marc's graph6 census in a fresh isometric embedding of each graph."""
from collections import Counter, deque
from hashlib import sha256
from pathlib import Path
import sys
from urllib.request import urlopen
from check import is_com, verify

URL = ('https://raw.githubusercontent.com/tilenmarc/partial_cubes/'
       '83408a402b56b5a8f434b1631c78db216a0bb847/partial_cubes_i5.txt')


def embed(line):
    n = line[0] - 63
    assert 1 <= n < 63
    bits = iter((char-63) >> i & 1 for char in line[1:] for i in reversed(range(6)))
    neighbors = [set() for _ in range(n)]
    for v in range(n):
        for u in range(v):
            if next(bits):
                neighbors[u].add(v)
                neighbors[v].add(u)
    dist = []
    for source in range(n):
        row = {source: 0}
        queue = deque([source])
        while queue:
            u = queue.popleft()
            for v in neighbors[u] - row.keys():
                row[v] = row[u]+1
                queue.append(v)
        assert len(row) == n
        dist.append(row)
    # Each edge determines a semicube cut. Orient the cut away from vertex 0.
    cuts = set()
    for u in range(n):
        for v in neighbors[u]:
            side = tuple(dist[w][u] < dist[w][v] for w in range(n))
            cuts.add(tuple(x != side[0] for x in side))
    labels = [sum(bit << i for i,bit in enumerate(col)) for col in zip(*sorted(cuts))]
    if n == 1:
        labels = [0]
    assert all((labels[u]^labels[v]).bit_count() == dist[u][v]
               for u in range(n) for v in range(n))
    return set(labels), len(cuts)


if __name__ == '__main__':
    data = Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(URL,timeout=30).read()
    assert sha256(data).hexdigest() == '6018ccf290ec273e58fe90009018cd111eaf8ac8ff2b05ac1190048c63458823'
    counts = Counter()
    for line in data.splitlines():
        topes,n = embed(line)
        counts['graphs'] += 1
        if is_com(topes,n):
            counts['COM graphs'] += 1
            counts['strict enlargements'] += verify(topes,n) > len(topes)
    print(dict(counts))
