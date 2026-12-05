#!/usr/bin/env python3
"""DDS exercise 8: Paxos/PBFT fault bounds and Byzantine quorum intersections."""
from itertools import combinations

n = 7
paxos_quorum = n // 2 + 1
print(f"Paxos n={n}: quorum={paxos_quorum}, permanent failures with safety+liveness={paxos_quorum - 1}")
assert paxos_quorum == 4

print("temporary crashes: safety is independent of how many replicas are down;")
print("liveness needs a live majority:", paxos_quorum)
for down in range(n + 1):
    alive = n - down
    print(f"  down={down}: alive={alive}, progress_possible={alive >= paxos_quorum}")

for f in range(1, 6):
    n_bft = 3 * f + 1
    q = 2 * f + 1
    nodes = set(range(n_bft))
    quorums = list(combinations(nodes, q))
    worst = min(len(set(a) & set(b)) for a in quorums for b in quorums)
    assert worst >= f + 1
    print(f"PBFT n={n_bft}, f={f}: quorum={q}, minimum pairwise intersection={worst} >= f+1={f+1}")

n_bft, f = 7, 2
faulty = {0, 3}
quorums = [set(c) for c in combinations(range(n_bft), 2 * f + 1)]
for a in quorums:
    for b in quorums:
        inter = a & b
        assert len(inter) >= f + 1
        assert inter - faulty, (a, b, "intersection entirely faulty")
print(f"PBFT n={n_bft}, f={f}, faulty={sorted(faulty)}: every quorum pair intersects in a correct node")
print("all exercise-8 quorum checks passed")