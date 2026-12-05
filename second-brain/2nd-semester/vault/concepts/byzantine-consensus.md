---
title: "Byzantine Consensus"
tags: [concept, dependable-distributed-systems, semester-2, byzantine-faults, consensus]
course: "Dependable Distributed Systems"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[consensus]]", "[[failure-models]]", "[[byzantine-reliable-broadcast]]"]
---

## One-line Summary

Byzantine consensus keeps agreement and termination but has to redefine validity, because a
faulty proposer can claim to have proposed any value; the lecture's answers are weak/strong
validity, validity*, endorsement, and Bracha's randomized binary agreement.

## Core Intuition

Crash-tolerant consensus can say "the decided value was proposed by some process" and mean it.
With Byzantine processes, that statement is nearly vacuous: a faulty process can claim any value
as its proposal, so a decision can satisfy ordinary validity while having nothing to do with what
correct processes wanted.

The fix is to quantify validity over the behaviour of **correct** processes and, where necessary,
over an application-specific notion of an acceptable value. The lecture lists four strengthenings.
Weak validity constrains the all-correct case. Strong validity forces a common correct proposal
when there is one and otherwise allows only a correct proposal or a special `□`. Validity* says
that if all correct processes propose `v`, every correct process must decide `v`. Endorsement
says a decided value must be endorsed by a correct process, with the endorsement rule supplied by
the application.

The algorithmic route in the lecture is Bracha's 1984 randomized binary agreement. It uses
Byzantine reliable broadcast as a primitive and a fair coin to break ties, which is how it avoids
FLP: the impossibility result applies to deterministic consensus, not to a protocol that can
randomize.

## Formal Definition / Statement

The base consensus properties are the lecture's MVC1–MVC3:

- **MVC1 Validity:** if a correct process decides `v`, some process previously proposed `v`.
- **MVC2 Agreement:** no two correct processes decide differently.
- **MVC3 Termination:** every correct process eventually decides.

The Byzantine variants replace MVC1:

- **Weak validity (CGR):** if all processes are correct, then (a) if all propose the same `v`,
  nobody decides a different value, and (b) if a correct process decides `v`, `v` was proposed by
  some process.
- **Strong validity (CGR):** if all processes are correct and propose the same `v`, nobody decides
  anything other than `v`; otherwise a correct process may decide only a value proposed by a
  correct process, or `□`.
- **Validity*:** if all correct processes propose the same `v`, every correct process decides `v`.
- **Validity** (endorsement):** if a correct process decides `v`, a correct process must have
  endorsed `v`; what counts as endorsable is application-specific.

Bracha's randomized binary agreement runs in logical rounds. With up to `t` of `n` processes
Byzantine, each round does three `Byz-RBroadcast` phases and waits for `n−t` messages:

1. Broadcast the process's estimate `i_p`; set `i_p` to the majority value of the received
   messages.
2. Broadcast `i_p`; if more than `n/2` messages carry the same `v`, set `i_p = (d,v)`, the tagged
   state "ready to decide `v`".
3. Broadcast `i_p`; if at least `2t+1` messages are `(d,v)`, decide `v`; if at least `t+1` are
   `(d,v)`, set `i_p = v`; otherwise set `i_p` to a fair random bit. Then start the next round.

## Key Properties

- **Agreement and termination are unchanged; validity is the variable.** The whole difficulty is
  deciding what a Byzantine-safe "the value came from somewhere legitimate" means.
- **The `n−t` wait is the liveness threshold.** It is the number of messages a correct process
  can count on when `t` processes are faulty.
- **The tagged state separates preference from decision.** `(d,v)` means ready to decide `v`; the
  `2t+1` threshold is what makes the decision unique.
- **The `t+1` rule propagates a value that might have been decided.** A single correct process
  that saw enough tags can pull the others toward `v`.
- **The coin is the escape from FLP.** Randomization is not an optimization; it is what makes
  termination possible in an asynchronous system with faults.
- **Endorsement is application-specific.** "Acceptable" may mean a valid transaction, a
  well-formed request, or a value signed by an authorized client.

## Worked Example

Take `n = 4`, `t = 1`, so `n−t = 3`, `2t+1 = 3`, `t+1 = 2`, and the majority threshold is
`> n/2 = 2`. All correct processes start with estimate 1; the Byzantine process sends 0 to some
and 1 to others.

In phase 1, a correct process receives three messages. If it sees two 1s and one 0, its majority
is 1; if the Byzantine process sends 0 and one correct message is delayed, it may see one 1 and
one 0 and have no majority, in which case the rule leaves its estimate unchanged. In phase 2, any
process that sees three 1s tags `(d,1)`. In phase 3, three `(d,1)` messages decide 1. If only two
processes tag `(d,1)`, they adopt 1, the others take the coin, and the next round starts with a
biased but not yet decided state.

The safety intuition is the same intersection argument as in PBFT: two sets of `2t+1 = 3`
processes in a four-process system intersect in at least two, and at least one of those is
correct, so two different values cannot both gather a decision certificate.

## Common Pitfalls

- **Keeping ordinary validity in a Byzantine setting.** A faulty proposer can satisfy it with an
  arbitrary value, which is why the lecture replaces it.
- **Confusing weak and strong validity.** Weak validity constrains the all-correct execution;
  strong validity also constrains what a correct process may decide when faults exist.
- **Treating `t+1` as the decision threshold.** `t+1` adopts a tagged value; `2t+1` decides it.
- **Forgetting the broadcast primitive.** The round assumes `Byz-RBroadcast`, not a bare send;
  replacing it with best-effort broadcast breaks the guarantees.
- **Thinking randomization violates FLP.** FLP is about deterministic protocols; a fair coin is
  exactly the extra power the model needs.

## Connections

- [[consensus]] — the base properties and the crash-tolerant context.
- [[failure-models]] — what Byzantine behaviour allows and what practical restrictions remove.
- [[byzantine-reliable-broadcast]] — the primitive each round uses.
- [[practical-byzantine-fault-tolerance]] — the quorum-certificate approach to the same problem.
- [[flp-impossibility]] — why a deterministic asynchronous solution is impossible and the coin
  matters.
- [[safety-and-liveness-properties]] — agreement/validity as safety, termination as liveness.
- [[dependable-distributed-systems-lecture-8]] — the lecture's validity list and Bracha's
  three-phase round.

## Open Questions

- **The lecture does not prove Bracha's agreement or termination.** The three phases are given;
  the round complexity and the exact probabilistic termination argument are not in the slides.
- **The endorsement rule is deliberately unspecified.** What makes a value acceptable is an
  application decision, not a protocol constant.
- **The `□` value in strong validity is not illustrated.** When a protocol should decide `□`
  rather than a correct proposal is not developed in the ingested material.
- **The relation between validity* and PBFT's client-facing validity is not stated.** The deck
  lists the variants and then moves to PBFT without mapping them onto its phases.