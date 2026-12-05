---
title: "Practical Byzantine Fault Tolerance"
tags: [concept, dependable-distributed-systems, semester-2, byzantine-faults, pbft, consensus]
course: "Dependable Distributed Systems"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[byzantine-reliable-broadcast]]", "[[paxos]]", "[[state-machine-replication]]"]
---

## One-line Summary

PBFT is a state-machine-replication protocol that stays safe with up to `f` Byzantine replicas
when `|R| = 3f+1`, using three all-to-all phases — pre-prepare, prepare and commit — and `2f+1`
quorum certificates to make one value per sequence number survive view changes.

## Core Intuition

Crash-tolerant Paxos assumes a replica either follows the protocol or stops. A Byzantine replica
can lie, equivocate and send different messages to different peers. PBFT's answer is to replace
trust in a leader with **certificates**: sets of signed messages large enough that any two sets
share a correct replica, and that correct replica cannot have signed contradictory statements.

The magic number is `3f+1`. With `f` Byzantine replicas, a `2f+1` quorum contains at least `f+1`
correct replicas, and two quorums intersect in at least `f+1` replicas — so their intersection
contains at least one correct replica. That single correct witness is what prevents two different
values from both being accepted.

The protocol has two jobs. Within a view, pre-prepare and prepare ensure that only one value can
be associated with a sequence number, even if the leader is faulty. Across views, prepare and
commit ensure that a value that may have been decided is carried into the next view. The deck's
own analogy is that pre-prepare plus prepare corresponds to a Paxos propose, and commit
corresponds to a Paxos accept.

## Formal Definition / Statement

System model: `R` replicas, `|R| = 3f+1`, at most `f` Byzantine, reliable asynchronous channels
for safety, and additional timing assumptions for liveness. Every message is signed, and every
replica can verify every signature.

Normal-case phases for request `m`, view `v`, sequence number `n`, digest `D(m)`:

1. **Pre-prepare.** Leader sends `⟨PrePrepare(v,n,D(m))⟩_σ, m`. A replica accepts if the signature
   and hash are valid, it is in view `v`, and it has not accepted another pre-prepare for
   `(v,n)`.
2. **Prepare.** A replica that accepted the pre-prepare broadcasts `Prepare(v,n,D(m))_σ`. It
   accepts prepares with valid signatures in its current view.
3. **Commit.** Once `prepared(m,v,n,i)` holds, replica `i` broadcasts `Commit(v,n,D(m))_σ`.
4. **Reply.** Once `committed-local(m,v,n,i)` holds, the replica executes `m` and sends the result
   to the client. The client waits for `f+1` identical replies.

The predicates are:

```
prepared(m,v,n,i)      = request m with n, a matching pre-prepare,
                         and 2f prepares from other replicas with the same (v,n,D(m))
committed(m,v,n)       = prepared(m,v,n,i) for f+1 correct replicas i
committed-local(m,v,n,i) = prepared(m,v,n,i) and 2f+1 accepted commits at i
```

The key invariant is `committed-local(m,v,n,i) ⇒ committed(m,v,n)`: the `2f+1` commit senders
contain at least `f+1` correct replicas, and those replicas are prepared.

## Key Properties

- **Safety is asynchronous.** No timing assumption is needed to prevent two different values
  from being committed for the same sequence number.
- **Liveness needs timing.** A faulty leader is detected by a timeout, and view change requires
  `f+1` correct suspecters.
- **One value per `(view, sequence number)`.** `prepared` implies at least `f+1` correct
  supporters, and two such sets intersect in a correct replica that signs only one value.
- **Clients do not trust one reply.** `f+1` identical replies guarantee that at least one correct
  replica executed the request.
- **Checkpoints bound storage.** `2f+1` matching `Checkpoint(n,d)` messages make a checkpoint
  stable, after which older protocol messages can be discarded.
- **View change is leader-determined by formula, not by election.** The leader of view `v` is
  `v mod |R|`; a faulty node cannot choose itself.
- **The protocol is signature-heavy.** The deck lists MACs, tentative execution, read-only
  operations and reply compression as optimizations.

## Worked Example

Let `f = 1`, so `|R| = 4` and quorums have `2f+1 = 3` members. Replica 0 is the leader of view 0
and sends a pre-prepare for request `m` with sequence number 10. Replicas 1 and 2 accept it and
broadcast prepares. Replica 3 is Byzantine and sends nothing.

Replica 1 now has the request, the pre-prepare and prepares from itself and replica 2: that is
`2f = 2` prepares from other nodes, so `prepared(m,0,10,1)` holds. Replica 2 reaches the same
state. Both broadcast commits. Replica 1 accepts commits from replicas 1 and 2, and also from
replica 0 if it is correct — three commits, so `committed-local` holds and it executes `m`.

If the leader instead sends one pre-prepare to replicas 1 and 2 and a different one to replica 3,
the matching rule blocks it: no replica accepts two pre-prepares for `(0,10)`, and a prepared
certificate for one digest cannot be assembled for the other. If the leader stops entirely, a
timeout triggers view 1; `f+1 = 2` correct replicas must suspect it, and the new leader collects
view-change certificates to reconstruct the request set, inserting a null digest for any sequence
number with no prepared certificate.

## Common Pitfalls

- **Using `2f+1` out of `2f+1`.** The replica count must be `3f+1`; with fewer replicas the two
  quorum intersections need not contain a correct node.
- **Confusing `prepared` with `committed`.** Prepared is a within-view uniqueness certificate;
  committed is the cross-view survival condition. Executing on prepared alone is unsafe.
- **Counting messages instead of distinct senders.** Byzantine replicas can send many copies; the
  thresholds count distinct replicas.
- **Assuming a correct leader is required for safety.** PBFT's normal case is safe with a faulty
  leader; the leader only affects progress and which value is proposed.
- **Forgetting the client threshold.** One reply is not enough, because it may come from a faulty
  replica.
- **Treating view change as a simple leader election.** The new leader must rebuild `O` from
  view-change certificates; the null-request fill is part of the safety argument.

## Connections

- [[byzantine-reliable-broadcast]] — the echo/ready thresholds that establish the `3f+1` model.
- [[paxos]] — the crash-tolerant protocol PBFT generalizes.
- [[byzantine-consensus]] — the validity and agreement requirements under Byzantine proposers.
- [[state-machine-replication]] — the reason a unique order of requests is needed.
- [[safety-and-liveness-properties]] — the asynchronous safety / timed liveness split.
- [[dependable-distributed-systems-lecture-8]] — the lecture derivation, including checkpoints
  and view change.
- [[dependable-distributed-systems-exercise-8]] — the quorum arithmetic and the production
  Paxos reading.

## Open Questions

- **The lecture does not prove liveness.** It states that timing is needed and describes the
  timeout/view-change mechanism, but the detailed liveness argument is not in the slides.
- **The `O`-set reconstruction is described operationally, not proved.** Why the highest-view
  prepared certificate is sufficient is left to the PBFT paper.
- **The deck names Q/U, HQ, Zyzzyva, A2M and Aardvark without their protocols.** Only Q/U's
  `5f+1` bound is stated.
- **Checkpoint cadence is an example, not a rule.** "Every 100 requests" is illustrative; the
  trade-off between checkpoint cost and recovery cost is not quantified.