---
title: "Failure Detectors"
tags: [concept, dependable-distributed-systems, semester-2, distributed-algorithms]
course: "Dependable Distributed Systems"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[consensus]]", "[[synchronous-vs-asynchronous-models]]", "[[failure-models]]"]
---

## One-line Summary
A failure detector is a distributed oracle that reports suspicions of crashes; the Chandra&Toueg hierarchy grades detectors by accuracy and completeness, and its weakest class, ⋄W, still makes consensus solvable in an asynchronous system that has it.

## Core Intuition
Inside one computer, detection can be treated as reliable — self-checking routines, guardian components and watchdogs verify a component without outside help — though temporal problems can still hurt accuracy. Across a network, the only evidence is missing traffic, which is ambiguous: the channel may have dropped the messages, or the remote process may merely be slow. A failure detector is therefore a hint oracle, not a truth oracle: a local module on each node that talks to its peers over the network and outputs "I suspect p" or "I trust p". The theory prices those hints: how often may a detector be wrong, and how long may it stay silent about a real crash?

## Formal Definition / Statement
A failure detector (FD) is a distributed oracle providing hints of failure; here failure means crash. It is realised as local modules that communicate over the network. The elementary mechanism is ping (typically ICMP echo-request/echo-reply), which yields only a suspicion.

Mechanism families:
- **Heartbeat.** The observed component periodically and spontaneously sends "I'm alive" messages; when they are missing, it is considered failed.
- **Probe.** The FD sends a probe and the observed component replies with an "I'm alive" message.

Properties, quoted from the slides:
- **Strong Accuracy** — a safety requirement: no correct process is ever considered failed.
- **Strong Completeness** — a liveness requirement: a failure must eventually be detected by every correct process.
- **Perfect detector (P)** — strong accuracy plus strong completeness; implementable only with synchronous perfect channels, i.e. a reliable link (no loss, no duplication, no spurious messages) plus an upper bound on communication delay.
- **Weak Accuracy** — at least one correct process is never suspected.
- **Weak Completeness** — eventually every crashed process is permanently suspected by at least one correct process.
- **Eventual Strong Accuracy** — there is a time after which all correct processes are never considered failed by any correct process.
- **Eventual Weak Accuracy** — there is a time after which some correct process is never considered failed by any correct process.
- **⋄W** — the weakest detector: eventual weak accuracy plus weak completeness.

Chandra and Toueg's hierarchy of unreliable failure detectors (*J. ACM* 43(2):225–267, 1996); ⋄ stands for "eventually":

| Completeness ↓ / Accuracy → | Strong | Weak | Eventually strong | Eventually weak |
|---|---|---|---|---|
| **Strong** | Perfect **P** | Strong **S** | Eventually perfect **⋄P** | Eventually strong **⋄S** |
| **Weak** | **Q** | Weak **W** | **⋄Q** | Eventually weak **⋄W** |

Consensus with ⋄S uses the four standard properties: **Termination** (every correct process eventually decides some value), **Agreement** (no two correct processes decide different values v, v′), **Validity** (a decided value was previously proposed by some process), **Integrity** (no process decides twice). The referenced algorithm is Mostefaoui & Raynal 99, threshold f = ⌊(n − 1)/2⌋.

## Key Properties
- Mild channel imperfection is fixable: if a channel makes at most k omissions, retransmitting each heartbeat k + 1 times yields a perfect channel.
- Unbounded channel faults and asynchrony are not fixable: a missing heartbeat then has two causes, a crash or an extremely slow sender, so perfect failure detection cannot be implemented asynchronously — and the Internet "is" asynchronous in practice.
- Even weak accuracy is impossible asynchronously, which is why the eventual variants exist.
- Adding an eventual detector leaves the pure asynchronous model behind: the slides say ⋄W is not implementable in it. Consensus with an eventually weak FD was proved by Chandra, Hadzilacos and Toueg.
- With crash faults, strong completeness is trivially obtainable from weak completeness, so ⋄S is basically the same as ⋄W. A ⋄P detector under partial synchrony also implements ⋄W and ⋄S.
- The partial-synchrony model used: for every run S there is a Global Stabilization Time (GST) after which bounds on relative process speeds and communication delays hold, with both GST and the bounds unknown; reliable channels; crash faults — the slides call it a reasonable model of a real network.
- Threshold f = ⌊(n − 1)/2⌋ tolerates f faulty nodes (computed: f = 2 for n = 5 and for n = 6), i.e. a majority of correct processes.

## Worked Example
Implementing a ⋄P detector under partial synchrony. Every correct process heartbeats to all others, and each observer keeps one timeout per monitored process, starting small and increasing it whenever a suspicion turns out to be false. Before GST the timeouts still produce mistakes, which ⋄P allows. After GST the bounds hold, so the timeouts have grown past the real delays and stop firing: no correct process is suspected any more, which is eventual strong accuracy. A crashed process never supplies the "still alive" evidence that would slacken its timeout, so it stays permanently suspected — strong completeness.

## Common Pitfalls
- Strong accuracy alone says "never suspect the innocent"; it does not require detecting crashes at all — that is completeness.
- A perfect detector needs synchronous perfect channels: reliability and a delay bound together. A lossless channel with unbounded latency is not enough.
- ⋄W and ⋄S are properties of the system model, not artifacts an implementation can manufacture; they are not implementable in pure asynchrony.
- ⋄P is not strictly stronger than P: it may make arbitrarily many wrong suspicions before its stabilisation time.

## Connections
- [[consensus]] — the hierarchy exists to characterise when consensus becomes solvable, and the ⋄S algorithm must establish the four consensus properties.
- [[flp-impossibility]] — FLP says pure asynchrony plus crashes is hopeless; a failure detector changes the model and escapes the result.
- [[synchronous-vs-asynchronous-models]] — accuracy and completeness only mean something relative to timing assumptions, and GST is the partially synchronous middle ground.
- [[safety-and-liveness-properties]] — accuracy is safety, completeness is liveness.
- [[dependable-distributed-systems-lecture-6]] and [[dependable-distributed-systems-exercise-6]] — where these definitions appear and where task 6.3 compares the classes across models.

## Open Questions
- Slides 30 and 33 are figures: the extracted text gives no timeout algorithm for ⋄P and no pseudocode for the ⋄S consensus algorithm, so the worked example is reconstructed from the surrounding prose.
- The lecture outline promises a "Use-Cases" section that the extracted slides do not contain.
