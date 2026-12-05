---
title: "Dependable Distributed Systems — Lecture 8: Byzantine Paxos and PBFT"
tags: [topic, dependable-distributed-systems, semester-2, byzantine-faults, paxos, pbft]
course: "Dependable Distributed Systems"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[dependable-distributed-systems-lecture-7]]", "[[paxos]]", "[[byzantine-reliable-broadcast]]", "[[consensus]]"]
---

## One-line Summary

Lecture 8 drops the crash-only assumption: it restates consensus validity for Byzantine
proposers, gives Bracha's randomized binary agreement, and then builds PBFT — a three-phase,
signature-based Byzantine Paxos with `3f+1` replicas, checkpoints and view changes.

## Core Map

```text
Byzantine Paxos (08, 2026-11-30, 34 content slides)
├── Why the crash model is not enough
│   ├── Google DIMM study: up to 1000x more bit errors than expected
│   ├── Byzantine generals (Lamport, Shostak, Pease 1982)
│   └── arbitrary behaviour; practical restrictions: sender IDs, secure crypto, TCB
├── Byzantine broadcast recap
│   ├── echo + threshold → best-effort (at most one value)
│   └── two-phase echo + thresholds → reliable (all or none, exactly one)
├── Byzantine consensus
│   ├── MVC1 validity is problematic: a faulty proposer can claim anything
│   ├── weak / strong validity, validity*, endorsement
│   └── Bracha 1984 randomized binary agreement
│       ├── 3 broadcasts per round, wait n−t each
│       ├── majority → tagged (d,v)
│       ├── ≥2t+1 tagged → decide; ≥t+1 tagged → adopt
│       └── otherwise random bit, next round
└── PBFT ("Byzantine Paxos")
    ├── model: asynchronous safety, timing for liveness, |R| = 3f+1, signatures
    ├── client: send to leader or all; wait f+1 identical replies
    ├── normal case: pre-prepare → prepare → commit → reply
    ├── prepared = request + pre-prepare + 2f matching prepares
    ├── committed = prepared at f+1 correct nodes
    ├── checkpoints: 2f+1 matching Checkpoint messages = stable
    ├── view change: leader v mod |R|, ViewChange/NewView, null fills
    └── optimizations: reply compression, tentative execution, read-only, MACs
```

## Key Concepts at a Glance

| Page | What this lecture contributes |
|---|---|
| [[byzantine-consensus]] | The validity variants and Bracha's randomized binary agreement. |
| [[practical-byzantine-fault-tolerance]] | The full PBFT normal case, predicates, checkpoints and view change. |
| [[byzantine-reliable-broadcast]] | The echo/ready thresholds PBFT builds on. |
| [[paxos]] | The crash-tolerant protocol PBFT generalizes; pre-prepare+prepare ≈ propose, commit ≈ accept. |
| [[consensus]] | The base validity/agreement/termination properties and their Byzantine variants. |
| [[state-machine-replication]] | The reason a total order of requests matters. |
| [[safety-and-liveness-properties]] | Safety in an asynchronous model; liveness only with timing. |

## Lecture Structure

Slides 2–4 motivate the model. Crash faults are not the only failures: the deck cites the Google
DIMM study (up to 1000× more bit errors than expected, 3751 correctable errors per year) and
Lamport, Shostak and Pease's Byzantine Generals Problem. A Byzantine process may behave
arbitrarily; practical protocols usually restrict that with correct sender identification and
secure cryptography, and sometimes a trusted computing base or wormhole.

Slide 5 recaps Byzantine broadcast: simple echo plus a threshold gives best-effort broadcast
(at most one value is delivered), while two-phase echo plus thresholds gives reliable broadcast
(all correct nodes or none deliver exactly one value). This is the dissemination primitive PBFT
uses.

Slides 7–8 are the conceptual hinge. Ordinary validity — "if a correct process decides `v`, some
process proposed `v`" — is weak when a faulty process can claim to have proposed anything. The
deck lists weak validity, strong validity (with a special `□` value), validity* (all correct
processes proposing `v` forces `v`) and validity** (a decision must be endorsed by a correct
process, with application-specific endorsement rules).

Slide 9 is Bracha's randomized binary Byzantine agreement. Each round has three
`Byz-RBroadcast` phases with `n−t` messages: first take the majority value; then tag `(d,v)` if
more than `n/2` messages agree; then decide `v` on `2t+1` tagged messages, adopt `v` on `t+1`, and
otherwise flip a fair coin. This is the randomized route around FLP.

Slides 11–15 set PBFT's context and client protocol. Safety holds in an asynchronous model;
liveness needs timing. `|R| = 3f+1` replicas tolerate `f` Byzantine faults, and public-key
signatures authenticate every message. A client may send its request to the leader or to all
replicas, and it accepts a result after **f+1 identical replies**, so faulty replicas cannot
invent a result.

Slides 16–22 are the normal case. The leader sends its value, every node echoes what it received,
and a node supports a value when enough nodes sent it. A value is accepted when `f+1` correct
nodes support it; `2f+1` support messages guarantee `f+1` correct supporters, and two `2f+1`
sets intersect in at least `f+1` nodes, so at least one correct node is in the intersection.
The concrete phases are:

- **Pre-prepare:** leader sends `⟨PrePrepare(v,n,D(m))⟩_sig, m`; a node accepts if signature and
  hash are valid, it is in view `v`, and it has not accepted another pre-prepare for `(v,n)`.
- **Prepare:** a node that accepted pre-prepare broadcasts `Prepare(v,n,D(m))_sig_i`.
- **Prepared predicate:** `prepared(m,v,n,i)` means the request, its pre-prepare and `2f` matching
  prepares from other nodes are present. It implies at least `f+1` correct nodes support the
  value, so only one value can be prepared for `(v,n)`.
- **Commit:** a prepared node broadcasts `Commit(v,n,D(m))_sig_i`. `committed(m,v,n)` means `f+1`
  correct nodes are prepared; `committed-local` means prepared plus `2f+1` accepted commits. The
  invariant `committed-local ⇒ committed` holds because any `2f+1` set contains `f+1` correct
  nodes. The node then executes the request and replies.

Slides 23–25 add checkpoints. View changes need history, but storing every message forever is
impossible. Every 100 decided requests (for example), a node sends `Checkpoint(n,d)_sig_i`; `2f+1`
matching checkpoints make it stable, and older messages can be discarded.

Slides 26–30 are view change. The leader of view `v` is the node with ID `v mod |R|`, which stops
a faulty node from choosing itself. A node that suspects the leader starts view `v+1`, stops
processing `v`, and sends `ViewChange(v+1,n,C,P)_sig_i` with its last stable checkpoint proof `C`
and its prepared certificates `P`. The new leader waits for `2f` additional view-change messages
and broadcasts `NewView(v+1,V,O)`. `O` is rebuilt for every request number between the largest
stable checkpoint and the largest known number: use the prepared certificate with the highest
view, or a null-request digest whose execution is a no-op. A view change needs `f+1` correct
suspecters, so a faulty minority cannot force it.

Slides 31–32 list optimizations and successors: compressed replies, tentative execution,
read-only operations, MACs instead of public-key signatures, Q/U (`n = 5f+1`), HQ, Zyzzyva,
A2M and Aardvark. Slide 33 lists the practical research problems: heterogeneity, repair,
resource efficiency, robustness under attack and dynamic adaptation.

## Exam-Relevant Points

1. **`3f+1` and `2f+1` are the two numbers.** `3f+1` replicas tolerate `f` Byzantine faults;
   `2f+1` messages are the quorum, and two quorums intersect in at least `f+1` nodes, which
   guarantees one correct witness.
2. **Pre-prepare + prepare is the BFT broadcast within a view; commit carries the decision across
   views.** The analogy to Paxos is propose versus accept.
3. **`prepared` implies uniqueness within a view; `committed` implies survival across views.**
   The `committed-local ⇒ committed` invariant is what lets a node execute safely.
4. **Clients wait for `f+1` identical replies**, not one, because a single reply may come from a
   faulty replica.
5. **View change is not leader-initiated.** `f+1` correct nodes must suspect the leader, and the
   new leader reconstructs `O` from view-change certificates, filling gaps with null requests.
6. **Validity changes under Byzantine faults.** Ordinary validity is not enough; know weak,
   strong, validity* and endorsement.
7. **Bracha's algorithm is randomized.** `2t+1` tagged messages decide, `t+1` adopt, otherwise a
   fair coin — the randomization is what escapes FLP.

## Connections

- [[dependable-distributed-systems-lecture-7]] — Paxos, state-machine replication and the
  crash-model baseline PBFT replaces.
- [[byzantine-reliable-broadcast]] — the echo/ready thresholds and the `3f+1` model.
- [[practical-byzantine-fault-tolerance]] — the normal-case protocol and its predicates.
- [[byzantine-consensus]] — validity variants and randomized binary agreement.
- [[paxos]] — the protocol PBFT is named after.
- [[dependable-distributed-systems-exercise-8]] — the Paxos Made Live reading and the quorum
  arithmetic.

## Open Questions

- **The deck's throughput/latency slides are figures with no numbers.** No PBFT performance claim
  is transcribed from them.
- **The `n` notation is overloaded in the source.** The deck explicitly notes that Castro's `n`
  is the sequence number and `|R|` is the replica count; the notes keep that convention.
- **Q/U, HQ, Zyzzyva, A2M and Aardvark are named, not developed.** Their protocols and fault
  bounds beyond Q/U's `5f+1` are not in the ingested material.
- **The validity variants are listed without proofs.** Which one PBFT's client-facing validity
  corresponds to is not stated explicitly.
- **The deck has typographical errors** ("fault porcess", "commited"). They are recorded as source
  defects, not silently corrected in quotations.