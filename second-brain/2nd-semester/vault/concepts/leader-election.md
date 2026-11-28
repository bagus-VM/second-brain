---
title: "Leader Election: Turning Suspicion Lists Into a Name"
tags: [concept, dependable-distributed-systems, semester-2, distributed-algorithms]
course: "Dependable Distributed Systems"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[failure-detectors]]", "[[state-machine-replication]]"]
---

## One-line Summary
A failure detector tells you who you suspect; leader election picks one process that is presumed correct, and the strength of the detector decides whether that choice may be wrong and for how long.

## Core Intuition
Most algorithms do not actually want a list of the dead. They want one name: somebody to send the request to, somebody whose order counts, somebody to take over. A suspicion list is almost that, but it has no single value — every process has its own list, the lists differ, and a list can name nobody at all.

Election is the reduction from "set of suspects" to "one process". The cheapest version needs no protocol at all: rank the processes and elect the lowest-ranked one you do not suspect. Under a perfect detector that is enough, because a suspicion is always justified and always permanent — a suspected process really is dead and never comes back under crash-stop, so the elected name only ever moves up the ranking, and every name it passes is a crashed process. Under an eventually perfect detector the same code yields much less: before the detector settles, a correct process can be suspected, the elected name can jump up and back down, and two processes can name different leaders.

That contrast is the point of the concept. The algorithm does not change; only the properties do. Which is another way of saying that leader election is a *system model* question wearing an algorithm's clothes.

## Formal Definition / Statement
**Perfect leader election.** One event, `<Leader, p>`, indicating that `p` is elected. Two properties:

- **Eventual detection.** Either there is no correct process, or some correct process is eventually elected as leader.
- **Accuracy.** If a process is leader, then all previously elected leaders have crashed.

Informally: one process is selected, a `Leader` indication is generated for it, and if and only if it fails, a different process is eventually selected and a new indication is generated. The election need not be fair — a monarchical scheme with a predefined hierarchy satisfies the definition.

**Eventual leader election.** Same interface, weaker properties, for use with eventual detectors:

- **Eventual accuracy.** There is a time after which every correct process trusts some correct process.
- **Eventual agreement.** There is a time after which no two correct processes trust different correct processes as the leader.

Before an unknown stabilisation point, leaders may change arbitrarily and different correct processes may trust different leaders at the same time.

**Implementation from `P` or `⋄P`, crash-stop:**

```text
Suspected_i : set maintained by the detector
leader_i ← ⊥

whenever Suspected_i changes:
    c ← min( P \ Suspected_i )        # lowest-ranked process not suspected
    if c ≠ leader_i:
        leader_i ← c
        trigger <Leader, c>
```

No messages, no voting, no rounds. The identity order is the rank, and the detector output is the entire input.

## Key Properties
- **Accuracy of the detector becomes accuracy of the election.** `P` never suspects a live process, so if `p` is elected, every lower-ranked process is in the suspect set and therefore crashed; suspicion is also permanent under crash-stop, so the minimum never decreases.
- **Completeness of the detector becomes eventual detection.** `P`'s strong completeness means every crashed process is eventually permanently suspected by every correct process, after which every correct process computes the same minimum — which is a correct process.
- **Under `⋄P` the minimum may move backwards**, and it must be allowed to: a falsely suspected leader has to be restorable. A monotone guard would be redundant under `P` and fatal under `⋄P`, where it would pin the system to a leader that has actually crashed.
- **`f` is not a parameter.** Unlike consensus, election does not need a quorum; it needs only that the suspect set is eventually accurate. `P` tolerates any number of crashed processes as long as one survives.
- **The property is about events, not about a stable state.** Nothing requires that two processes never disagree momentarily; accuracy constrains the *sequence* of indications, eventual agreement constrains it only after stabilisation.
- **Cost is zero messages.** The detector already exchanges heartbeats; election is a local computation over its output. This is why passive replication is cheap in the normal case.

## Worked Example
Four processes, `P1…P4`, crash-stop. `P1` crashes one step after the start. The rule `leader = min(P \ suspected)` produces, for the three surviving reporters:

```text
P   t0: {1: 0, 2: 0, 3: 0}      # P1 elected, still alive
P   t1: {1: 0, 2: 0, 3: 0}      # P1 crashed, not yet detected
P   t2: {1: 1, 2: 1, 3: 1}      # detected by everybody -> P2 elected
P   t3: {1: 1, 2: 1, 3: 1}      # stable
```

(simulated in `consensus-rounds.py`; indices are 0-based, so `0` is `P1`). The leader index never decreases — `0, 1, 1, 1` — which is the accuracy argument in one line: the only way to move up is to have suspected everything below.

The same rule with `⋄P`, where `P3` wrongly suspects the correct `P2`:

```text
dP  t0: {1: 0, 2: 0, 3: 0}
dP  t1: {1: 1, 2: 1, 3: 2}      # P3 trusts P3 (index 2), the others trust P2
dP  t2: {1: 1, 2: 1, 3: 1}      # false suspicion withdrawn
dP  t3: {1: 1, 2: 1, 3: 1}
```

Two correct processes trusted different correct leaders at `t1`, and nothing was broken — between the eventual and the perfect definition lies exactly this window. At `t2` the detector stabilised and the names converged without any protocol.

## Common Pitfalls
- Reading accuracy as "there is at most one leader at any instant". It is weaker: it constrains the chain of indications, and it explicitly tolerates an indication for a process that has just crashed but has not been detected yet.
- Assuming fairness. Equal probability of election is nowhere in the definition; a fixed ranking is fine and is what the detector-based construction produces.
- Claiming perfect leader election from `⋄P`. Before stabilisation you cannot distinguish "crashed" from "merely suspected", so you can elect a new leader while the old one is alive and correct.
- Adding a monotone guard (`only elect a higher rank`) to the `⋄P` variant. Under `P` it is redundant; under `⋄P` it makes the system trust a crashed leader forever.
- Believing the elected leader is *proven* correct. It is trusted, not verified — the same hint-oracle logic as the failure detector itself.
- Confusing election with the detector. The detector produces sets; election produces a name; a name is what passive replication and Paxos view changes actually consume.

## Connections
- [[failure-detectors]] — the input: accuracy gives the election its safety, completeness its liveness.
- [[state-machine-replication]] — passive replication is the consumer: one executor, elected, with state shipped to backups.
- [[paxos]] — the `VIEW-CHANGE` timer is election under an unreliable detector, which is why a view change must be safe under a false suspicion.
- [[consensus]] — election is strictly weaker than consensus: no agreement on a value, only on a name, and no quorum needed.
- [[flp-impossibility]] — election from an eventual detector is the same escape pattern: give up prompt decisions, keep safety.
- [[safety-and-liveness-properties]] — accuracy is the safety half, eventual detection the liveness half.
- [[dependable-distributed-systems-lecture-7]] — passive replication, where the necessity of election first appears.

## Open Questions
- The lecture says passive replication "uses a leader-election algorithm" but never specifies one; the two constructions here come from the exercise sheet, not from the slides.
- Whether the course wants the strict global reading of accuracy or the per-process chain reading is not stated; the two differ only for a crash that has not yet been detected.
- No slide discusses what a process should do when it suspects every other process, i.e. when `P \ suspected` is empty. Under `P` that cannot happen while the process itself is alive, but the code path is undefined.
