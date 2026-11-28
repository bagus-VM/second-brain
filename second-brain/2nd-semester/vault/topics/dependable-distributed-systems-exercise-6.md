---
title: "Dependable Distributed Systems — Exercise 6: Consensus, Failure Detectors and rbcast"
tags: [topic, dependable-distributed-systems, semester-2, exercise, consensus]
course: "Dependable Distributed Systems"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[dependable-distributed-systems-lecture-6]]", "[[consensus]]"]
---

## One-line Summary
Five tasks push the FLP material into practice: consensus with an initial crash, consensus under synchrony, four failure-detector model comparisons, and two attempts to shrink the echo algorithm's O(N²) message cost using a perfect and then an eventually perfect failure detector.

## Core Map

```
Exercise 6 (discussion 2026-11-18)
│
├── 6.1 Consensus with faults
│   ├── (a) one node may crash before the execution starts only
│   └── (b) 6 nodes decide the majority of the first 5 values received: correct?
│       └── [[consensus]]
│
├── 6.2 Consensus in a synchronous model
│   └── simple algorithm for crash-stop faults
│       └── [[synchronous-vs-asynchronous-models]]
│
├── 6.3 Failure detectors: four comparisons
│   ├── (a) perfect vs eventually perfect
│   ├── (b) perfect FD in a partially synchronous model
│   ├── (c) asynchronous model with vs without an eventually weak FD
│   └── (d) synchronous model with vs without an eventually weak FD
│       └── [[failure-detectors]]
│
├── 6.4 A perfect failure detector for rbcast
│   ├── echo algorithm for rbcast costs O(N²) messages
│   └── use the perfect-FD abstraction to cut the message count
│       └── [[reliable-broadcast-and-echo-algorithm]]
│
└── 6.5 An eventually perfect failure detector for rbcast
    ├── replace the perfect FD of 6.4 by an eventually perfect one
    └── impact on correctness, and whether it can be repaired
        └── [[flp-impossibility]]
```

## Key Concepts at a Glance

| Page | What the task exercises |
|------|-------------------------|
| [[consensus]] | The four properties, and how the assumed failure model changes which algorithm is admissible. |
| [[flp-impossibility]] | Task 6.1(a) excludes mid-run crashes by fiat, which is exactly the assumption FLP removes. |
| [[failure-detectors]] | Tasks 6.3(a)–(d): accuracy versus completeness, and detector classes per system model. |
| [[reliable-broadcast-and-echo-algorithm]] | The relay-to-all rule that 6.4 replaces with failure-detector-driven relaying. |
| [[synchronous-vs-asynchronous-models]] | Synchrony supplies the timeout that 6.2 relies on and the asynchronous model of 6.1 denies. |
| [[safety-and-liveness-properties]] | Why a wrong suspicion degrades reliable broadcast to merely mostly correct delivery. |

## Exercise Structure

**6.1 — Consensus with faults.** (a) asks for a simple algorithm in an asynchronous system where a single node may crash *before* the execution starts, with no crash between start and decision; the intended direction is that the participant set is then stable, so the remaining nodes can simply agree among themselves. (b) gives six nodes, reliable asynchronous communication, and the rule "decide the majority of the first five values you receive", asking whether it is correct; the direction is that the decision depends on which five values a node happens to collect, so the question is whether two different five-value subsets can yield different majorities.

**6.2 — Consensus in a synchronous model.** Describe a simple algorithm for a synchronous system with crash-stop faults. The direction is that a known delay bound makes silence detectable, so the algorithm can run in rounds and still terminate when a process crashes — the model 6.1(a) only approximated by assumption.

**6.3 — Failure detectors.** Four comparisons. (a) distinguishes perfect (strong accuracy + strong completeness) from eventually perfect (eventual strong accuracy + strong completeness). (b) asks why a perfect detector is impossible under partial synchrony, the direction being the unknown GST and unknown bounds. (c) contrasts the asynchronous model with and without an eventually weak detector: consensus unsolvable versus solvable, with the detector itself unimplementable in the plain model. (d) does the same for the synchronous model, where timing bounds already give accurate detection and the detector adds nothing.

**6.4 — A perfect failure detector for rbcast.** The sheet recaps why a slow response cannot be told from a fault without timing assumptions, defines the perfect failure detector oracle (all crashes eventually detected, no correct process ever suspected), and asks to modify the echo algorithm so it needs fewer than O(N²) messages. The direction is to relay only to processes not known to have failed, using the oracle as the reason to stop waiting.

**6.5 — An eventually perfect failure detector for rbcast.** The same construction is rerun with an eventually perfect detector. The direction is to analyse what a false suspicion does to all-or-nothing delivery, whether the algorithm stays correct, and what safeguard would restore correctness.

## Exam-Relevant Points

- Task 6.1(a) is a failure-model question in disguise: allowing a crash only before the start removes the crash-versus-slow ambiguity that FLP exploits.
- Task 6.1(b) tests agreement rather than termination — a rule whose input set depends on arrival order can let two nodes decide differently.
- Synchrony is what makes a timeout meaningful; that single fact underpins 6.2 and 6.3(b).
- Accuracy is about not suspecting the innocent (safety), completeness about eventually suspecting the guilty (liveness); say which task needs which.
- ⋄W is a system-model assumption, not an implementation: 6.3(c) contrasts an asynchronous model with one augmented by the detector.
- In a synchronous model an eventually weak detector adds nothing, because strong accuracy and strong completeness already hold.
- Echo-algorithm rbcast relies on every receiver relaying to all before delivering; dropping relays is safe only if the missing peers are demonstrably crashed, which is a statement about the detector's accuracy class.
- An eventually perfect detector permits false suspicions before its stabilisation time, so the reduced rbcast must tolerate or repair a decision made on a wrong suspicion.

## Connections

- [[dependable-distributed-systems-lecture-6]] — supplies the FLP result, the detector definitions and the ⋄S consensus discussion this sheet exercises.
- [[consensus]] — tasks 6.1 and 6.2 are consensus algorithms under two different failure models.
- [[failure-detectors]] — task 6.3 runs through the accuracy/completeness definitions and the class-versus-model question.
- [[reliable-broadcast-and-echo-algorithm]] — tasks 6.4 and 6.5 modify exactly this algorithm's relay rule.
- [[flp-impossibility]] — the crash-versus-slow ambiguity quoted in 6.4 is the informal statement of FLP.
- [[synchronous-vs-asynchronous-models]] and [[safety-and-liveness-properties]] — the timing assumption separating 6.1 from 6.2, and the vocabulary for why a wrong suspicion breaks reliable broadcast.

## Open Questions

- The sheet states no cost model for task 6.4 beyond the echo algorithm's O(N²) message count, so the target complexity of the reduced algorithm is left open.
- The sheet does not say whether the failure detector in 6.4 also covers the broadcaster, so whether 6.4 tolerates a crashing sender is unstated.
- No worked solutions are recorded on this page; the intended answers are developed in the exercise solution note.
