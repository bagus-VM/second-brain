---
title: "State Machine Replication: Same Start, Same Order, Same State"
tags: [concept, dependable-distributed-systems, semester-2, replication]
course: "Dependable Distributed Systems"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[redundancy-forms]]", "[[atomic-broadcast]]"]
---

## One-line Summary
If every replica starts in the same state and executes the same commands in the same order, every replica ends in the same state — so instead of replicating state, you replicate the order of commands.

## Core Intuition
A server is a function: initial state plus a sequence of commands gives a state and a sequence of outputs. That function is the whole reason replication is tractable. You do not have to keep copies of the state in sync, compare them, repair them, or decide which copy is right — you only have to guarantee that the copies never see *different* command sequences. The state then takes care of itself.

This is the difference between copying an answer and copying the working. Copying the answer means comparing two states after every step and having a rule for disagreement. Copying the working means agreeing once on the input order and letting deterministic code produce the answer identically everywhere. The first needs a consistency protocol for state; the second needs an ordering protocol for commands, and ordering is a solved problem — it is [[atomic-broadcast]].

The load-bearing assumption is **determinism**. If replicas can diverge while executing the same command — because they read different clocks, iterate a hash set in a different order, or consult a random number generator — then identical input sequences no longer imply identical states, and the whole construction collapses without any node having failed.

## Formal Definition / Statement
A **replicated state machine** is a set of servers that all begin in the same initial state, all execute the same sequence of commands, and therefore pass through the same sequence of states and produce the same outputs. The lecture states the problem as three requirements:

- **SMA1 — Initial state.** All servers start in the same state.
- **SMA2 — Agreement.** All servers execute the same commands.
- **SMA3 — Total order.** All servers execute the commands in the same order.

SMA2 and SMA3 together are exactly atomic broadcast to all servers, which is the reduction the lecture uses: the ordering problem is delegated, and the replica owns the rest.

**Replica determinism** is the property that makes the reduction valid: two replicas, departing from the same initial state and subject to the same sequence of inputs, reach the same final state and produce the same sequence of outputs.

Two implementations share the requirement but not the mechanism:

- **Active replication (state machine approach).** Every replica executes every command. Order comes from atomic broadcast. No leader, no state transfer, no takeover glitch — but determinism is mandatory.
- **Passive replication (primary-backup).** Only the primary executes and it decides the order itself. Order comes from a leader-election algorithm. State reaches the backups as checkpoints, with commands logged until the matching checkpoint arrives. Non-determinism is tolerable, because only one node ever runs the code — at the price of a failover window.

## Key Properties
- **Input dissemination and output consolidation have different prices.** The lecture gives `2f+1` replicas for input dissemination in the crash model (`3f+1` for Byzantine), but only `f+1` for output consolidation, because in the crash model a single correct reply is already a correct answer. Byzantine output consolidation needs `2f+1` for majority voting.
- **Determinism is a property of the code, not of the protocol.** Iteration over a set, thread scheduling, shared resources, clock reads and random numbers all break it silently.
- **Active replication masks errors; passive replication masks nothing until failover.** A faulty active replica produces a wrong reply immediately, which the client must out-vote. A faulty primary is replaced, but the service stalls during takeover.
- **Passive replication needs a failure detector plus an election**, and therefore inherits that detector's limits: with an eventually perfect detector the takeover is correct but not bounded in time.
- **The client protocol is part of the design.** Broadcast to all servers and let them order, or send to one and escalate to `f` more on timeout; replies are consolidated by voting. A timeout means "ask somebody else", never "that server is down".

## Worked Example
Three replicas `R1, R2, R3` hold a bank balance, initially `100`, and accept `withdraw(x)` and `deposit(x)`.

Atomic broadcast delivers `withdraw(30)` then `deposit(10)` to all three, in that order. Each applies them locally: `100 − 30 = 70`, then `70 + 10 = 80` (computed). All three hold `80`. `R2` crashes before the next command; `R1` and `R3` continue to `deposit(5)` → `85`, and a repaired `R2` catches up by replaying the log from its last checkpoint.

Now the subtle part. A client sends `withdraw(30)`, gets no reply within its timeout, and retries — and the retry is ordered as a *second* command. All three replicas apply both: `80 − 30 = 50`, then `50 − 30 = 20`. The replicas are perfectly consistent and the customer was charged twice. State machine replication gives you agreement on the command sequence; it does not give you exactly-once semantics. That has to come from the client protocol (request identifiers, deduplication at the replicas) and it sits *outside* SMA1–SMA3.

## Common Pitfalls
- Calling a system "state machine replicated" because it has three copies. Without total order the copies diverge under concurrent commands, with no failure involved.
- Confusing determinism with idempotence. Determinism says the same input gives the same output; idempotence says repeating an input changes nothing. Retries need the second, not the first.
- Believing active replication can host non-deterministic code "if the inputs are the same". The inputs are not the only thing the code reads.
- Forgetting that `2f+1` is the dissemination number and answering `3f+1` for a crash-tolerant system, or the reverse.
- Assuming the client can distinguish "server crashed" from "reply lost". It cannot, which is why the escalation protocol exists.
- Treating the takeover glitch as an implementation detail. It is a visible period of unavailability and it is why passive replication is chosen for state, not for latency.

## Connections
- [[atomic-broadcast]] — supplies SMA2 and SMA3; the state machine argument is the reason atomic broadcast matters at all.
- [[reliable-broadcast-and-echo-algorithm]] — the reliable layer passive replication uses to move requests and updates.
- [[consensus]] — ordering commands is consensus per slot; the sequence number is the slot.
- [[paxos]] — one concrete way to order the command stream, with leader election and quorum commits.
- [[leader-election]] — what passive replication needs instead of atomic broadcast.
- [[redundancy-forms]] — replication is space redundancy; the server-count formulas price it.
- [[failure-models]] — crash-stop versus crash-recovery decides whether a backup replays a log or only restores a checkpoint.
- [[dependable-distributed-systems-lecture-7]] — the source overview.

## Open Questions
- The lecture gives the server-count formulas as rules of thumb ("typically 2f+1") without deriving them; the `f+1` special cases for input dissemination are named but not characterised.
- No slide says how a replica detects its own non-determinism. The list of causes is given, but not a technique for auditing code against it.
- Whether the course expects active and passive replication to be compared in a table is unclear — the deck presents them on separate slides and never sets them side by side.
