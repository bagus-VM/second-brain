---
title: "Dependable Distributed Systems — Exercise 8: Paxos Made Live and Byzantine Quorums"
tags: [topic, dependable-distributed-systems, semester-2, exercise, paxos, pbft]
course: "Dependable Distributed Systems"
source_count: 2
status: current
last_updated: 2026-12-04
prerequisites: ["[[dependable-distributed-systems-lecture-7]]", "[[dependable-distributed-systems-lecture-8]]", "[[paxos]]", "[[practical-byzantine-fault-tolerance]]"]
---

## One-line Summary

A reading exercise on what Paxos looks like in production — Chubby, disk corruption, leases,
epochs, testing and real outages — followed by the two quorum calculations that distinguish
crash-tolerant Paxos from PBFT.

## Core Map

```text
Exercise 8 (2026-12-02)
├── 8.1 Chubby: lock service + small files, 5 replicas, master, GFS/Bigtable
├── 8.2 Paxos vocabulary: coordinator/sequence number/accept/ack/commit
├── 8.3 Disk corruption (checksum, GFS marker, non-voting catch-up)
│        + epoch numbers (master continuity as a DB condition)
├── 8.4 Master leases + sequence-number boosting + group membership gaps
├── 8.5 State-machine specification language + runtime checksum verification
├── 8.6 Safety/liveness testing, seeded repeatability, fault-injection hooks
├── 8.7 Production failures: failover storm, 15h rollback, 30min stale snapshot
├── 8.8 Open problems: theory–practice gap, missing tools, too little testing
├── 8.9 Fault arithmetic
│   ├── Paxos 7 servers, permanent: 3 failures
│   ├── Paxos temporary: any number for safety; progress needs 4
│   ├── PBFT n=7: f=2
│   └── batching: throughput up, latency trade-off
└── 8.10 Byzantine quorums
    └── any 2f+1 of 3f+1; pairwise intersection ≥ f+1 → one correct witness
```

## Key Concepts at a Glance

| Page | What the sheet exercises |
|---|---|
| [[paxos]] | The protocol whose production form the paper describes. |
| [[practical-byzantine-fault-tolerance]] | The `3f+1` model and `2f+1` quorums used in 8.9(c) and 8.10. |
| [[byzantine-consensus]] | The consistency requirement behind Byzantine dissemination quorums. |
| [[state-machine-replication]] | Why Chubby replicates a log and applies it to a database. |
| [[failure-detectors]] | The suspicion/timeout side of leader replacement. |
| [[safety-and-liveness-properties]] | The distinction that makes 8.9(b) "any number for safety". |

## Exercise Structure

**8.1–8.2** establish the system and the vocabulary. Chubby is a lock service plus small-file
store, usually five replicas per cell, with one master serving all requests and GFS/Bigtable as
clients. The paper's coordinator is the lecture's leader/proposer, its sequence number is the
ballot/view number, and its accept/acknowledge/commit split is a different slicing of the same
protocol. The important interaction is that promises carry the latest accepted value, which
forces a new coordinator to repeat a decided value.

**8.3–8.4** are the algorithmic extensions: checksums and a GFS marker to detect disk corruption,
non-voting catch-up until one post-rebuild Paxos instance completes, epoch numbers to abort
requests across master turnover, leases for local reads, sequence-number boosting to prevent
master churn, and the under-specified group-membership problem.

**8.5–8.7** are the engineering lessons: a state-machine specification language compiled to C++,
runtime checksum comparison through the replicated log, seeded safety/liveness tests with
fault-injection hooks, and the production failures — worker-thread starvation and a failover
storm, a 15-hour loss from an undocumented rollback, a 30-minute loss from a stale snapshot, an
epoch semantics mismatch, and an OS flush pathology.

**8.8** is the authors' summary: the gap between published algorithms and real systems, the lack
of implementation tools, and the lack of attention to testing.

**8.9** is the arithmetic. Paxos on seven servers needs four for a quorum, so three permanent
failures are tolerable. Temporary crashes are different: safety does not depend on a live
majority, so any number may be down temporarily; progress needs four. PBFT with seven replicas
tolerates `f = 2`. Batching amortizes consensus work over more requests, raising throughput, with
a latency trade-off between batch-fill delay and reduced queueing.

**8.10** constructs Byzantine dissemination quorums without knowing the faulty set: every
`2f+1`-subset of `3f+1` replicas is a quorum. Two such sets intersect in at least `f+1` replicas,
and at most `f` are faulty, so the intersection always contains a correct witness.

## Exam-Relevant Points

1. **Paxos permanent vs temporary failures.** Three of seven may fail permanently with safety and
   liveness; any number may be temporarily down without breaking safety, but only three may be
   down if progress must continue.
2. **PBFT's bound is `f = floor((n−1)/3)`.** For `n = 7`, `f = 2` and the quorum is five.
3. **The quorum intersection proof is one line:** `2(2f+1) − (3f+1) = f+1`, and at most `f`
   faulty replicas means at least one correct replica in the intersection.
4. **Leases trade a timing assumption for read throughput.** They are not part of basic Paxos
   safety; they let the master serve reads locally while no other master can submit values.
5. **Epoch numbers are conditional operations.** They detect loss and re-acquisition of
   mastership and abort stale in-flight requests.
6. **The paper's central engineering lesson is that the algorithm is the small part.** State
   machines, checksums, snapshots, testing and rollout automation dominate the implementation.

## Connections

- [[dependable-distributed-systems-lecture-7]] — Paxos and state-machine replication.
- [[dependable-distributed-systems-lecture-8]] — PBFT and Byzantine consensus.
- [[paxos]] — the protocol being engineered.
- [[practical-byzantine-fault-tolerance]] — the `3f+1` quorum model.
- `study/homework/dependable-distributed-systems/dds-exercise-08-solution.md` — the full answers
  with paper section references.
- `study/homework/dependable-distributed-systems/dds-exercise-08-quorums.py` — the fault-bound
  and quorum-intersection assertions.

## Open Questions

- **The paper is not in `raw/`.** Answers 8.1–8.8 come from the authors' public PDF (Google
  Research copy) and cite section numbers; a local copy would make the reading auditable offline.
- **8.9(b) is worded as "without violating consistency", not "without affecting
  functionality".** The answer separates safety (any number) from liveness (a majority), which is
  the distinction the wording is testing.
- **The paper's performance numbers are for its own five-server deployment.** They are not a
  general PBFT or Paxos benchmark.