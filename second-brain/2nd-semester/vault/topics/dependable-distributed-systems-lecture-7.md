---
title: "Dependable Distributed Systems — Lecture 7 Overview (State Machine Replication and Paxos)"
tags: [topic, dependable-distributed-systems, semester-2, replication, consensus]
course: "Dependable Distributed Systems"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[dependable-distributed-systems-lecture-6]]", "[[atomic-broadcast]]", "[[consensus]]"]
---

## One-line Summary
Replication turns one crashing server into an unavailable service and `f+1` servers into a tolerant one; state machine replication does it by executing the same commands in the same order, and Paxos is the algorithm that fixes that order across a majority.

## Core Map

```
Lecture 7 — State machine replication and Paxos, 2026-11-22 (41 slides)
│
├── 1 Replication (slides 2–16)
│   ├── basic idea: service replicated, client keeps the single-server illusion (3)
│   ├── state machine: state variables, commands as atomic units (5)
│   ├── replica determinism: same start + same inputs -> same state and outputs (6a)
│   ├── atomic broadcast supplies "same sequence of inputs"; the rest is the
│   │   replica's own problem (6)
│   ├── SMA1 same initial state, SMA2 same commands, SMA3 same order (8)
│   ├── client protocols: broadcast to all, or send to one and escalate on
│   │   timeout; replies consolidated by voting (9b–9)
│   ├── server counts: 2f+1 (crash) / 3f+1 (BFT) for input dissemination,
│   │   f+1 / 2f+1 for output consolidation (10)
│   ├── non-determinism: iteration over sets, scheduling, clocks, RNG (11)
│   └── primary-backup / passive replication: one executor, leader election,
│       checkpoints + command log, takeover glitch (13–16)
│       └── [[state-machine-replication]]
│
├── 2 Paxos (slides 17–41)
│   ├── history: Part-Time Parliament, 1990 submission, 1998 publication (18–19)
│   ├── why: orders requests for active replication; safety despite any
│   │   crashes, progress only while a majority is up (20–21)
│   ├── model: links omit but do not corrupt, crash+recovery, partial
│   │   synchrony — safe asynchronously, live only with timing (22)
│   ├── idea: fixed N, leader assigns sequence numbers, new leader on
│   │   suspicion, quorum ⌊N/2⌋+1, roles proposer/acceptor/learner (23–25)
│   ├── terminology across five variants: view, ballot, proposal number,
│   │   instance, sequence number, decree (26)
│   ├── normal case: PROPOSAL, ⌊N/2⌋+1 ACCEPTs, execute in sequence order,
│   │   disk sync before PROPOSAL and before ACCEPT (27–28)
│   ├── leader failure: timer, VIEW-CHANGE, deterministic new leader,
│   │   PREPARE / PREPARE-OK, re-propose highest-view value (29–32)
│   ├── missing requests, recovery, safety by quorum intersection,
│   │   liveness by election + quorum (33–36)
│   └── engineering: UDP vs TCP, flow control, timeout size, batching;
│       Kirsch/Amir throughput and latency measurements (37–40)
│       └── [[paxos]]
│
└── Exercise 7 (2026-11-25): consensus with S and ⋄S, leader election
    from P and from ⋄P, Paxos quorum arithmetic
    └── [[dependable-distributed-systems-exercise-7]]
```

## Key Concepts at a Glance

| Page | One-line idea |
|------|---------------|
| [[state-machine-replication]] | Identical initial state plus identical command order gives identical states — so replicate the order, not the state. |
| [[paxos]] | A leader numbers requests, a majority must accept each number, and the next leader must first learn what a majority already accepted. |
| [[atomic-broadcast]] | The abstraction that supplies "same commands, same order"; agreement plus total order is exactly atomic broadcast. |
| [[consensus]] | Paxos is consensus per log slot, with the log turning many consensus instances into an ordered stream. |
| [[leader-election]] | Passive replication needs a leader that is known to be correct; the detector class decides whether that is implementable. |
| [[reliable-broadcast-and-echo-algorithm]] | The reliable-diffusion layer passive replication uses to move requests and state updates. |
| [[failure-models]] | Crash-stop versus crash-recovery is the difference between "backup takes over" and "backup must replay the log". |
| [[redundancy-forms]] | Replication is space redundancy; the server-count formulas price it. |

## Lecture Structure

**Replication (slides 2–16).** The deck opens with the client-server illusion: the service runs on several servers, the client still behaves as if there were one, and independent failures are masked rather than avoided. A state machine is then defined operationally — state variables, commands that modify them and produce output, commands as atomic units — and the reason state machines are the natural unit of replication is stated as a property rather than argued: identical initial state plus identical input sequence yields identical final state and identical outputs. That is **replica determinism**, and the deck splits the resulting problem in two: atomic broadcast is responsible for delivering the same inputs in the same order, and the replica is responsible for everything else. The three requirements are numbered SMA1 (same initial state), SMA2 (same commands) and SMA3 (same order), and the client side gets two protocols — send to all servers and let them atomically broadcast, or send to one and escalate to `f` servers on timeout — with replies consolidated by voting. The server-count slide separates input dissemination (`2f+1` crash, `3f+1` BFT) from output consolidation (`f+1` crash, `2f+1` BFT), which is the first place in the course where the two costs are not the same number. Non-determinism closes the section: iteration over sets in Python, scheduling, clock reads, random numbers, resource sharing — each breaks determinism without breaking the code, and the state can diverge with the input sequence identical. Primary-backup (passive) replication is the answer for such components: only the primary executes, it decides the order itself, it uses leader election instead of atomic broadcast, state goes to the backups as checkpoints, and backups keep a log of requests until the matching checkpoint arrives. The fault model decides whether a reply may be sent before the backup has the update: with a network that does not drop the update, the algorithm is nonblocking; with omission faults, the primary must confirm or let the backup reply, which costs one or two round trips.

**Paxos background (slides 17–26).** The history is Lamport's: submitted 1990, rejected by referees who wanted the Paxos framing removed, published 1998, with Lampson's and De Prisco–Lampson–Lynch's versions in between. The functional statement is short — Paxos orders clients' requests for active replication, its core is consensus, safety holds despite any number of crashes and recoveries, and a step completes only while a majority is up. The system model is the one from lecture 2 sharpened: links omit but never corrupt, processes crash and recover, and the model is partially synchronous — but the algorithm is safe in a fully asynchronous system, with partial synchrony needed only for liveness. The main idea fixes `N` servers, lets a leader assign sequence numbers, elects a new leader when the old one is suspected, and requires `⌊N/2⌋ + 1` servers for progress. The terminology table is the most examinable slide in the deck: the same three phases are called `NewView`/`Last`/`Propose`/`Accept`/`Decide` in AVS, `NextBallot`/`LastVote`/`BeginBallot`/`Voted`/`Success` in the Parliament paper, `prepare`/`promise`/`accept` in *Paxos Made Simple*, `Collect`/`Last`/`Begin`/`Accept`/`Success` in De Prisco, and `ViewChange`/`Prepare`/`Prepare-OK`/`Proposal`/`Accept` in PSB — over the same concepts: instance (sequence number, decree, log position) and view number (ballot, proposal number, round).

**Paxos algorithm (slides 27–41).** Normal case: the `PROPOSAL` carries the sequence number; a server accepts it once it has `⌊N/2⌋ + 1` `ACCEPT`s, the leader's own `PROPOSAL` counting as one; execution follows sequence-number order, so a request whose predecessor is missing blocks rather than reorders. Recovery drives the two disk-sync rules — the leader syncs before sending `PROPOSAL`, everyone else before sending `ACCEPT` — because a recovering server must be able to say what it accepted. Leader failure has three parts: a timer that expires when nothing is being executed (with empty proposals to keep it quiet), `VIEW-CHANGE` messages that elect a new leader at `⌊N/2⌋ + 1` of them, and `PREPARE`/`PREPARE-OK` by which the new leader learns the highest-view value accepted for every sequence number and promises not to accept anything older. Safety is then two arguments: within a view, two majorities intersect and no server accepts twice for one sequence number; across views, the `PREPARE-OK` majority intersects the `ACCEPT` majority, so at least one reply carries the accepted value. Liveness is stated as a dependency rather than a theorem — an election must succeed and a quorum must be reachable. The deck closes on engineering: UDP multicast versus TCP, flow control, timeout sizing under partial synchrony (increase on every expiry), batching, and Kirsch and Amir's measurements.

## Exam-Relevant Points

- Reproduce the determinism definition verbatim: two replicas, same initial state, same input sequence, same final state and same output sequence. Every argument in the lecture hangs off it.
- SMA1/SMA2/SMA3 are the problem statement; "agreement plus total order equals atomic broadcast" is the reduction that makes them solvable by an ordering service.
- Know both client protocols and why the second one escalates: silence is not evidence of failure, so a timeout means "try another server", not "that server is down".
- The four server-count numbers, and *why* input dissemination and output consolidation differ: dissemination needs a majority to survive, a single correct reply is already enough for the client in the crash model.
- Know that active replication cannot absorb non-determinism and passive replication can — at the price of a takeover glitch and state transfer.
- Paxos in one sentence: the leader proposes a value for the next sequence number, a majority must accept it, and the next leader must first collect what a majority accepted before it may propose anything else.
- Quorum arithmetic: `⌊N/2⌋ + 1` for progress; two quorums always intersect, which is the entire safety argument. For `N = 7` that is 4, so 3 permanent failures (computed).
- The two disk-sync points are exam bait: leader before `PROPOSAL`, acceptor before `ACCEPT`. A correct answer names the recovery scenario that each one protects.
- Safety is asynchronous; only liveness needs partial synchrony. If an exam asks "what if the system is asynchronous", the answer is "still safe, possibly never decides".
- Be able to map the terminology table: view = ballot = proposal number = round; instance = sequence number = decree = log position.

## Connections

- [[dependable-distributed-systems-lecture-6]] — supplies consensus, the failure-detector hierarchy and FLP; Paxos is the "weaken termination" escape from FLP, and exercise 7.1 reuses the ⋄S algorithm from that lecture.
- [[atomic-broadcast]] — the abstraction that state machine replication reduces to; lecture 5's four families become one concrete algorithm here.
- [[consensus]] — Paxos is consensus per log slot, repeated; the properties carry over per instance.
- [[state-machine-replication]], [[paxos]] and [[leader-election]] — the three concept pages this lecture earns.
- [[failure-models]] and [[communication-link-models]] — crash-recovery plus omission links are the assumptions every Paxos claim is relative to.
- [[redundancy-forms]] — replication is space redundancy, and the server-count formulas are its price list.
- [[safety-and-liveness-properties]] — the deck's "safe asynchronously, live under partial synchrony" is that split applied to an algorithm.
- [[dependable-distributed-systems-exercise-7]] — the sheet that exercises the consensus proof, both leader-election constructions and the quorum arithmetic.

## Open Questions

- Slides 38–40 (throughput without aggregation, with aggregation, latency) are figures; the extraction contains no numbers, so Kirsch and Amir's results are named but not usable.
- Slides 32 (a leader change) and 36 (PSB liveness) are figures as well; the surrounding text explains what they show, not what they contain.
- "PSB" and "AVS" are never expanded in the extracted text. PSB is identified only through the Kirsch/Amir citation (*Paxos for System Builders*); AVS appears only as a column header in the terminology table.
- The terminology table on slide 26 is flattened by PDF extraction: the phase-3 row mixes "majority orders the update (no Decide)" with the learner column, so the per-variant phase-3 behaviour has to be read from the source PDF, not from this text.
- Slide 21's phrasing "A step finishes only while a majority is up" reads as a corruption of "a decision is only reached while a majority is up"; the intended sentence is not recoverable from the extraction.
- The deck announces passive replication in its outline and delivers it (slides 13–16), but never compares the two approaches side by side — no slide puts active and passive replication in one table, so the comparison is reconstruction.
