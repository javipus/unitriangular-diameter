"""Generate or check one profitable unilateral deviation per stationary profile."""
import argparse
import csv
from itertools import product
from pathlib import Path

# Printed vertex names in Figure 1 of Butyrin et al., arXiv:2406.14587v2.
MOVES = {
    "s1": ("u2", "v1", "v2"),
    "u1": ("u2", "v1"), "u2": ("u1", "u3"),
    "v1": ("u3", "v2"), "u3": ("v1", "v3"),
    "v2": ("v3", "a1"), "v3": ("v2", "a2"),
}
OWNED = (("s1", "u1", "v1"), ("u2", "v2"), ("u3", "v3"))
ORDER = (("c1","a1","c2","c3","a2"), ("a2","c1","c2","a1","c3"),
         ("c3","c1","a2","c2","a1"))
CYCLES = {frozenset(pair): label for pair,label in
          [(("u1","u2"),"c1"), (("v1","u3"),"c2"), (("v2","v3"),"c3")]}
STRATEGIES = [list(product(*(MOVES[v] for v in group))) for group in OWNED]
PROFILES = list(product(*(range(len(s)) for s in STRATEGIES)))
HEADER = ["strategy_1","strategy_2","strategy_3","outcome","player","new_strategy","new_outcome"]


def outcome(profile):
    successor = {}
    for group, strategies, index in zip(OWNED, STRATEGIES, profile):
        successor.update(zip(group, strategies[index]))
    path = []
    vertex = "s1"
    while vertex in successor:
        if vertex in path:
            return CYCLES[frozenset(path[path.index(vertex):])]
        path.append(vertex)
        vertex = successor[vertex]
    assert vertex in ("a1","a2")
    return vertex


def change(profile, player, alternative):
    return profile[:player] + (alternative,) + profile[player+1:]


def generate():
    for profile in PROFILES:
        current = outcome(profile)
        for player, strategies in enumerate(STRATEGIES):
            for alt in range(len(strategies)):
                after = outcome(change(profile,player,alt))
                if ORDER[player].index(after) > ORDER[player].index(current):
                    yield (*profile,current,player+1,alt,after)
                    break
            else:
                continue
            break
        else:
            raise ValueError(f"Equilibrium at {profile}")


def verify(rows):
    seen = set()
    for a,b,c,before,owner,alt,after in rows:
        profile = (int(a),int(b),int(c))
        player = int(owner)-1
        assert profile in PROFILES and profile not in seen and 0 <= player < 3
        assert 0 <= int(alt) < len(STRATEGIES[player])
        assert before == outcome(profile)
        assert after == outcome(change(profile,player,int(alt)))
        assert ORDER[player].index(after) > ORDER[player].index(before)
        seen.add(profile)
    ranks = tuple(sum(any(order.index(c) > order.index(t) for c in CYCLES.values())
                      for t in ("a1","a2")) for order in ORDER)
    assert ranks == (1,2,1) and len(PROFILES) == 192 and seen == set(PROFILES)
    print(f"Ranks {ranks}. Verified {len(seen)} profitable unilateral deviations, one per profile.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    path = Path(__file__).with_name("certificate.csv")
    if args.generate:
        with path.open("w", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(HEADER)
            writer.writerows(generate())
    with path.open(newline="") as stream:
        reader = csv.reader(stream)
        assert next(reader) == HEADER
        verify(reader)
