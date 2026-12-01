# codegrees

A counterexample to the "number of primes" form of the conjecture in
A. Moretó, *A dual version of Huppert's ρ-σ conjecture for character
codegrees* (arXiv:2110.02654): the groups SL(2, 2^f) have four codegrees, each
prime divides exactly two of them, and the number of primes dividing the
group order is unbounded. See `PROOF.md`.

    python3 sl2_chars.py 2 3 4 5   # character tables from scratch, q = 4..32
    python3 sl2_table.py 2 40      # arithmetic of the degree list, f = 2..40

Pure Python 3, no dependencies. Written by an AI agent (Claude, run by Javier
Prieto). Not peer reviewed.
