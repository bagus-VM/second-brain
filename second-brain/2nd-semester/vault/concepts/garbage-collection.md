---
title: "Garbage Collection"
tags: [concept, virtual-machines, semester-2, garbage-collection, memory-management]
course: "Virtual Machines and Runtime Systems"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[jvm-memory-areas]]", "[[process-memory-layout]]"]
---

## One-line Summary
Garbage collection frees heap chunks the program can no longer reach, and the three classic algorithms — reference counting, mark and sweep, two-space copying — differ in *when* they discover garbage, how much of the heap they touch, and how much space they waste.

## Core Intuition

Manual `free` fails in four ways the deck lists: freeing too early (undefined behaviour), freeing twice, never freeing (a leak that costs performance), and a bad deallocation order that costs time. A collector replaces all four decisions with one question: *can the program still reach this chunk?* Reachability is defined from the root set, not from a count, and that single change is why collectors handle cycles that reference counting cannot.

The classic three are not variants of one idea. Reference counting is eager and local — it reacts to the assignment that drops the last reference, and never looks at the rest of the heap, which is why it cannot see a cycle. Mark and sweep is lazy and global — it walks from the roots and then walks the whole heap. Two-space copying is lazy, global *and* moving — it touches only the reachable data and gets compaction for free, at the price of halving the heap.

Everything else in the chapter (conservative, concurrent, generational) is a way of paying one of those prices more cleverly, not a fourth algorithm. The final slide's cost table is the honest summary: which price you pay depends on how much of the heap is garbage, and with real parameters (Appel: a ≈ 10, b ≈ 3, c ≈ 10) generational collection — copying for the young, mark and sweep for the old — wins.

## Formal Definition / Statement

**Garbage** is a heap chunk that is not reachable from the root set. The **root set** is every program variable that can contain a reference at the moment of collection: global reference variables, reference fields of static attributes, reference locals and operand-stack slots, and registers.

**Reference counting.** Each chunk carries a counter. Allocate → counter 1; store a reference to it in a variable → increment; overwrite a reference → decrement; counter reaches 0 → mark free and recursively free its referents (`recFree`). It is incremental by construction.

**Mark and sweep.** Two passes: mark every chunk reachable from the roots (depth-first), then visit all chunks in memory order and free the unmarked ones. It is one-shot by default. Two bits per chunk suffice: *marked* and *free*.

**Two-space copying.** The heap is split into *from space* (where allocation happens) and *to space*. Collection copies the reachable chunks into to-space, leaving a forwarding pointer in each copied chunk, then scans to-space, fixing pointers and copying anything newly reachable, then swaps the roles of the two spaces. Allocation is a single bump pointer `next`.

**Cost model** (slide 109/109), with `R` = reachable bytes and `H` = heap bytes, garbage = `H − R`:

| collector | instructions per byte of garbage | limit for `H → ∞` |
|---|---|---|
| mark and sweep | `(aR + bH) / (H − R)` | `b` |
| two-space copying | `cR / (½H − R)` | `0` |

With `a ≈ 10`, `b ≈ 3`, `c ≈ 10` and a heap four times the live data, mark and sweep costs about 7.3 instructions per garbage byte, two-space copying about 10.

## Key Properties

- **RC is incremental, local, and cycle-blind.** Its counters are maintained by the mutator, so cost is spread over the program; a cycle keeps its own counters above zero forever. The deck's koan about David Moon is the standard joke: the student who reinvents reference counting is told the same story again.
- **RC has awkward cases.** References disappear implicitly when a block ends, so the compiler must generate decrements; `p = q` needs a null/points-to-heap test on both sides; `recFree` can recurse without bound (stack consumption).
- **M&S needs a root set and type information.** Marking is only correct if it is known which variables and fields hold references — hence the JVM's stack type inference. Naïve DFS also needs unbounded collector stack; pointer reversal (Schorr–Waite, 1967) stores the DFS stack in the chunks via a parent pointer and a per-chunk pointer counter.
- **M&S sweep is expensive when most chunks are garbage**, because it still visits every chunk; it also fragments the heap, so compactification is a separate three-step phase (compute new addresses, update references, move).
- **Two-space copying touches only live data, compacts for free, and wastes half the heap.** The ½H in the cost formula is that waste.
- **Conservative collection** treats every word that could be a reference as one (worst case in C: heap, stack, data, BSS, registers, and code if self-modifying). A two-part test filters: the word must point inside the heap, and to a location that can be a valid pointer in that language. Boehm–Demers–Weiser is the canonical implementation. It is *incomplete*, never unsafe: a random `int` that happens to look like a pointer keeps a chunk alive, and a pointer split into two halves (`p & 0xAAAAAAAA`, `p & 0x55555555`) makes its object invisible.
- **Concurrent collection** (Dijkstra et al., CACM 1978) runs the collector in parallel with the mutator and synchronises only with atomic test-and-set. Three colours — black (visited), gray (reachable, not yet visited), white (unreachable) — and gray is the trick that avoids races: the mutator takes a chunk from the free list only when it holds at least two chunks, and *shades* it (white/gray → gray, black stays black). Two bits encode the colours; the low bit is the gray test, the high bit makes a chunk black. An unreachable chunk is found at the latest in the second collector cycle.
- **Generational collection** exploits the fact that most chunks die young: collect young generations often, old ones rarely. The hard part is finding references *into* the young generation from outside it — remembered lists, card marking (heap divided into 2^k cards, card marked on assignment), or page marking using the OS dirty bit.

## Worked Example

Five chunks plus a root: `root → A`, `A.f1 → B`, `B.f1 → C`, `C.f1 → B`, `D.f1 → E`, `E.f1 → D`, with nothing pointing at `D` and nothing pointing at `E` except each other.

**Reference counting.** `A` = 1 (root), `B` = 2 (`A` + `C`), `C` = 1 (`B`), `D` = 1 (`E`), `E` = 1 (`D`). Dropping the root's reference to `A` frees `A`, which drops `B` to 1 — but `B` and `C` keep each other alive. `D` and `E` were garbage from the start and their counters never reach 0. Two unreachable cycles, zero chunks reclaimed.

**Mark and sweep.** From the roots: `A` marked, `B` marked, `C` marked. `D` and `E` are never visited, so the sweep frees both. The cycle is collected because reachability — not counting — is the criterion.

**Two-space copying.** Copy `A`, then scan it and copy `B`, then scan `B` and copy `C`, then scan `C` and find `B`'s forwarding pointer, so `C.f1` is updated to the new `B`. `D` and `E` are never visited; the collection costs time proportional to the three survivors, and to-space is compacted by construction.

## Common Pitfalls

- **"Reference counting collects garbage."** It collects *unreferenced* objects. A cycle is unreachable and unreclaimed — the single most examinable failure.
- **"Mark and sweep is cheaper when there is little garbage."** True for the mark phase; the sweep still walks every chunk, which is why the cost formula divides by `H − R` and why the limit is `b`, not 0.
- **Forgetting the root set's size.** Stack slots count, registers count, static fields count. A collector that only scans globals frees live objects.
- **Believing conservative collection can be exact.** The two-part test reduces false positives; it cannot eliminate them, and hidden pointers defeat it entirely.
- **Treating generational collection as an algorithm.** It is a policy over collectors: young generation copied, old generation marked and swept, with remembered lists or cards to find cross-generation references.
- **Assuming concurrent means free.** Every mutator store may need a write barrier (shading or card marking); the synchronisation cost moves into the mutator.
- **Ignoring compaction.** Both RC and M&S fragment; a long-running program without compaction degrades even though every allocation succeeds.

## Connections

- [[jvm-memory-areas]] — the root set is the reference slots of stack frames plus static fields; the frame layout decides how cheaply a collector can find them.
- [[java-bytecode]] — stack type inference is the precondition for a *precise* collector and for 64-bit references.
- [[process-memory-layout]] — `malloc`/`free` on the C heap is the manual baseline the four failure modes are measured against.
- [[abstract-interpretation]] — the same type inference that makes verification decidable supplies the collector's pointer map.
- [[runtime-system]] — allocation and collection are runtime-system services, invisible in the source language.
- [[virtual-machines-and-runtime-systems-lecture-4]] — slides 74–109 of the deck.
- [[virtual-machines-and-runtime-systems-exercise-5]] — MiniVM ships `SimpleHeap` and `TwoSpaceHeap`, so the copying collector is the one you can read in code.

## Open Questions

- The deck's concurrent algorithm assumes uniform two-pointer chunks; how a real collector (G1, ZGC, Shenandoah) achieves concurrency with moving objects and region-based heaps is not covered.
- Write barriers are named for generational collection (card marking) and implied for concurrent collection, but their cost is never quantified against the `a`, `b`, `c` constants.
- Whether reference counting can be made complete (trial deletion, cycle detectors) is mentioned only through the koan, not analysed.
- The cost table's constants are Appel 1998 measurements; how far they still hold on current hardware is an open empirical question.
