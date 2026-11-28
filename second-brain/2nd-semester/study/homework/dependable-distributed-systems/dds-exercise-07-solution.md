---
title: "Exercise 7 — Consensus with Failure Detectors, Leader Election, Paxos (Solutions)"
tags: [homework, dependable-distributed-systems, semester-2, consensus, failure-detectors, replication]
course: "Dependable Distributed Systems"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[dependable-distributed-systems-lecture-6]]", "[[dependable-distributed-systems-lecture-7]]", "[[consensus]]", "[[failure-detectors]]"]
---

# Dependable Distributed Systems — Exercise 7

Source: `raw/lectures/Dependable Distributed Systems/Ubung/dds26-exercise07.pdf` (Reiser, WS 2026/27, sheet dated 2026-11-25, four tasks 7.1–7.4). The lecture behind it is `dds26w-07-repl-paxos.pdf` (2026-11-22); task 7.1 refers back to a slide from lecture 6. The sheet contains no AI prohibition. Where the sheet is under-specified, the assumption I add is named.

The consensus algorithm of 7.1 is only *named* in the material — lecture 6's slide 33 is a figure and the extraction contains no pseudocode. What follows is reconstructed from the cited paper (Mostéfaoui & Raynal, DISC 1999, *Solving Consensus Using Chandra-Toueg's Unreliable Failure Detectors: A General Quorum-Based Approach*) in the form the literature reproduces it. The line numbers are that figure's order; line (10) is the one the sheet means — the line that turns the received votes into the set `U`.

## 7.1 Consensus with failure detectors

### The algorithm

`n` processes, at most `f` crashes, reliable links, asynchronous rounds with a rotating coordinator `c = (r mod n) + 1`. `est_i` is the estimate `Pi` would like to see decided, `suspected_i` the local failure-detector output.

```text
function consensus(v_i):
    est_i ← v_i ;  r_i ← 0
    while not decided:
        c ← (r_i mod n) + 1                       # rotating coordinator
        if i = c then send (PROPOSE, r_i, est_i) to all
        wait until (PROPOSE, r_i, v) received from c  or  c ∈ suspected_i
        u ← v if the proposal arrived, else ⊥     # ⊥ = "I have no value from c"
        send (VOTE, r_i, u) to all
        wait until VOTE(r_i, ·) received from every Pj in Q,
             Q ⊆ P \ suspected_i,
             |Q| = ⌈(n+1)/2⌉           # ⋄S condition
             Q = P \ suspected_i        # S condition   ← the two variants
        U ← { u_j : Pj ∈ Q }                       # ← the sheet's "line (10)"
        if U = {v}      then send (DECIDE, v) to all ; decide v
        else if U = {v,⊥} then est_i ← v
        # U = {⊥}: est_i unchanged
        r_i ← r_i + 1
    upon (DECIDE, v): decide v and forward to all
```

Three things are worth naming before the proofs, because every later argument uses them.

1. **A process votes once per round.** `u` depends only on whether it heard the coordinator, never on the votes it later receives.
2. **`U` has at most two elements**, because a vote is either the coordinator's value `v` or `⊥`. So "one of three possible values" means one of three *sets*: `{v}`, `{⊥}`, `{v,⊥}`.
3. **A decision needs a pure value**: `U = {v}` means the whole quorum voted for the same value. `⊥` is never decided — it means "the coordinator was silent or suspected", which carries no value at all.

### (a) The round, and what other processes can obtain

With quorums of size `⌈(n+1)/2⌉`, any two quorums intersect: `2·⌈(n+1)/2⌉ ≥ n+1 > n` (computed). That single fact produces the whole table, because the intersection element voted exactly once.

| `Pi` obtains | other `Pj` in the same round `r` can obtain | cannot obtain | why |
|---|---|---|---|
| `{v}` | `{v}` or `{v,⊥}` | `{⊥}` | `Q_i ∩ Q_j ≠ ∅`, and that common process voted `v`. So every other quorum already contains `v`; it can contain `⊥` only from *additional* members |
| `{⊥}` | `{⊥}` or `{v,⊥}` | `{v}` | same intersection, now the common process voted `⊥`, so no other quorum is pure `v` |
| `{v,⊥}` | `{v}`, `{⊥}` or `{v,⊥}` | — | a quorum can be all-`v` (if at least `⌈(n+1)/2⌉` processes voted `v`), all-`⊥` (if at least `⌈(n+1)/2⌉` voted `⊥`), or mixed. All-`v` and all-`⊥` cannot both exist in the same round, since `#v + #⊥ = n < 2⌈(n+1)/2⌉` |

One row matters more than the other two. **If anyone sees `{v}`, nobody sees `{⊥}`.** The reader who only remembers one line of 7.1 should remember that one: it is what makes the algorithm's agreement proof go through, because it means a decision cannot leave a process behind.

Two honest qualifications. A process may also obtain *nothing*: it can be crashed, or blocked waiting for a quorum it will not get. And the mixed row is genuinely mixed — a process that sees `{v,⊥}` cannot tell whether the round produced a decision elsewhere, which is why the algorithm makes it adopt `v` instead of guessing.

The exhaustive check over all vote patterns for `n = 3,4,5,6` is in `consensus-rounds.py` (full output in `output-consensus-rounds.txt`); it enumerates every quorum pair and asserts exactly the table above:

```text
n=3 theta=2: realisable (U_i,U_j) pairs = [(('_',), ('_',)), (('_',), ('_', 'v')),
              (('_', 'v'), ('_',)), (('_', 'v'), ('_', 'v')), (('_', 'v'), ('v',)),
              (('v',), ('_', 'v')), (('v',), ('v',))]
n=3: table violations = 0        ... same for n=4,5,6 ... all assertions passed
```

`('v',)` never appears next to `('_',)` in that list — the intersection argument, verified rather than asserted.

### (b) Correctness with a strong failure detector S

`S` = strong completeness + weak accuracy. Weak accuracy says: some correct process `p` is never suspected by any process. **Every quorum contains `p`** — the quorum is `P \ suspected_i`, and `p` is in no suspicion set. That is the entire mechanism of the S variant, and it replaces quorum intersection.

**Lemma 1 (a decision propagates to the whole round).** If `Pi` decides `v` in round `r`, then every process that completes round `r` ends with estimate `v`.
*Proof.* `Pi`'s `U = {v}` means every member of its quorum voted `v`; in particular `p` voted `v`. Every other quorum contains `p`, so every other `U` contains `v`. Votes are only `v` or `⊥`, so the other `U` is `{v}` (decide `v`) or `{v,⊥}` (adopt `v`). In neither case does it keep its old estimate. ∎

**Lemma 2 (the lock).** If a decision for `v` occurs in round `r`, then every proposal and every decision in all rounds `r' > r` is `v`.
*Proof.* By induction on the round number. Base: by Lemma 1, every process that enters round `r+1` has `est = v`; the coordinator of `r+1` is such a process (it completed round `r` to reach `r+1`), so it proposes `v`. Step: votes in `r'` are `v` or `⊥`, so a decision in `r'` — which needs `U = {v}` — can only be `v`, and by Lemma 1 every process enters `r'+1` with `est = v`. ∎

**Agreement.** Lemma 2 says all decisions, in every round, carry the same value. That includes decisions by processes that later crash, so the regular and the uniform formulation are both satisfied.

**Validity.** A decided value is the `v` of some coordinator's `PROPOSE`. A coordinator's estimate is either its own proposal or a value it adopted from a previous coordinator's `PROPOSE`. Following that chain backwards terminates at some process's initial proposal in finitely many rounds. So no value is decided that nobody proposed.

**Integrity.** The `while` loop exits on decision and the `DECIDE` handler guards on "not decided".

**Termination with S.** `p` is correct, so in every round it reaches, it answers (its vote is either the proposal or `⊥`). A process waits for `P \ suspected_i`; all its members are either correct and answering, or crashed and eventually permanently suspected (strong completeness), at which point they leave the wait set. So every correct process completes every round. `p` coordinates infinitely many rounds (`c` cycles through all `n` processes). Take a round `r*` coordinated by `p` after all crashed processes are permanently suspected by all correct processes: `p` is alive, is not suspected, so every correct process receives the proposal and votes `v_p`; each waits for `P \ suspected_i`, which now holds only correct processes, all of which voted `v_p`; hence `U = {v_p}` and everyone decides. ∎

Note what S does *not* need: `f < n/2`. The quorum `P \ suspected_i` is not a majority, it is "everything I do not suspect", and accuracy makes that set correct — which is why the paper states `f ≤ n−1` for `S` and only `f < n/2` for `⋄S`.

### (c) Correctness with an eventually strong failure detector ⋄S

`⋄S` = strong completeness + eventual weak accuracy: there is a time `T` after which some correct process `p` is never suspected by any correct process. The two lemmas change justification, not statement.

**Lemmas 1 and 2, again.** Safety is proved without any timing assumption, which is the point of the whole construction. Quorums now have size `⌈(n+1)/2⌉`, so any two intersect; if `Pi` decides `v`, its quorum voted unanimously `v`, and every other quorum contains at least one of those voters, hence contains `v`. Lemma 1 follows, and Lemma 2 is the same induction. Agreement and validity therefore hold even if the detector never stabilises — a false suspicion can only cost liveness, never safety.

**Termination.** After `T` the detector stops suspecting correct processes and (strong completeness) permanently suspects all crashed ones. From then on `suspected_i` contains only crashed processes, so for every correct `i` the set `P \ suspected_i` contains all `n-f` correct processes, and `n-f ≥ ⌈(n+1)/2⌉` holds exactly when `f ≤ ⌊(n-1)/2⌋`, i.e. `f < n/2` (computed; both parities). That is the paper's condition, and it is why this variant needs a majority while the S variant does not: the quorum is now a *chosen* majority of the non-suspected, so it must be able to exist inside the correct set.

Now the round `r*` argument: pick `r*` with `c(r*) = p`, started after `T` and after every correct process has left the round it was in at `T`. Each correct process receives `p`'s proposal (links are reliable, `p` is correct), does not suspect `p`, and so votes `v_p`; each collects a quorum of `⌈(n+1)/2⌉` correct processes, all of which voted `v_p`; `U = {v_p}`; all decide. Processes that are blocked in an earlier round cannot stay blocked: from `T` on they suspect no correct process and there are `n-f ≥ ⌈(n+1)/2⌉` of them, so a quorum is always available and the round completes. ∎

### (d) The S condition with ⋄S: what breaks

The S condition is "wait for everything you do not suspect". Its safety proof in (b) rests on weak accuracy: the never-suspected `p` sits in *every* quorum. `⋄S` promises no such process before `T`, so quorums are no longer guaranteed to intersect at all — they can be disjoint, and they can be small.

**Agreement violation.** `n = 5`, `f = 2` (`f < n/2`, so `⋄S` is admissible). `P1, P2, P3` correct, `P4, P5` crashed. Coordinator of round `r` is `P1`, proposing `v`.

- `P3` suspects `P1, P2, P4, P5` — false for `P1, P2`, permitted before stabilisation — so it votes `⊥` and its wait set is `{P3}` alone. `U = {⊥}`. It keeps its own estimate `w`.
- `P1` suspects `P3, P4, P5` — false for `P3` — so its wait set is `{P1, P2}`, both of which voted `v`. `U = {v}`, `P1` decides `v`.
- The two wait sets `{P1,P2}` and `{P3}` are disjoint, so `P3` never learns that `v` was decided. In rounds `r+1 … r+4` the coordinator is somebody else; `P3` suspects it, votes `⊥`, and its wait set is again `{P3}`.
- In round `r+5` the coordinator is `P3` again. It proposes `w`, its wait set `{P3}` votes `w`, `U = {w}`: **`P3` decides `w`** while `P1` has decided `v`.

`consensus-rounds.py` replays exactly this and prints the decision of each party; the assertion that fails is agreement, not termination. The disjointness is the defect:

```text
=== (3) the 'for S' condition admits disjoint quorums ===
n=5 votes=['v', '_', '_', '_', '_']: |Q(P1)|=1, |Q(P2)|=1, disjoint=True,
U(P1)=['v'], U(P2)=['_']
```

Under `S` this cannot happen: whichever process is suspected, the never-suspected `p` is inside both wait sets. Under `⋄S` the "everything I do not suspect" set can shrink to one process or to none, so a process can complete a round without ever being exposed to the value that was decided — and a stale estimate is all it needs to later impose a second decided value.

The repair is the `⋄S` condition itself: take a *majority* quorum out of what you do not suspect, never "all of it". A majority quorum intersects every other majority quorum regardless of what anyone suspects, which restores Lemma 1; the price is that a process may have to wait instead of rounding its round off, and that waiting is what eventual accuracy and the rotating coordinator pay back.

Two secondary consequences worth stating, because they show the condition and the detector class have to be matched: with the S condition and `⋄S`, a process can also end up with an empty wait set — in which case it blocks forever rather than deciding, a liveness loss on top of the safety one — and the same condition with fewer than a majority of correct processes gives disjoint singletons, i.e. everybody decides its own value. Neither is a bug in the algorithm; both are the condition being used outside the detector class that justifies it.

## 7.2 Leader election from a perfect failure detector P

Interface from the sheet: one event, `<Leader, p>`, with *eventual detection* (either there is no correct process, or some correct process is eventually elected) and *accuracy* (if a process is leader, then all previously elected leaders have crashed). Crash-stop, so a crashed process never returns.

The election is monarchical: rank the processes by identity `1 < 2 < … < n` and elect the lowest-ranked process you do not suspect.

```text
Suspected_i : set, maintained by P          # never contains a live process
leader_i ← ⊥

whenever Suspected_i changes:
    c ← min( P \ Suspected_i )
    if c ≠ leader_i:
        leader_i ← c
        trigger <Leader, c>
```

The algorithm is deliberately four lines. No voting, no rounds, no messages of its own: everything it needs is the detector's state, plus the identity order as the tie-breaker. That is the standard construction, and it is why leader election from `P` is cheap while leader election from `⋄P` (7.3) is a different problem.

**Eventual detection.** Let `p` be the lowest-ranked correct process. Strong accuracy says no correct process is ever suspected, so `p ∈ P \ suspected_i` always; strong completeness says every crashed process is eventually permanently suspected by every correct process. After that time, `P \ suspected_i` is exactly the set of correct processes for every correct `i`, so `c = p`, and each correct process triggers `<Leader, p>`. `p` is correct. If there is no correct process, the property is vacuous.

**Accuracy.** Suppose `Pi` triggers `<Leader, p>`. Then `p = min(P \ suspected_i)`, so every `q < p` is in `suspected_i`; by strong accuracy a suspected process has crashed, so every `q < p` is crashed.

The remaining step is that all *previously elected* leaders have rank below `p`. This is where `P`'s accuracy does a second job: a suspicion is permanent, because a suspected process is crashed (accuracy) and crash-stop means it stays crashed. So `Suspected_i` only grows, and `min(P \ suspected_i)` is therefore non-decreasing over time. Every leader `Pi` has ever emitted has rank `≤ p`, and any leader of strictly smaller rank has been shown to be crashed. ∎

**Where the property is stronger than the algorithm.** The argument above is per process, and the sheet's accuracy is phrased over the global election sequence. Two gaps survive, and it is worth knowing them rather than discovering them in the exam:

- A crash that happens between the detector's last heartbeat and the election cannot be excluded, so a process may emit `<Leader, q>` for a `q` that has already crashed. That is unavoidable for detector-based election — the detector is a hint, and `P` only promises that it is never *wrong*, not that it is *prompt*.
- A slow process that has not yet detected a crash may emit an election with a lower rank than one another process already emitted. Gossiping `<Leader, ·>` (adopt any leader of higher rank you hear about) closes this second gap; the first one is the price of the abstraction.

What makes the construction examinable is not the edge cases but the direction of the argument: **accuracy of the detector gives you "suspected ⇒ crashed", and the rank order converts that into "no live process is ever skipped over".** Remove either and the election loses accuracy.

## 7.3 Eventual leader election from ⋄P

Same interface shape, weaker properties: *eventual accuracy* (after some time every correct process trusts some correct process) and *eventual agreement* (after some time no two correct processes trust different correct processes). The sheet's framing is exact — before stabilisation, leaders may change arbitrarily and different processes may trust different leaders.

The implementation is the same four lines, with the detector swapped:

```text
Suspected_i : set, maintained by ⋄P        # may contain correct processes, finitely often

whenever Suspected_i changes:
    c ← min( P \ suspected_i )
    if c ≠ leader_i:
        leader_i ← c
        trigger <Leader, c>
```

**Eventual accuracy.** After `⋄P`'s stabilisation time `T`, no correct process is suspected by any correct process, and (strong completeness) all crashed ones are permanently suspected. So `P \ suspected_i` is exactly the set of correct processes at every correct `i`, it is non-empty as long as a correct process exists, and `min` of it is a correct process. Every correct process therefore trusts a correct leader from `T` on.

**Eventual agreement.** At the same time, every correct process computes the *same* set, hence the same minimum. All correct processes trust one common correct process, so no two of them trust different correct ones.

**Why the same algorithm needs no change, and what it costs.** Nothing in the code distinguishes `P` from `⋄P`; the difference is entirely in which properties survive. Before `T` a correct process may be suspected, so the minimum can jump up, and then back down when the false suspicion is withdrawn — the leader oscillates and different processes disagree, which is exactly what the two "eventual" clauses allow. Under `P` that backward jump is impossible because suspicions are permanent; under `⋄P` the algorithm *must* be allowed to move back, which is why no monotone guard belongs in this code (it would have been safe but redundant under `P`, and fatal under `⋄P`: a permanently trusted crashed leader).

Note also what the weaker model cannot deliver: 7.2's accuracy, "all previously elected leaders have crashed", is not implementable with `⋄P`. Before stabilisation a process cannot tell "crashed" from "merely suspected", so it can elect a new leader while the old one is alive and correct. That is not an implementation defect — it is the same accuracy-versus-completeness trade that separates `P` from `⋄P` in [[failure-detectors]], moved from the suspicion list to the election.

## 7.4 Paxos

### (a) How many of 7 servers may fail permanently?

A Paxos step needs a quorum of `⌊N/2⌋ + 1` servers. For `N = 7` that is `⌊7/2⌋ + 1 = 3 + 1 = 4` (computed). The service keeps making progress while 4 servers are up, so `7 − 4 = 3` servers may fail permanently.

The number is not a tolerance in the abstract: it is the largest `f` with `N − f ≥ ⌊N/2⌋ + 1`, which is `f ≤ ⌈N/2⌉ − 1`. For `N = 7` that is `f ≤ 3`. Two consequences the deck states explicitly: safety holds despite any number of crashes and recoveries, because two quorums always intersect and a quorum member never forgets what it accepted (it syncs to disk before `ACCEPT`); progress stops as soon as a majority is unavailable. Crash-stop recovery does not help here — a recovering server rejoins with the state it wrote to disk, not with the state it would have had if it never crashed.

### (b) The normal case, in order

Stable leader, no view change, so phase 1 is skipped (the leader already holds the whole view from its `PREPARE`).

1. A client sends a request to the leader. The leader assigns it the next free sequence number `i`.
2. The leader writes its state — including "proposal `i` = value `v`" — to stable storage, **then** sends `PROPOSAL(i, v)` to all servers. The disk write comes first because a recovering leader must not forget a proposal it has already sent.
3. Each server that receives `PROPOSAL(i, v)` for a sequence number it has not already accepted writes `ACCEPT(i, v)` to stable storage, then sends `ACCEPT` back to the leader (in the PSB variant every server answers every other; the leader's own `PROPOSAL` counts as its own `ACCEPT`).
4. A sequence number is **accepted** at a server once it has `⌊N/2⌋ + 1` `ACCEPT`s for it. The leader therefore needs a majority and can learn it has one from the `ACCEPT` messages it collects.
5. Servers execute accepted values **in sequence-number order**. Delivery may arrive out of order — the network reorders — so execution of `i` waits until every `i' < i` is accepted locally. That local rule is what makes "no request executes before its predecessor" hold without any extra protocol.
6. The server(s) send the result to the client. The client takes the reply it needs; with crash faults a single reply is sufficient, which is the `f + 1` output-consolidation number from the lecture.

The one message round that matters is `PROPOSAL` → `ACCEPT` → majority: that is where ordering is fixed. Everything after it is bookkeeping. And the two disk writes are not decoration — they are what lets a recovered server say "I accepted `i` = `v` in view `k`" truthfully when the next `PREPARE` arrives, which is the only reason the later view's leader can avoid proposing a conflicting value.

## Open Questions

- The sheet does not give the consensus algorithm, only names the slide. The reconstruction above follows the published Figure 1; if the lecture's version orders the vote and decision steps differently, the proofs still apply, because they only use (i) one vote per process per round, (ii) quorum intersection, (iii) "no decision without a pure-value quorum".
- 7.1 does not say whether `f` is a parameter of the algorithm or of the model for the `S` variant. The paper's own statement is `f ≤ n−1` for `S`; the reconstruction inherits that, and the course's `f = ⌊(n−1)/2⌋` belongs to `⋄S`.
- 7.2's accuracy property is phrased over the global election sequence while any detector-based algorithm can only enforce it per process (see the two gaps above). Whether the course intends the strict or the chain reading is not stated on the sheet.
- 7.3 does not say what should happen if *no* process is correct; both properties are then vacuous, but the algorithm emits `<Leader, p>` for an arbitrary `p` and the sheet does not discuss whether that is acceptable output.
- 7.4(b) asks only for the normal case, so the exercise never exercises the leader-change path that lecture 7 spends five slides on. Whether an exam question would ask for `PREPARE` / `PREPARE-OK` is unknown.
