---
title: "Dependable Distributed Systems — Lecture 6 Overview (FLP Impossibility and Failure Detectors)"
tags: [topic, dependable-distributed-systems, semester-2, distributed-algorithms]
course: "Dependable Distributed Systems"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[dependable-distributed-systems-lecture-5]]", "[[consensus]]", "[[synchronous-vs-asynchronous-models]]"]
---

## One-line Summary
The lecture proves that deterministic consensus is impossible in an asynchronous crash-prone system (FLP), then shows what failure detectors buy: a hierarchy graded by accuracy and completeness whose weakest class still makes consensus solvable.

## Core Map

```
Lecture 6 — Broadcast-related problems: Consensus and failure detectors, 2026-11-15
│
├── 1 FLP impossibility (slides 4–14)
│   ├── Fischer, Lynch, Paterson, J. ACM 32(2):374–382, 1985
│   ├── async model + one process may crash -> no deterministic solution
│   ├── why: a crashed process cannot be told from a slow one
│   ├── univalent (0-/1-valent) vs bivalent configurations
│   ├── L1: sequences of steps on disjoint node sets commute
│   ├── L2: a bivalent initial configuration must exist (all-0 ... all-1 chain)
│   ├── L3: some bivalent C has a Q' of univalent states; step e then reaches
│   │   0-valent D0 and 1-valent D1 -> one node's local decision is load-bearing
│   └── circumventions: weaken agreement / weaken termination (Paxos, PBFT)
│       / probabilistic termination (Ben-Or, ABBA) / change the system model
│       └── [[flp-impossibility]]
│
├── 2 Failure detection (slides 15–24)
│   ├── without distribution: self-checking routines, guardians, watchdogs
│   ├── ping/ICMP; FDs are oracles giving hints, not proofs
│   ├── heartbeat (spontaneous "I'm alive") vs probe (request/reply)
│   ├── strong accuracy (safety) + strong completeness (liveness) -> perfect FD
│   ├── needs synchronous perfect channels; unbounded omissions and asynchrony
│   │   cannot be repaired -> no perfect FD in asynchronous systems
│   └── relaxations: weak, then eventual accuracy and completeness
│       └── [[failure-detectors]]
│
└── 3 Chandra&Toueg hierarchy and consensus (slides 25–34)
    ├── table: P, S, ⋄P, ⋄S over Q, W, ⋄Q, ⋄W; ⋄ = "eventually"
    ├── ⋄W solves consensus (Chandra, Hadzilacos, Toueg) but is not
    │   implementable in the pure asynchronous model
    ├── ⋄P under partial synchrony (unknown GST) also implements ⋄W and ⋄S
    └── consensus with ⋄S: Mostefaoui & Raynal 99, f = ⌊(n − 1)/2⌋
        └── [[dependable-distributed-systems-exercise-6]]
```

## Key Concepts at a Glance

| Page | One-line idea |
|------|---------------|
| [[flp-impossibility]] | Deterministic consensus cannot combine safety and guaranteed termination in an asynchronous crash-prone system. |
| [[failure-detectors]] | Detectors are graded by accuracy and completeness; ⋄W is the weakest class that still solves consensus. |
| [[consensus]] | The four properties the detectors are meant to make achievable again. |
| [[safety-and-liveness-properties]] | Accuracy maps to safety, completeness and termination to liveness. |
| [[synchronous-vs-asynchronous-models]] | A delay bound turns silence into evidence; partial synchrony defers that bound to an unknown GST. |
| [[reliable-broadcast-and-echo-algorithm]] | The O(N²) message pattern that exercise 6.4 tries to shrink using a failure detector. |

## Lecture Structure

**FLP impossibility (slides 4–14).** The lecture states the result up front — consensus cannot be solved deterministically in asynchronous systems if a process can fail — and explains it by the crash-versus-slow ambiguity. It then defines univalent (0-valent/1-valent) and bivalent configurations, Lemma 1 on commuting step sequences over disjoint node sets, Lemma 2 on the existence of a bivalent initial configuration via the all-0 to all-1 chain, and the main argument leading to Lemma 3: there is a bivalent state C and a step e such that e reaches both a 0-valent state D0 and a 1-valent state D1. Lemma 1 forces e and e′ to share a node, so one node's local decision is load-bearing and its crash makes a decision impossible. The slides mark the proof as not exam-relevant and the result as exam-relevant. The closing slide gives four ways out: weaken agreement (exclude faulty or slow nodes), weaken termination (partially correct algorithms such as Paxos and PBFT), allow probabilistic termination (Ben-Or, ABBA), or change the system model (synchronous, partially synchronous, asynchronous plus unreliable failure detectors).

**Failure detection (slides 15–24).** Detection inside one machine can be reliable — self-checking routines, guardian components, watchdogs — though temporal problems may still affect accuracy. Distributed detection has only suspicions available: ping (ICMP echo-request/echo-reply), realised as heartbeats that the observed component sends spontaneously or as probes that it answers. The lecture defines strong accuracy (safety: no correct process is ever considered failed) and strong completeness (liveness: a failure must eventually be detected by every correct process), shows that both hold only with synchronous perfect channels, separates fixable channel imperfection (bounded omissions, repaired by redundancy) from unfixable imperfection (unbounded omissions, asynchrony), and concludes that perfect failure detection cannot be implemented in asynchronous systems.

**Chandra&Toueg hierarchy and consensus (slides 25–34).** Relaxing the two properties gives weak accuracy, weak completeness and — because even weak accuracy is impossible asynchronously — their eventual versions, arranged in the lecture's table. ⋄W (eventual weak accuracy plus weak completeness) is the weakest detector, and consensus is solvable in an asynchronous system equipped with it, as proved by Chandra, Hadzilacos and Toueg; the slide warns that such a detector is not implementable in the pure asynchronous model. Under partial synchrony ⋄P is implementable and also provides ⋄W and ⋄S. The lecture closes with consensus under ⋄S: the four consensus properties, and Mostefaoui & Raynal 99 with threshold f = ⌊(n − 1)/2⌋.

## Exam-Relevant Points

- Learn the FLP result with its two assumptions (asynchronous model, at least one crash); the slides explicitly exclude the proof from the exam while keeping the result.
- Define univalent (0-valent/1-valent) and bivalent, and state that every state in which a correct process has decided must be univalent.
- Keep the three lemmas straight: disjoint step sequences commute; a bivalent initial configuration must exist; some bivalent C has a Q′ of univalent states, forcing e to reach both valences.
- The conclusion's mapping is examinable as structure: C0 → e → D0 (0-valent), C1 → e → D1 (1-valent), C1 = e′(C0), with Lemma 1 ruling out e and e′ on different nodes.
- Know the four circumventions of FLP and one example protocol for each.
- Strong accuracy is a safety property and strong completeness a liveness property; a perfect detector needs synchronous perfect channels, so perfect failure detection is impossible asynchronously.
- Reproduce the Chandra&Toueg table: P, S, ⋄P, ⋄S over Q, W, ⋄Q, ⋄W; ⋄ means "eventually".
- ⋄W is the weakest detector that still solves consensus, and it is a change of system model — not implementable in the pure asynchronous model.
- With crash faults strong completeness is trivially obtainable from weak completeness, so ⋄S is basically equivalent to ⋄W; under partial synchrony ⋄P is implementable and also implements ⋄W and ⋄S.
- Consensus under ⋄S: Termination, Agreement, Validity, Integrity, with Mostefaoui & Raynal 99 and f = ⌊(n − 1)/2⌋.

## Connections

- [[dependable-distributed-systems-lecture-5]] — defines consensus and atomic broadcast, the problem FLP and the detectors are about.
- [[dependable-distributed-systems-exercise-6]] — the sheet that applies the hierarchy, the crash-versus-slow question and the rbcast reduction.
- [[flp-impossibility]] and [[failure-detectors]] — the two concept pages for this lecture.
- [[consensus]] — the properties that ⋄S makes achievable again.
- [[synchronous-vs-asynchronous-models]] and [[failure-models]] — the timing and fault assumptions every impossibility and detector class here is relative to.
- [[safety-and-liveness-properties]] — the accuracy/completeness split is a safety/liveness split.

## Open Questions

- Slides 30 and 33 (the ⋄P implementation and the ⋄S consensus algorithm) are figures; the extracted text gives no pseudocode, so the algorithms are only named.
- The lecture outline lists a "Use-Cases" topic for failure detectors that the extracted slides do not cover beyond ping and heartbeat.
- The "FLP in real life" slide names Paxos, PBFT, Ben-Or and ABBA without describing them, so their relation to the four circumventions is asserted, not shown.
