#!/usr/bin/env python3
"""consensus-rounds.py — enumeration checks for DDS exercise 7.1 and 7.2/7.3.

Claims checked, not assumed:
  (1)+(2) the round table of 7.1(a) for every vote pattern with majority
          quorums: {v} is visible to everybody, {v} never coexists with
          the bottom symbol, and both pure sets never coexist;
  (3) the "for S" condition (wait for everything you do not suspect)
      admits disjoint quorums — the defect behind 7.1(d);
  (4) the 7.1(d) failure trace;
  (5) leader = min not suspected is monotone under P and converges under
      diamond-P (7.2 / 7.3).

Run: python3 consensus-rounds.py
"""

from itertools import combinations, product

V, PERP = "v", "_"          # "_" plays the role of the bottom symbol


def majority_quorums(n):
    q = (n + 2) // 2         # ceil((n+1)/2)
    return [frozenset(s) for s in combinations(range(n), q)], q


def vote_sets(votes, quorums):
    """All distinct U a process can compute in a round with this vote pattern."""
    return {frozenset(votes[p] for p in q) for q in quorums}


def check_table(n):
    """For every vote pattern and every ordered pair of quorums: what can the
    second process see, given what the first one saw?"""
    quorums, q = majority_quorums(n)
    pairs, bad = set(), []
    for votes in product((V, PERP), repeat=n):
        for qi in quorums:
            ui = frozenset(votes[p] for p in qi)
            for qj in quorums:
                uj = frozenset(votes[p] for p in qj)
                pairs.add((ui, uj))
                if ui == {V} and uj not in ({V}, {V, PERP}):
                    bad.append(("v hides nothing", votes, sorted(qi), sorted(qj)))
                if ui == {PERP} and uj not in ({PERP}, {V, PERP}):
                    bad.append(("bottom hides nothing", votes, sorted(qi), sorted(qj)))
        us = vote_sets(votes, quorums)
        if {V} in us and {PERP} in us:
            bad.append(("v and bottom in one round", votes, us))
    return q, pairs, bad


def trace_d():
    """7.1(d): S-condition + diamond-S, agreement violated across rounds."""
    votes_r = {0: V, 1: V, 2: PERP}            # P3 suspected P1 -> votes bottom
    q1, q3 = {0, 1}, {2}                       # P1 suspects P3,P4,P5; P3 suspects the rest
    U1 = {votes_r[p] for p in q1}
    U3 = {votes_r[p] for p in q3}
    out = [f"round r  : quorums {sorted(q1)} and {sorted(q3)}, disjoint",
           f"round r  : U(P1)={sorted(U1)}, U(P3)={sorted(U3)}",
           "round r  : P1 decides v, P3 keeps its own estimate w"]
    for k in range(1, 5):
        out.append(f"round r+{k}: P3 alone in its wait set, votes bottom, keeps w")
    out += ["round r+5: P3 is coordinator, proposes w, wait set {P3} -> decides w",
            "round r+5: P1 decided v, P3 decides w -> agreement violated"]
    return out


def leader_rule(suspected, n):
    return min(set(range(n)) - suspected)


def trace_leader():
    """Reporters 1,2,3; process 0 crashed at t1. P never suspects a live
    process; diamond-P may, until it stabilises."""
    n = 4
    out = []
    p_sched = [{1: set(), 2: set(), 3: set()},
               {1: set(), 2: set(), 3: set()},
               {1: {0}, 2: {0}, 3: {0}},
               {1: {0}, 2: {0}, 3: {0}}]
    dp_sched = [{1: set(), 2: set(), 3: set()},
                {1: {0, 2}, 2: {0}, 3: {0, 1}},
                {1: {0}, 2: {0}, 3: {0}},
                {1: {0}, 2: {0}, 3: {0}}]
    hist = []
    for t, s in enumerate(p_sched):
        elec = {i: leader_rule(s[i], n) for i in s}
        hist.append(elec)
        out.append(f"P   t{t}: {elec}")
    for a, b in zip(hist, hist[1:]):            # monotone: leader index never falls
        assert all(b[i] >= a[i] for i in a), (a, b)
    assert len(set(hist[-1].values())) == 1 and hist[-1][1] == 1
    hist = []
    for t, s in enumerate(dp_sched):
        elec = {i: leader_rule(s[i], n) for i in s}
        hist.append(elec)
        out.append(f"dP  t{t}: {elec}")
    assert len(set(hist[1].values())) > 1        # disagreement before stabilisation
    assert len(set(hist[-1].values())) == 1      # agreement after it
    return out


if __name__ == "__main__":
    print("=== (1)+(2) majority quorums, exhaustive over all vote patterns ===")
    for n in (3, 4, 5, 6):
        q, pairs, bad = check_table(n)
        shown = sorted((tuple(sorted(a)), tuple(sorted(b))) for a, b in pairs)
        print(f"n={n} theta={q}: realisable (U_i,U_j) pairs = {shown}")
        print(f"n={n}: table violations = {len(bad)}")
        assert not bad, bad

    print("\n=== (3) the 'for S' condition admits disjoint quorums ===")
    votes = {0: V, 1: PERP, 2: PERP, 3: PERP, 4: PERP}
    q0, q1 = frozenset({0}), frozenset({1})
    u0 = frozenset(votes[p] for p in q0)
    u1 = frozenset(votes[p] for p in q1)
    print(f"n=5 votes={list(votes.values())}: |Q(P1)|=1, |Q(P2)|=1, "
          f"disjoint={not (q0 & q1)}, U(P1)={sorted(u0)}, U(P2)={sorted(u1)}")
    assert not (q0 & q1) and u0 == {V} and u1 == {PERP}

    print("\n=== (4) 7.1(d) trace ===")
    for line in trace_d():
        print(line)

    print("\n=== (5) leader = min not suspected ===")
    for line in trace_leader():
        print(line)
    print("\nall assertions passed")
