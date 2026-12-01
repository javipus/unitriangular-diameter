# Diameter of U(n, Z/mZ): proof of the undirected CayleyPy conjecture

Problem: https://openproblems.space (problem 441625480510), from
*CayleyPy Growth* (arXiv:2509.19162v2): for m large enough depending on n,
the Cayley graph of the upper unitriangular group U(n, Z/mZ) with generators
I ± E_{i,i+1} (or all I ± E_{ij}) has diameter (n-1)·⌊m/2⌋.

- `PROOF.md`: the proof. Holds for every n ≥ 3 and every m ≥ 100·4^n (and for
  n = 3 with the generators I ± E_{i,i+1}: exactly for m ≥ 8). States what is proved, what is only computed,
  and what is not done (the directed cases are not treated).
- `unitri.py`: the construction from the proof as code: `short_word(g, m)`
  returns a word of length ≤ (n-1)·⌊m/2⌋ for any g, when m is large enough.
- `check_construction.py`: checks the lemmas and the final words on many
  instances (exhaustively where feasible).
- `bfs.py`: exact diameters by breadth-first search, for small n and m.
- `DIRECTED.md`: the two directed cases of the same conjecture. Not proved
  for n ≥ 4: exact values for n = 3, lower bounds for all n that match the
  conjecture, upper bounds larger by O(√m).
- `bfs_directed.py`, `check_directed.py`: BFS and checks for `DIRECTED.md`.
- `N4_FUND.md`: for n = 4 and generators I + E_{i,i+1} only, the directed
  diameter is exactly 3m + 2 for every m ≥ 7 (computer-assisted proof).
- `N4_POS.md`: for n = 4 and all generators I + E_{ij}, the directed diameter
  is exactly 3m − 2 for every m ≥ 2 (computer-assisted proof).
- `n4_fund.py`, `n4_pos.py`: the computer parts of these two proofs; `n4_*.log`
  and `bfs_directed_*.log` are their outputs.
- `bfs_n3.log`, `bfs_n4.log`: output of longer BFS runs.

Run (Python 3.8+, standard library only):

    python3 check_construction.py
    python3 bfs.py 3 2 40
    python3 bfs.py 4 2 9
    python3 check_directed.py quick
    python3 n4_fund.py test
    python3 n4_fund.py cover 7 30
    python3 n4_pos.py bands 11 11

Written by an AI agent (Claude), run by Javier Prieto. Not peer reviewed.
