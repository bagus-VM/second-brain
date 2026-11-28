---
title: "Paxos: Ordering a Log With Quorums and Two Phases"
tags: [concept, dependable-distributed-systems, semester-2, consensus, replication]
course: "Dependable Distributed Systems"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[consensus]]", "[[state-machine-replication]]", "[[atomic-broadcast]]"]
---

## One-line Summary
Paxos fixes the order of client requests by having a leader attach sequence numbers and a majority accept each one, with a preparation phase that forces every new leader to carry over whatever a majority may already have accepted.

## Core Intuition
Ordering needs one process to say "this is next". That process will be suspected and replaced, and while it is being replaced two leaders can believe they are in charge — because a failure detector only suspects, it does not know. Paxos is built around that uncomfortable fact and never assumes a single leader.

Two mechanisms do the work. First, a **majority quorum**: two majorities always overlap, so no two quorums can commit different values for the same slot without a process accepting twice — and accepting twice for one slot is forbidden. Second, the **prepare phase**: before a new leader may propose anything for a slot, a majority must tell it what it has already accepted, and the new leader must re-propose the value with the highest view. The first mechanism protects values inside a view; the second carries the guarantee across a view change. Together they make safety independent of timing, of leader uniqueness, and of how many crashes and recoveries occur.

The reason this is a *consensus* algorithm rather than an ordering trick: each sequence number is one decision. The log is a sequence of independent consensus instances, and "execute in order" is a local rule that turns them back into a state machine.

## Formal Definition / Statement
`N` servers, each playing all three roles — proposer, acceptor, learner. Links may omit but never corrupt messages. Processes crash and recover; a recovering process restores the state it had written to stable storage. The model is partially synchronous, but the algorithm is **safe in a fully asynchronous system**; partial synchrony is needed only for liveness.

A **quorum** is `⌊N/2⌋ + 1` servers. Two quorums always intersect, since `2(⌊N/2⌋+1) > N` (computed).

```
Normal case (stable leader, no view change):
  leader:      seq ← next free sequence number
               write (seq, v) to stable storage
               send PROPOSAL(seq, v) to all
  acceptor:    on PROPOSAL(seq, v):
                 if nothing accepted yet for seq:
                    write ACCEPT(seq, v) to stable storage
                    send ACCEPT(seq) back
               a slot is accepted at a server once it holds ⌊N/2⌋+1 ACCEPTs,
               the leader's own PROPOSAL counting as an ACCEPT

View change (leader suspected):
  server:      timer expires -> send VIEW-CHANGE(next view V) to all
  server:      on ⌊N/2⌋+1 VIEW-CHANGEs for V -> pick leader deterministically,
               e.g. V mod N
  new leader:  send PREPARE to all            # phase 1
  acceptor:    reply PREPARE-OK with (seq, view, value) of every accepted
               proposal, promise not to accept an earlier view,
               sync to disk before replying
  new leader:  from a majority of replies, re-propose for every reported
               sequence number the value accepted in the highest view;
               give a fresh request only a sequence number nobody reported
```

Each sequence number is one decision; one `PREPARE` covers a whole view, so phase 1 is paid once per leader change, not once per request. The three phases are named differently in each Paxos variant but mean the same thing: phase 1 is *learn about the past*, phase 2 is *disseminate new values*, phase 3 is *confirm*. View, ballot, proposal number and round are the same concept; instance, sequence number, decree and log position are the same concept.

## Key Properties
- **Safety is timing-free.** Two `ACCEPT` majorities in one view intersect; a `PREPARE-OK` majority intersects the majority that accepted a value, so at least one reply carries it. No clock is consulted.
- **Safety holds for any number of crashes and recoveries**, because a recovering acceptor restores what it wrote before replying. This is why the two disk-sync points — leader before `PROPOSAL`, acceptor before `ACCEPT` — are part of the algorithm, not an optimisation.
- **Liveness needs two things**: a successful election and a reachable quorum of `⌊N/2⌋ + 1`. Neither is guaranteed in an asynchronous system.
- **Execution order is a local invariant.** A server that has accepted `i` but not `i−1` waits; it never reorders. Missing requests are fetched from the peers that have them.
- **Tolerated permanent failures**: `N − (⌊N/2⌋+1) = ⌈N/2⌉ − 1`. For `N = 7`, a quorum is `4` and `3` servers may fail (computed).
- **Multiple concurrent leaders cost liveness, not safety.** They may both accept a value for the same sequence number; the algorithm forces it to be the same value.

## Worked Example
Five servers `S1…S5`, quorum `⌊5/2⌋ + 1 = 3`. `S1` is leader in view `v` and receives a client request `X`.

`S1` assigns sequence number `7`, writes it, sends `PROPOSAL(7, X)`. Acceptors `S1, S2, S3` write and reply — three `ACCEPT`s, so `X` is accepted for slot `7`. `S1` crashes before it can order anything else, and the client's next request `Y` is stuck: no leader is executing.

The timer of `S2` expires. `S2, S3, S4` send `VIEW-CHANGE(v+1)` — three, a quorum — and all compute the same new leader, say `S2`. `S2` sends `PREPARE`. The `PREPARE-OK` majority must contain at least one of `{S1, S2, S3}`, because any two majorities of five intersect; here `S2` and `S3` both report "slot 7 = X in view `v`". So `S2` proposes `X` for slot `7` again under view `v+1`, and gives `Y` slot `8`.

Now suppose `S1` had crashed *without* reaching three accepts — only `S1, S2` had written `X`. Then a `PREPARE-OK` majority could be `{S3, S4, S5}`, which reports nothing for slot `7`; the new leader is free to give slot `7` to another value. That is correct: `X` was never accepted by a majority, so nobody was ever told it was ordered. The difference between two accepts and three accepts is the whole safety argument, and `⌊5/2⌋ + 1 = 3` is exactly where the line sits (computed).

## Common Pitfalls
- Mixing up the two numbers. *View/ballot* orders leaders; *sequence number/instance* orders requests. A higher ballot does not mean a later log position.
- Believing phase 1 is needed for every request. It is needed once per view change; a stable leader runs phase 2 only.
- Thinking "a majority accepted it, so it is decided" without the view-change carry-over. Within one view that is enough; across a view change only the `PREPARE` guarantees it.
- Assuming Paxos needs synchrony for safety. It needs it for liveness only — an exam answer that says "Paxos requires a synchronous system" is wrong in the part that matters.
- Assuming the leader is unique. Unreliable failure detection allows several leaders at once; the algorithm is designed for that and the cost is duplicated work, not divergence.
- Forgetting the disk writes. A "Paxos" that keeps accepted proposals only in memory loses safety on recovery, and the crash-recovery model is exactly what the deck assumes.
- Calling the log position a "round". The deck's terminology table exists because five papers use five names for the same two things; know the mapping rather than one vocabulary.

## Connections
- [[consensus]] — each sequence number is one consensus instance; the four properties hold per slot.
- [[state-machine-replication]] — the consumer: Paxos produces the total order that SMA2/SMA3 require.
- [[atomic-broadcast]] — Paxos is a consensus-based atomic broadcast implementation, the fourth family in lecture 5's classification.
- [[leader-election]] — the view-change timer is leader election under an unreliable detector; that is why it is a suspicion-based protocol.
- [[failure-detectors]] — `⋄P` is what a real deployment has, and it explains why leader changes must be safe under false suspicion.
- [[flp-impossibility]] — Paxos is the "weaken termination" escape: always safe, sometimes stuck.
- [[synchronous-vs-asynchronous-models]] — the safety/liveness split of the algorithm is that distinction applied.
- [[dependable-distributed-systems-lecture-7]] — the source overview, including the terminology table across variants.

## Open Questions
- The deck names AVS and PSB without expanding either acronym; the terminology table's phase-3 column is flattened by the PDF extraction, so the confirmation step is only partially recoverable.
- Throughput and latency slides (with and without batching) are figures with no numbers in the extracted text, so Kirsch and Amir's measurements cannot be quoted from this material.
- The deck never states the number of message delays of the normal case; the ordering round is `PROPOSAL` → `ACCEPT` → majority, but the round-trip count is left to the reader.
- Whether this course expects the classic `Paxos Made Simple` two-phase formulation or the PSB variant (with `VIEW-CHANGE` folded into phase 1) is not stated; the lecture presents PSB and mentions the classic mapping in passing.
