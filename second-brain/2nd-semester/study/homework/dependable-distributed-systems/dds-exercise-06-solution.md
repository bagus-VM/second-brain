---
title: "Exercise 6 — Consensus, Failure Detectors and rbcast with a Failure Detector (Solutions)"
tags: [homework, dependable-distributed-systems, semester-2, consensus, failure-detectors]
course: "Dependable Distributed Systems"
source_count: 2
status: current
last_updated: 2026-11-21
prerequisites: ["[[dependable-distributed-systems-lecture-6]]", "[[consensus]]", "[[failure-detectors]]"]
---

# Dependable Distributed Systems — Exercise 6

Source: `raw/lectures/Dependable Distributed Systems/Ubung/dds26-exercise06.pdf` (Reiser, WS 2026/27, sheet dated 2026-11-18: "Prepare answers before the exercise class. In class you will present them."). The lecture behind it is `dds2026w-06-consensus.pdf` (2026-11-15). The sheet contains no AI-prohibition. Where the sheet is under-specified, the assumption I add is named explicitly.

## 6.1 Consensus with faults

### (a) One node may crash *before* the algorithm starts, none during it

The assumption is what makes this easy: a crashed node never sends anything, and no node crashes after the start. So every process knows that exactly `n-1` processes will ever send a proposal — but it cannot tell *which* one crashed, and it does not need to.

```text
upon Propose(v) at process Pi:
    send (PROPOSE, i, v) to all processes

upon receiving PROPOSE messages:
    if not yet collected n-1 messages:
        add the value to received
        if |received| == n-1:
            decide min(received)     # any deterministic function of the multiset
```

- **Termination:** the crashed process sends nothing; the other `n-1` processes each send to all, and reliable links eventually deliver. Every correct process therefore collects `n-1` values and decides.
- **Agreement:** the `n-1` values that arrive are exactly the proposals of the `n-1` correct processes — the same multiset at every process, because the crashed node contributes nothing to anyone. The decision function is deterministic, so all correct processes output the same value.
- **Validity:** the decision is an element of the received proposals, each of which was proposed by some process.
- **Integrity:** the local guard permits one decision per process.

The fragile part is the "exactly one crashed before the start" assumption, and it is doing real work: waiting for `n-1` is only correct because exactly one process will ever be silent. With two possible crashes, waiting for `n-1` would block a process whose proposals come from all but two senders, and `n-2` messages would no longer be the same set everywhere.

### (b) Is the 6-node "first 5 values" majority algorithm correct?

No. **Agreement is violated**, and it can be violated with all six nodes correct.

Counterexample. All six processes send reliably to all six; each decides as soon as it holds 5 of the 6 values, by majority of those 5. Let the proposals be `{0, 0, 0, 1, 1, 1}`.

- A process whose 5 received values are `0, 0, 0, 1, 1` (it never waited for one of the `1`s) takes majority `0`.
- A process whose 5 received values are `0, 0, 1, 1, 1` (it never waited for one of the `0`s) takes majority `1`.

Both are correct processes, both decided, and they decided differently. The construction needs no failure, no loss and no Byzantine behaviour — asynchronous delivery alone produces different orders, and each process stops at a different 5-element subset.

The general reason: a majority over an *incomplete* view is not a consensus decision. Agreement needs either identical views (wait for everything, as in (a)), intersecting views with a threshold that forces a common value, or a single decider. Termination, validity and integrity would hold here; agreement is what fails. A correct variant either waits for all six values, or uses a leader, or applies a threshold that no two views can satisfy with different values.

## 6.2 Consensus in a synchronous crash-stop model

In a synchronous model each round has a known bound on message delay, so waiting can be made safe. The standard construction is flooding for `f+1` rounds, then a deterministic decision on the accumulated set.

```text
known := {own proposal}
repeat f+1 times:
    send known to all processes
    receive the round's messages; known := known ∪ received
decide min(known)
```

- **Termination:** the algorithm runs exactly `f+1` rounds, each bounded by the model's delay bound; no waiting for a process that may never answer.
- **Agreement (flooding / uniform dissemination):** a value reaches every correct process within `f+1` rounds even if the process that learned it is the only one that got it — each round spreads the union one hop further, and at most `f` nodes can be crashed, so after `f+1` rounds every correct process holds the same union of proposals by correct processes. The decision rule is deterministic, so the decisions agree. (The `f+1` is what buys this: a single all-to-all round can differ per process when a sender crashes mid-round and reaches some recipients but not others.)
- **Validity:** the decided value was proposed by some process.
- **Integrity:** one decision per process.

Contrast with the asynchronous case: the rounds here are the timing assumption that FLP says an asynchronous model cannot supply.

## 6.3 Failure detectors

**(a) Perfect P versus eventually perfect ⋄P.**

| | Perfect P | Eventually perfect ⋄P |
|---|---|---|
| Accuracy | **Strong accuracy**: no process is suspected before it crashes — never, at any time | **Eventual strong accuracy**: there is a time after which no correct process is ever suspected |
| Completeness | **Strong completeness**: every crashed process is eventually permanently suspected by every correct process | same strong completeness |
| False suspicions allowed | none, ever | yes, but only before the detector's stabilisation time; finitely many |

⋄P is therefore the weaker requirement: it permits mistakes during an initial period but promises that the mistakes stop. Everything P can do (with respect to suspicion lists) ⋄P can do after its stabilisation time.

**(b) Why a perfect failure detector cannot be implemented in a partially synchronous model.**

The model guarantees bounds on relative process speed and communication delay only **after** an unknown Global Stabilization Time; before it, a message may be delayed arbitrarily and a process may take arbitrarily long between steps. A detector that wants to guarantee strong accuracy can never conclude "crashed" from silence, because silence is explained both by a crash and by an unboundedly slow process or link. It must therefore wait — and a detector that always waits never suspects, which violates completeness. That dilemma is exactly the "no way to distinguish a missing from an extremely slow heartbeat" argument of the lecture, and it is why ⋄P (accuracy only eventually) is the strongest class that partial synchrony can implement.

**(c) Asynchronous model, with versus without an eventually weak failure detector.**

Without any failure detector, consensus is impossible for a deterministic algorithm if even one process may crash — the FLP result, proved in the lecture. With an eventually weak detector ⋄W (eventual weak accuracy + weak completeness), consensus *is* solvable; this is the Chandra–Hadzilacos–Toueg result the lecture cites, and the weakest detector class that suffices. One caveat the slides make explicitly: ⋄W is not implementable in the pure asynchronous model, so "asynchronous + ⋄W" is a **different system model**, not a stronger algorithm for the same one. The honest statement of the difference is "consensus is impossible; consensus becomes possible once the model is enriched with an eventual failure-detector oracle".

**(d) Synchronous model, with versus without an eventually weak failure detector.**

No difference in solvability: in a synchronous crash-stop model consensus is already solvable without any detector (6.2 above), because the timing bounds themselves replace what the detector would provide. A detector can be used as an implementation convenience — a synchronous detector with a timeout is effectively a perfect detector, so it lets 6.2 decide without waiting for crashed nodes — but it is not what makes consensus possible. Adding ⋄W on top of a synchronous model adds nothing that the model does not already give; a detector only matters where timing is bounded (P implementable) or absent (⋄W as an added oracle).

## 6.4 A perfect failure detector for rbcast: cutting the O(N²) cost

The echo algorithm is expensive because *every* process relays and then echoes, so termination detection for one message costs O(N²) sends. With a perfect failure detector the sender can run the dissemination itself and use the detector to tell "crashed" from "slow", which is precisely the distinction the echo wave was buying.

```text
Sender p, receivers R = all processes except p:

on Broadcast(m) at p:
    send (DATA, p, m) to every q in R
    pending := R

on receiving (DATA, p, m) at q (first time):
    deliver m
    send (ACK, q) to p

on receiving (ACK, q) at p:
    pending := pending \ {q}
    if pending == empty: done

on timeout at p for q in pending:
    if q is in the detector's suspect list:      # q crashed, permanently
        pending := pending \ {q}                 # stop waiting, do not resend
    else:                                        # q is slow, not crashed
        send (DATA, p, m) to q again
```

- **Validity / uniform agreement:** p retransmits to every process that has not acknowledged and is not known to have crashed. Because P never suspects a correct process, a correct process is never dropped from `pending`, so it eventually receives `m` and delivers it. A process that acknowledges has `m`; a crashed process is not required to deliver.
- **Termination for p:** every correct process eventually acknowledges, and every crashed process is eventually permanently suspected (strong completeness), so `pending` empties.
- **Cost:** `N-1` initial sends plus at most `N-1` acknowledgements and one retransmission per correct-but-slow process — **O(N)** messages, against O(N²) for the echo algorithm.

Two honest qualifications. First, the reduction is bought with a stronger system model: the lecture states plainly that a perfect failure detector cannot be implemented in an asynchronous system, so this is not "the echo algorithm made cheaper for free" — the exercise's own preamble describes the detector as an oracle that reports failures within finite time, and that assumption is the price. Second, the message count is O(N) in the common case; if timeouts keep firing for many correct-but-slow processes, retransmissions accumulate, and the worst case degrades. The gain comes from never retransmitting to a crashed process, which only a detector with strong accuracy permits.

## 6.5 The same algorithm with an eventually perfect detector

⋄P may suspect a **correct** process before its stabilisation time. The sender then removes that process from `pending` and stops retransmitting — and if `q` had not received `m` yet, no correct process other than q ever will send it (nobody else relays in this design). `q` then never delivers `m` while the others do.

- **What still holds:** validity for the sender's own proposal and integrity; and dissemination to every process that did receive `m`.
- **What breaks:** reliable broadcast's delivery guarantee — "if a correct process broadcasts `m`, then every correct process eventually delivers `m`". A false suspicion makes the sender permanently abandon a correct receiver. This is a *safety-style* loss, not merely a delay: no later event makes `q` deliver, unless the algorithm keeps working after the fact.
- **Is it still correct?** As written, no.
- **Minimal repair:** do not treat a suspicion as final unless it persists, i.e. retransmit to suspected-but-correct processes again on the next suspicion cycle and stop only for processes that are permanently suspected (⋄P guarantees that crashes are permanently suspected and correct processes eventually are not). Equivalently, add a periodic time-driven re-broadcast so that dissemination does not depend on a single timeout decision. With that change delivery becomes **eventual** rather than prompt: a correct process that was falsely suspected delivers once the detector stops suspecting it. Correctness returns, at the cost of redundant messages — which is exactly the O(N²)-avoiding efficiency the perfect detector had paid for. In other words, the perfect detector is what made the cheap design safe; weakening it to an eventual one returns the algorithm to "correct but not cheap" unless the timing assumptions can be bounded.

## Open Questions

- The sheet does not fix `n` or a cost model for 6.1–6.2, so the algorithm in 6.1(a) is presented with `n` symbolic and its decision function left free (any deterministic function of the received multiset works).
- 6.4 does not state whether the failure detector is available to every process or only to the sender, nor whether retransmission counts are bounded. The answer above assumes a single sender-driven design where only the sender needs the detector; a design in which every process needs the suspect list is a different (and more expensive) algorithm.
- 6.5 does not say whether the modified algorithm must still be O(N); given that the repair reintroduces redundant retransmissions, the honest answer is that the cost bound is lost, and the sheet does not ask for a new one.
- Whether ⋄P's stabilisation time may be needed before *any* delivery is guaranteed (i.e. whether the repaired algorithm is eventually-consistent rather than live from the start) is not addressed by the sheet.
