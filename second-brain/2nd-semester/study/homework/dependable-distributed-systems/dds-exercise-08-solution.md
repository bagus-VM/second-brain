---
title: "Dependable Distributed Systems — Exercise 8 Solution"
tags: [homework, dependable-distributed-systems, semester-2, exercise, paxos, pbft]
course: "Dependable Distributed Systems"
source_count: 3
status: current
last_updated: 2026-12-04
prerequisites: ["[[paxos]]", "[[practical-byzantine-fault-tolerance]]", "[[byzantine-reliable-broadcast]]"]
---

# Exercise Sheet 8 — Worked Solution

Dated 2026-12-02. Tasks 8.1–8.8 are a reading assignment on Chandra, Griesemer and Redstone,
*Paxos Made Live — An Engineering Perspective* (PODC 2007). The PDF is **not in `raw/`**; the
answers below were read from the authors' public copy at
`https://static.googleusercontent.com/media/research.google.com/en/us/archive/paxos_made_live.pdf`
and every claim carries its section number. Tasks 8.9–8.10 are answered from lectures 7–8 and
checked by `dds-exercise-08-quorums.py`.

---

## 8.1 — The Chubby service (paper §§2–3)

Chubby is Google's fault-tolerant **distributed lock service**, which also stores small files. There
is typically one Chubby instance — a *cell* — per data centre, and systems such as GFS and Bigtable
use it for coordination and metadata.

A typical cell has **five replicas** running the same code on dedicated machines. Every Chubby
object is an entry in a database, and that database is what gets replicated. At any moment one
replica is the **master** and serves all client requests; a client that contacts a non-master gets
the master's address back. If the master fails, a new master is elected and continues from its
local copy of the replicated database, so Chubby state survives the failover.

The first Chubby used a commercial third-party database ("3DB") whose replication mechanism was
not based on a proven algorithm and had a history of replication bugs. The authors replaced it
with their own Paxos-based replicated log and database.

Architecturally (§3), each replica has three layers: a Paxos-based **fault-tolerant replicated
log**, a **fault-tolerant replicated database** (a snapshot plus a replay log of operations), and
Chubby itself. Clients speak a Chubby protocol to one replica; database operations are submitted to
the log, and every replica applies the same sequence of operations to its local database.

## 8.2 — Paxos terminology and interaction (§4.1)

The paper describes the same protocol as the lecture with a different slicing and different names.

| Paper term | Lecture / system-builder equivalent | Meaning |
|---|---|---|
| coordinator | leader / proposer | replica trying to get a value chosen |
| sequence number | ballot / view number | orders coordinators; unique and increasing per replica |
| propose message | PROPOSAL / prepare | phase 1: claim the coordinator role |
| promise message | promise | reply that no higher sequence number has been seen; carries the latest accepted value |
| accept message | ACCEPT / accept request | phase 2: the coordinator broadcasts its selected value |
| acknowledge | accepted | replica confirms it has not promised a newer coordinator |
| commit message | decision / learn | phase 3: tells replicas that a majority acknowledged and consensus is reached |

Two interaction points are worth stating explicitly:

- The paper's phase 1 is not just leader election. The promises carry the most recent value each
  replica has heard, and the coordinator **must** choose the value from the highest sequence number
  among the replies; only if no reply contains a value may it choose a submitted value. This is the
  mechanism that forces a later coordinator to repeat an already-decided value.
- The paper separates **accept** from **commit**, while a system-builder description often treats
  the accept/acknowledge exchange as the decision and folds notification into it. The extra commit
  message is an explicit notification, not a new safety mechanism.

The paper also stresses that multiple coordinators may coexist: Paxos does not require a single
leader, only an ordering of coordinators and the value-restriction rule.

## 8.3 — Algorithmic challenges: disk corruption and epochs (§§5.1, 5.3)

**Disk corruption (§5.1).** A replica that loses its persistent state can *renege* on promises it
made before the loss, which violates a core Paxos assumption. The authors detect two manifestations:
file contents changing (a checksum of each file is stored in the file) and files becoming
inaccessible or the disk appearing empty (a new replica leaves a marker in GFS at start-up; if it
starts again with an empty disk, the marker reveals the corruption).

The repair is to rejoin as a **non-voting member**: the replica catches up but sends no promise or
acknowledgement. It stays non-voting until it observes one complete Paxos instance that started
after its rebuild began. That extra instance guarantees it cannot have reneged on a promise that
matters for the current state. The mechanism also opens the door to relaxing immediate disk
flushes, which the authors considered but did not implement.

**Epoch numbers (§5.3).** A Chubby request must be aborted if the receiving replica loses and/or
re-acquires mastership while handling it. The authors introduce a **global epoch number** with the
semantics that two reads of the epoch at the master return the same value iff that replica was
master continuously between the reads. The epoch is stored as a database entry, and all database
operations are made conditional on it, so a master turnover invalidates in-flight operations.

## 8.4 — Algorithmic challenges: leases and group membership (§§5.2, 5.4)

**Master leases (§5.2).** Reading through Paxos serializes the read with updates and is expensive,
yet a read served from a master's local state can be stale if another master has since been elected.
A lease guarantees that, while the master holds it, no other replica can successfully submit values
to Paxos, so the master's local state is current and reads can be served locally. The master's lease
timeout is shorter than the replicas' timeout to protect against clock drift, and the master
periodically submits a dummy heartbeat value to refresh the lease; in practice masters keep leases
for days.

Leases expose a stability problem: after an intermittent disconnect, an old master can return with
a higher sequence number and displace the new master, and repeated disconnects cause master churn.
The implementation periodically **boosts** its sequence number by running a full Paxos round
(including propose messages), which prevents the cycle in most cases.

**Group membership (§5.4).** Real deployments must change the replica set. Using Paxos for group
membership is straightforward in the basic algorithm, but the exact details become subtle with
Multi-Paxos, disk corruption and catch-up. The authors note that the literature neither spells
these details out nor proves the resulting algorithms correct; they had to fill those gaps
themselves.

## 8.5 — Software engineering: expressing the algorithm and checking it (§§6.1–6.2)

**Expressing the algorithm (§6.1).** The core algorithm is written as **two explicit state
machines** in a small, terse specification language compiled to C++, so each machine fits on one
screen. The compiler also generates transition logging and code-coverage measurement. The payoff
was concrete: a fundamental group-membership change (three states with no rejoin → two states
with repeated in/out transitions) took about one hour to make, plus three days to update the
tests.

**Runtime consistency checking (§6.2).** The code uses assertions and explicit data-structure
verification. The main mechanism is a periodic **checksum request submitted through the replicated
log**: every replica computes a checksum of its local database and compares it with the master's.
Three inconsistency incidents were found — one operator error, one unexplained (possibly random
memory corruption), and one suspected illegal memory access. The response to the last class was a
second checksum database against which every access is checked.

## 8.6 — Software engineering: testing (§6.3)

The system is tested in two modes. **Safety mode** requires consistency but allows operations to
fail or be unavailable; **liveness mode** requires both consistency and progress. Tests begin in
safety mode with random failures, then stop injecting failures, let the system recover, and switch
to liveness mode to check that it does not deadlock.

The fault-tolerant log test simulates a random number of replicas and injects network outages,
message delays, timeouts, crashes and recoveries, file corruption and schedule interleavings. The
schedule is driven by a seeded PRNG, and the log runs single-threaded in the test, so a failing run
can be replayed exactly from its seed with detailed logging. Known protocol bugs were deliberately
left in the code to measure the test's bug yield; after the easy bugs were fixed, the test ran on a
farm of several hundred machines and found bugs that needed weeks of simulated execution.

A second test adds hooks that crash a replica, disconnect it, or make it pretend not to be master.
It found five subtle master-failover bugs in its first two weeks. A filesystem with programmable
fault-injection hooks was built for the same reason.

The section ends with the problem the authors cannot solve systematically: fault tolerance
**masks** bugs and misconfigurations. Their example is five replicas with one replica's name
misspelled: four replicas make progress, the fifth stays in catch-up and looks healthy, but the
system tolerates only one fault instead of two.

## 8.7 — Unexpected failures in production (§7)

The paper reports well over 100 machine-years of production execution. The unexpected failures
are:

- **Worker-thread starvation and a failover storm.** The first release used ten times the original
  number of worker threads. Under load they starved key threads, causing timeouts, rapid master
  failover, mass client migration to the new master, overload there, and further failovers.
- **Rollback with an old snapshot.** The rollback procedure was undocumented, non-intuitive and
  performed without a developer present; an old snapshot was used and **15 hours of data** were
  lost.
- **An upgrade that reused stale files.** A later upgrade failed because files from the failed
  upgrade had not been deleted; the cell ran with a months-old snapshot for a few minutes and lost
  about **30 minutes of data**.
- **A semantics mismatch.** Chubby expected an operation to fail if mastership was lost during it;
  the database could let it succeed if the same replica was re-installed as master. The fix was the
  epoch-number mechanism of §5.3, implemented through MultiOp guards.
- **Replica divergence.** Three database replicas were found to differ, detected by the periodic
  checksum comparison.
- **Upgrade-script failures**, including a missing basic Google program on one cell.
- **An operating-system flush pathology.** On Linux 2.4, flushing a small file could hang for
  seconds when many buffered writes existed elsewhere. The workaround is to write large files in
  small chunks with a flush after each chunk, protecting the latency-critical log writes.

The authors' conclusion is not that the failure count is acceptable, but that upgrade/rollback
paths, operator involvement and masked faults dominate the residual risk. Their response is
heavily tested, automated rollout scripts.

## 8.8 — Open problems (§9)

The authors identify three shortcomings in the field:

1. **A gap between algorithm descriptions and real systems.** Building a real system requires many
   small protocol extensions scattered across the literature; the cumulative result is a
   substantial, unproven protocol.
2. **Missing tools.** The community has not built tools that make implementing these algorithms
   easy.
3. **Insufficient attention to testing**, which the authors consider a key ingredient for
   fault-tolerant systems.

Their comparison is compiler construction: parsers and code generators turned a difficult theory
into routine engineering with a family of tools. Fault-tolerant distributed computing, in their
assessment, has not closed the theory–practice gap with the same vigour.

## 8.9 — Revisiting Paxos and PBFT

**(a) Paxos, 7 servers, permanent failures.** A majority quorum is `⌊7/2⌋ + 1 = 4`. The service
keeps both safety and liveness with at most **3 permanent failures**; a fourth leaves only three
replicas, which cannot form a quorum.

**(b) Paxos, temporary crashes.** There is **no majority bound for safety**. A crash is not a
Byzantine fault: a replica that crashes and recovers keeps its persistent state and cannot vote
for two different values. Any number of replicas, up to all `n`, may be temporarily down without
violating consistency. What is lost when more than `n − quorum` are down is **liveness**: with
`n = 7`, four live replicas are needed to make progress. So the precise answer is "all `n` for
safety; at most 3 down at a time for uninterrupted progress".

**(c) PBFT, `n = 7`.** PBFT requires `n ≥ 3f + 1`, so `f = ⌊(7−1)/3⌋ = 2`. At most **two**
replicas may be faulty at the same time without violating consistency; the quorum size is
`2f + 1 = 5`.

**(d) Aggregation/batching.** Batching puts several client requests into one consensus instance.
The consensus rounds, messages, signatures and disk flushes are amortized over more requests, so
**throughput increases**. Latency has two opposing effects: a request may wait for a batch to
fill, which adds delay, but under load the reduced per-request protocol and queueing overhead can
reduce waiting time. The fault-tolerance bounds are unchanged; batching changes efficiency, not
quorum arithmetic. The paper's own measurements show the same effect (§8: tests with more than
one worker show batching, and throughput rises from 91 ops/s with one worker to 640 ops/s with
20).

## 8.10 — Constructing Byzantine dissemination quorums

Use **uniform quorums of size `2f + 1`** in a system with `n = 3f + 1` replicas, i.e. every set of
`2f + 1` replicas is a quorum. No knowledge of which replicas are faulty is needed, because the
property holds for *every* pair of quorums:

```
|Q1 ∩ Q2| = |Q1| + |Q2| − |Q1 ∪ Q2|
           ≥ 2(2f + 1) − (3f + 1) = f + 1.
```

At most `f` replicas are faulty, so an intersection of size at least `f + 1` cannot consist only of
faulty replicas: it contains **at least one non-faulty replica**. Two quorums therefore always
share a correct witness, which is exactly the Byzantine dissemination requirement.

For `n = 7`, `f = 2`, every 5-set is a quorum. Two 5-sets in a 7-element universe intersect in at
least 3 elements, and at most 2 are faulty, so at least one member of the intersection is correct.
The script enumerates all 21 quorums and all 441 pairs and asserts the property; it also checks
`n = 4, 7, 10, 13, 16` for `f = 1…5`.