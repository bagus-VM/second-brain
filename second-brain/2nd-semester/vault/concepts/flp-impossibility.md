---
title: "FLP Impossibility"
tags: [concept, dependable-distributed-systems, semester-2, distributed-algorithms]
course: "Dependable Distributed Systems"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[consensus]]", "[[synchronous-vs-asynchronous-models]]", "[[failure-models]]"]
---

## One-line Summary
Fischer, Lynch and Paterson proved that no deterministic algorithm can solve consensus in an asynchronous system where even one process may crash.

## Core Intuition
In a purely asynchronous system nothing bounds how long a message or a computation step may take, so a process that has not been heard from is indistinguishable from a process that has crashed. Any algorithm must resolve that ambiguity: wait for the silent process and risk waiting forever when it really crashed (losing termination), or decide without it and risk deciding a value the silent-but-alive process decides differently (losing agreement). FLP shows the second horn cannot be avoided by clever engineering: the system often sits in a configuration where the outcome is not yet fixed, and it can be kept there forever. The impossibility is about determinism and asynchrony, not about unreliable links — the channels may be perfectly reliable.

## Formal Definition / Statement
Source: Michael J. Fischer, Nancy A. Lynch and Mike Paterson, "Impossibility of Distributed Consensus with One Faulty Process", *Journal of the ACM* 32(2):374–382, 1985.

Result: consensus cannot be solved deterministically in asynchronous systems if a process can fail. The theorem assumes (i) an asynchronous system model and (ii) that at least one node may fail by crashing.

Configuration terminology as stated on the slides:

- A configuration V (= global state) is **univalent** if all possible executions starting in V result in the same decision; it is then 0-valent or 1-valent according to that decision.
- Each state V in which a correct process has made a decision must be univalent.
- Otherwise, if both decisions are possible, V is **bivalent**.

The slides state that the proof is not relevant for the exam, but the FLP result is.

## Key Properties
- **Lemma 1 (commuting steps).** If two sequences of steps s1 and s2 can both be executed in state V and run on disjoint sets of nodes, their order is irrelevant: both orders reach the same state.
- **Lemma 2 (bivalent initial configuration).** If at least one process may crash, some initial configuration must be bivalent. Proof idea: build a list of initial states in which each entry differs from the next only in the local initial state of one process. The first entry is "all 0" (0-valent), the last "all 1" (1-valent). A 0-valent entry cannot be adjacent to a 1-valent one, because the two differ only in one process's local state and the system must still decide even if that single process failed initially; so some entry on the list is bivalent.
- **The main argument.** Fix a bivalent state C, an arbitrary step e applicable in C on process Pp, the set Q of states reachable from C without applying e, and Q′ = e(Q). If every bivalent C had a step e whose Q′ still contained a bivalent state, one could construct an infinite sequence of steps in which the algorithm never terminates, contradicting correctness.
- **Lemma 3.** There must exist a bivalent state C for which Q′ contains only univalent states — and Q′ must contain both valences: C is bivalent, so reachable 0-valent and 1-valent states E0 and E1 exist, and either they lie in Q (their e-successors keep the valence) or they were reached through e (a predecessor in Q carries it).
- **Conclusion of the sketch.** Step e can therefore lead to a 0-valent and a 1-valent state: neighbour states C0, C1 in Q with D0 = e(C0) 0-valent and D1 = e(C1) 1-valent, WLOG C1 = e′(C0). Were e and e′ on different nodes, Lemma 1 would force D1 = e′(D0) — a 1-valent state as a successor of a 0-valent state, which is impossible. So e and e′ must act on the same node Pp: one node's local decision is load-bearing, and if Pp crashes in C0, no decision is possible.

## Worked Example
Two processes A and B run any deterministic consensus algorithm asynchronously. A proposes 0, B proposes 1, and B stalls. A cannot tell a stalled B from a crashed B. If A decides after a bounded number of its own steps without hearing from B, it decides 0; but B may resume and decide 1, breaking agreement. If A never decides without B, A never decides when B has truly crashed, breaking termination. FLP turns this dilemma into a construction: for any deterministic algorithm there is an execution in which the system stays bivalent forever and therefore never terminates.

## Common Pitfalls
- FLP does not say consensus is impossible in practice. It rules out deterministic algorithms in the pure asynchronous model; Paxos and PBFT weaken only termination and keep agreement.
- "Asynchronous" is not "unreliable". FLP holds even with lossless channels; the impossibility comes from unbounded timing, not message loss.
- Bivalent does not mean the votes are split evenly; it means the decision is not yet determined across all executions from that configuration.
- The decided-state rule is easy to misstate: every state in which a correct process has decided must be univalent, not merely the states on one execution path.
- The "one faulty process" of the title is a crash fault, possibly an initially failed process; the theorem says nothing about Byzantine faults.

## Connections
- [[consensus]] — FLP constrains exactly the problem defined there: termination, agreement, validity and integrity cannot all hold under these assumptions.
- [[synchronous-vs-asynchronous-models]] — the impossibility holds only for the asynchronous model; a timing assumption, even one starting only at a GST, removes it.
- [[failure-detectors]] — supplying an unreliable failure detector is one of the four escapes, and it changes the system model rather than the algorithm.
- [[safety-and-liveness-properties]] — read FLP as a safety/liveness trade-off: agreement is kept, guaranteed termination is what goes.
- [[failure-models]] — "at least one node may fail by crashing" is the fault model the theorem needs.
- [[dependable-distributed-systems-lecture-6]] — the lecture presenting the result and its proof sketch.
- [[dependable-distributed-systems-exercise-6]] — tasks 6.1 and 6.3 probe the crash-versus-slow ambiguity directly.

## Open Questions
- The slides give the proof only as a sketch; the full construction of the indefinitely bivalent execution is not expanded in the ingested material.
- The slides mark the proof as not exam-relevant without saying how much of the terminology (univalent/bivalent, the three lemmas) the exam expects.
- The four circumvention strategies are named with examples (Paxos, PBFT, Ben-Or, ABBA) but their algorithms are not described here.
