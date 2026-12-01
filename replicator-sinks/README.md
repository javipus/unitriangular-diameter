# Two response-graph sinks and one replicator sink chain component

Biggar and Shames' Conjecture 7.1 predicts a bijection for all finite games between sink strongly connected components of the response graph and sink chain components of the continuous-time, multi-population replicator. A response edge is a unilateral payoff improvement (all unilateral comparisons below are strict). A sink chain component is a terminal equivalence class for mutual reachability by arbitrarily accurate, arbitrarily long-step pseudo-orbits. The authors give an equivalent test immediately after the conjecture: for each graph sink there must be an attractor which contains that sink and excludes all other graph sinks. [Original paper, §7](https://proceedings.mlr.press/v201/biggar23a/biggar23a.pdf)

Biggar and Papadimitriou disproved the conjecture, including for three players via an invariant diagonal in a binary subgame. This note gives a concrete integer-payoff realization of their mechanism with all graph comparisons independently reproducible. [Counterexample paper, §2.2 and Lemma 2.3](https://arxiv.org/abs/2502.07975v4)

## The game

The first two players have actions 0,1,2 and the third has actions 0,1. The rows and columns are indexed by the first and second players in increasing order. Each entry gives the three payoffs in player order.

| Third player chooses 0 | Column 0 | Column 1 | Column 2 |
|---|---|---|---|
| Row 0 | (0,0,0) | (2,2,2) | (1,1,1) |
| Row 1 | (2,2,2) | (0,0,0) | (0,3,1) |
| Row 2 | (−1,2,1) | (3,1,1) | (2,0,1) |

| Third player chooses 1 | Column 0 | Column 1 | Column 2 |
|---|---|---|---|
| Row 0 | (2,2,2) | (0,0,0) | (2,1,0) |
| Row 1 | (0,0,0) | (2,2,2) | (0,−1,0) |
| Row 2 | (3,1,0) | (−1,0,0) | (1,2,0) |

Write a=(0,0,0) and b=(1,1,1). The checker enumerates every unilateral comparison and computes reachability in both directions. Exactly two strongly connected components have no outgoing edge: the 12 profiles reachable from a, and the singleton b. In particular b is a strict pure Nash equilibrium.

## Why the correspondence fails

Strategies of probability zero stay absent under the replicator equation. On the binary subgame every player receives 2 at odd-parity profiles and 0 at even-parity profiles. When both opponents play action 1 with probability w, the payoff advantage of 1 over 0 is twice the probability of even opponent parity minus twice the probability of odd opponent parity. This equals 2(1−2w)² for each player. On the invariant diagonal where all three probabilities equal w the equation is therefore

    dw/dt = 2w(1−w)(1−2w)².

Its right side is strictly positive on (0,½) and (½,1). Each interval is a trajectory with the displayed endpoints as its backward and forward limits, respectively. If an attractor contains the backward limit of a trajectory, the entire trajectory belongs to it: sufficiently far back the trajectory lies in a fixed attracting neighborhood, and its later point lies in the images of that neighborhood at arbitrarily large times. Closedness then includes the forward limit. Apply this first to the lower interval and then to the upper interval. Every attractor containing a must contain b. This directly violates the attractor-separation criterion for Conjecture 7.1.

Equivalently the two trajectories give chain reachability from a to b (jump from each fixed point to a sufficiently nearby point of its outgoing orbit, then follow that orbit arbitrarily long). Each sink chain component contains a graph sink by Biggar and Shames' Theorem 4.1. The strict equilibrium b is itself an attracting singleton and hence a sink chain component: near b the payoff of action 1 exceeds every alternative by a uniform positive margin, so the ratios of alternative probabilities to action 1 decay exponentially. No sink chain component can contain a because it would have to contain b as well. This gives exactly one sink chain component despite the two graph sinks.

Run `python3 check.py` to reproduce the discrete certificate and the polynomial identity for each player. The conclusion about the continuous flow uses the argument above. Independent human review of this reproduction is pending.
