---
title: "Dependable Distributed Systems — Exercise 7: Consensus with Failure Detectors, Leader Election, Paxos"
tags: [topic, dependable-distributed-systems, semester-2, exercise, consensus]
course: "Dependable Distributed Systems"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[dependable-distributed-systems-lecture-7]]", "[[failure-detectors]]", "[[consensus]]"]
---

## One-line Summary
Four tasks: pick apart one round of the ⋄S consensus algorithm and prove it correct for `S`, for `⋄S`, and wrong when the two conditions are crossed; then build leader election from `P`, weaken it to eventual leader election from `⋄P`, and finish with Paxos quorum arithmetic and the normal-case sequence.

## Core Map

```
Exercise 7 (sheet 2026-11-25)
│
├── 7.1 Consensus with failure detectors            lecture 6, slide "Solving
│   ├── algorithm: rotating coordinator, PROPOSE / VOTE / DECIDE,
│   │   quorum from the non-suspected set          consensus with ⋄S"
│   ├── (a) line (10) yields {v}, {⊥} or {v,⊥}: which of the three can
│   │       another process obtain in the same round?
│   ├── (b) proof for the S condition (quorum = everything not suspected)
│   ├── (c) proof for the ⋄S condition (majority of the non-suspected)
│   └── (d) S condition + ⋄S kills agreement
│       └── [[consensus]], [[failure-detectors]], [[flp-impossibility]]
│
├── 7.2 Leader election from a perfect detector P   lecture 7, passive
│   ├── interface: <Leader, p>                      replication slide —
│   ├── properties: eventual detection, accuracy    "uses leader-election
│   ├── crash-stop, P is accurate and complete      algorithm"
│   └── the answer: leader = min(P \ suspected)     (slide 13)
│       └── [[leader-election]]
│
├── 7.3 Eventual leader election from ⋄P            same slide, weaker model
│   ├── properties: eventual accuracy + eventual agreement
│   ├── same four-line rule, detector swapped
│   └── why 7.2's accuracy is not implementable here
│       └── [[failure-detectors]]
│
└── 7.4 Paxos                                      lecture 7, slides 23–28
    ├── (a) 7 servers: how many may fail permanently?
    └── (b) the normal-case sequence
        └── [[paxos]], [[state-machine-replication]]
```

## Key Concepts at a Glance

| Page | What the task exercises |
|------|-------------------------|
| [[consensus]] | 7.1 is a consensus algorithm; the four properties are the proof obligations. |
| [[failure-detectors]] | `S` versus `⋄S` is the whole of 7.1(b)–(d); `P` versus `⋄P` is the whole of 7.2–7.3. |
| [[flp-impossibility]] | Why the algorithm needs a detector at all, and why only liveness is bought with it. |
| [[leader-election]] | 7.2 and 7.3 are the two constructions, side by side. |
| [[paxos]] | 7.4(a) is its quorum arithmetic, 7.4(b) its normal case. |
| [[state-machine-replication]] | The reason Paxos exists in this course: it orders the requests the replicas execute. |
| [[safety-and-liveness-properties]] | Every proof in 7.1 splits into a safety half (no timing) and a liveness half (stabilisation). |

## Exercise Structure

**7.1 — Consensus with failure detectors.** The sheet points at lecture 6's slide "Solving consensus with ⋄S", which credits Mostéfaoui and Raynal (DISC 1999) and is a *figure* in the ingested extraction — no pseudocode survived the PDF text. The algorithm is therefore reconstructed from the paper: rounds with a rotating coordinator `(r mod n) + 1`, the coordinator broadcasting its estimate, each process voting either that estimate or `⊥` (meaning "I did not get a value from the coordinator, or I suspect it"), a wait for a quorum drawn from the non-suspected set, and a decision only when the collected set is a *pure* value.

- **(a)** asks for the informal mechanism plus the local case analysis the sheet hints at: line (10) computes a *set* of votes, so the three outcomes are `{v}`, `{⊥}` and `{v,⊥}`, and the question is which of the three a second process can reach in the same round. The answer is quorum intersection plus the fact that a process votes once: `{v}` and `{⊥}` are mutually exclusive across processes in one round, while `{v,⊥}` is compatible with both. The consequence the sheet is steering towards — a decision is never invisible to a process that completes the round — is what (b) and (c) then use.
- **(b)** with `S`: weak accuracy supplies one correct process that nobody ever suspects, so it sits inside *every* quorum and its single vote decides what the whole round looks like. That is why this variant needs no majority and tolerates `f ≤ n−1`.
- **(c)** with `⋄S`: same lemmas, but the quorum must now be a majority of the non-suspected, because no process is permanently in every quorum. Safety is unchanged and still needs no timing; termination waits for the stabilisation time and a round coordinated by the never-suspected process.
- **(d)** is the trap: keep the `S` condition ("wait for everything you do not suspect") but use `⋄S`. Quorums can then be disjoint, a process can round off with `{⊥}` without ever seeing the decided value, keeps its stale estimate, and imposes it in a later round it coordinates. Agreement fails; the majority quorum of (c) is what prevents it.

**7.2 — Leader election from `P`.** The sheet defines the interface (one indication, `<Leader, p>`) and two properties: eventual detection — either no correct process exists, or some correct process is eventually elected — and accuracy — every previously elected leader has crashed. It also says explicitly that the election need not be fair, so a monarchical ranking is allowed, which is the hint: rank by identity and elect the lowest-ranked process you do not suspect. Crash-stop is what makes the rank argument work, because a suspected process never comes back to undercut the ordering.

**7.3 — Eventual leader election from `⋄P`.** The sheet states up front that 7.2's properties cannot be implemented with eventual detectors, and defines the weaker pair instead: *eventual accuracy* — after some time every correct process trusts some correct process — and *eventual agreement* — after some time no two correct processes trust different correct processes. It allows arbitrary leader churn and disagreement before an unknown stabilisation point. The answer is the 7.2 rule unchanged, with `⋄P` swapped in; the properties now hold only after stabilisation, and the monotone behaviour that `P` gave for free has to be given up (a falsely suspected leader must be restorable). This is the direct link back to Paxos: `⋄P`-based leader election is what a real system has, and it is why Paxos leadership is a *suspicion*, not a fact.

**7.4 — Paxos.** (a) is a one-line quorum computation: `N = 7` needs `⌊7/2⌋ + 1 = 4`, so 3 servers may fail permanently. (b) asks for the normal-case sequence with no view change: leader assigns the next sequence number, syncs to disk, sends `PROPOSAL`; servers sync and `ACCEPT`; `⌊N/2⌋ + 1` accepts settle the slot; execution follows sequence-number order; the client gets a reply. The trap is forgetting the two disk-sync points, which are the only reason a recovering server can answer the next `PREPARE` truthfully.

Worked answers, the reconstruction of the 7.1 algorithm, and the enumeration script that checks the round table are in [[dds-exercise-07-solution]].

## Exam-Relevant Points

- For 7.1, name the mechanism before the proof: rotating coordinator, one vote per process per round, quorum from the non-suspected set, decision only on a pure value.
- `{v}` and `{⊥}` cannot coexist in one round, because both quorums are majorities and the intersection element voted once. This one sentence answers 7.1(a) and carries 7.1(b)–(c).
- Agreement proofs never use timing. If a proof step needs "eventually no false suspicions", it belongs in the termination argument, and putting it in the safety argument is the standard way to lose marks.
- The `S` condition works because weak accuracy guarantees one process in *every* quorum; the `⋄S` condition works because majorities always intersect. Confusing the two is exactly what 7.1(d) tests.
- Leader election from `P`: "suspected implies crashed" plus an identity order gives "no live process is skipped". Two properties, two directions — accuracy is safety, detection is liveness.
- `⋄P` gives you the same code and weaker properties. If an answer claims 7.2's accuracy under `⋄P`, it is wrong, and the reason is one sentence: before stabilisation you cannot tell crashed from merely suspected.
- Paxos quorum arithmetic is `f ≤ ⌈N/2⌉ − 1`; for 7 servers, 3. Do not answer "3" without the `⌊N/2⌋ + 1` derivation.
- The normal case has exactly one ordering round (`PROPOSAL` → `ACCEPT` → majority) and two disk writes; everything else in the deck is failure handling.

## Connections

- [[dependable-distributed-systems-lecture-7]] — the Paxos half of this sheet; 7.2 and 7.3 point at the passive-replication slide.
- [[dependable-distributed-systems-lecture-6]] — supplies the ⋄S algorithm 7.1 dissects, and the detector hierarchy 7.2/7.3 walk down.
- [[dependable-distributed-systems-exercise-6]] — the previous sheet's consensus tasks, whose failure-detector comparisons this one turns into proofs.
- [[consensus]] and [[failure-detectors]] — the two abstractions every task is phrased in.
- [[flp-impossibility]] — the reason 7.1's algorithm carries a detector instead of solving consensus outright.
- [[leader-election]] and [[paxos]] — the concept pages the sheet's 7.2/7.3 and 7.4 feed.
- [[safety-and-liveness-properties]] — the split that keeps the proofs honest.

## Open Questions

- The sheet dates itself 2026-11-25 but does not say which class discusses it; lecture 7 is dated 2026-11-22 and the course runs lectures Monday, exercises Wednesday.
- 7.1 gives no pseudocode at all — not even the line numbering beyond "line (10)". The reconstruction in the solution note uses the published Figure 1; whether the lecture slide orders the steps identically cannot be checked from the extraction.
- 7.2 does not say whether "previously elected leaders" means the local election history of one process or the global sequence of indications. The two readings differ for a crash that has not yet been detected.
- 7.4 stops at the normal case, so view change, `PREPARE` and the recovery path — five slides of lecture 7 — are not exercised by this sheet.
