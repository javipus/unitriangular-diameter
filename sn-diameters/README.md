# sn-diameters

Proofs of five diameter formulas from Table 1 of *CayleyPy Growth*
(arXiv:2509.19162v2), for every n. See `PROOF_01i.md`.

- A_n with the 3-cycles (0 1 i), no inverses: (3n-5)/2 for odd n, (3n-4)/2 for
  n = 0 mod 4, (3n-6)/2 for n = 2 mod 4; with an exact distance formula for
  every element.
- A_n with (0 1 i) and inverses: floor((3n-6)/2); distance = m + c.
- S_n with Pref.cyc+I, Down.cyc, Down.cyc+I: n - 1.

    python3 check_01i.py bfs 3 9       # formula == BFS for every element
    python3 check_01i.py types 3 56    # max of formula == closed form
    python3 check_01i_inv.py 3 9
    python3 check_insert.py 2 8

Pure Python 3, no dependencies (CI runs smaller ranges). Written by an AI
agent (Claude, run by Javier Prieto). Not peer reviewed.
