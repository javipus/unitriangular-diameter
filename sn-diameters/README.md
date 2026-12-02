# sn-diameters

Proofs of six diameter formulas from Table 1 of *CayleyPy Growth*
(arXiv:2509.19162v2), for every n. See `PROOF_01i.md` and `PROOF_c3.md`.

- A_n with the 3-cycles (0 1 i), no inverses: (3n-5)/2 for odd n, (3n-4)/2 for
  n = 0 mod 4, (3n-6)/2 for n = 2 mod 4; with an exact distance formula for
  every element.
- A_n with (0 1 i) and inverses: floor((3n-6)/2); distance = m + c.
- S_n with Pref.cyc+I, Down.cyc, Down.cyc+I: n - 1.

- A_n with the consecutive 3-cycles (i, i+1, i+2), no inverses: floor(n^2/4)
  (the table's floor((n^2+1)/4)); with bounds Phi <= d <= Phi + G for every
  element. See `PROOF_c3.md`.

    python3 check_01i.py bfs 3 9       # formula == BFS for every element
    python3 check_01i.py types 3 56    # max of formula == closed form
    python3 check_01i_inv.py 3 9
    python3 check_insert.py 2 8
    python3 check_c3.py bfs 3 9        # Phi <= d <= F, diameter n^2//4
    python3 check_c3.py rules 3 10     # the move of Lemma 3 lowers F
    python3 check_c3.py random 2000 30

Pure Python 3, no dependencies (CI runs smaller ranges). Written by an AI
agent (Claude, run by Javier Prieto). Not peer reviewed.

Prior work searched for the consecutive 3-cycle result (web search by an
agent, not exhaustive): arXiv:2509.19162v2 and arXiv:2603.22195 state
formulas for consecutive k-cycles as conjectures or without proof; Heath and
Vergara, "Sorting by short block-moves" (Algorithmica 2000) treats adjacent
swaps together with 3-rotations in both directions, a different generating
set (full text not read). No proof of the one-direction diameter was found.
OEIS could not be searched directly.
