---
title: "Virtual Machines and Runtime Systems — Lecture 4 Overview (VM taxonomy, the JVM, garbage collection)"
tags: [topic, virtual-machines, semester-2, lecture, jvm, garbage-collection]
course: "Virtual Machines and Runtime Systems"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[virtual-machines-and-runtime-systems-lecture-3]]", "[[virtual-machines-and-runtime-systems-lecture-1]]"]
---

## One-line Summary
A 109-slide deck in three parts: a taxonomy that places every kind of virtual machine on two axes (process vs system, same vs different ISA), a long walk through one high-level-language VM (class file, bytecode, interpreter techniques, type inference, method dispatch), and a complete treatment of garbage collection from reference counting to generational collectors.

## Core Map

```
Lecture 4 — VM taxonomy, the Java VM, garbage collection (s04.pdf, 109 slides)
│
├── 1. Introduction (2–11)                     -> [[virtualization-vs-abstraction]]
│   ├── machine = instruction set + interfaces; process VM vs system VM
│   ├── direct execution (multiprogramming), emulation by interpretation,
│   │   dynamic binary translation, binary optimisation at run time
│   ├── HLL VMs: portability, security, analyzability, reusability, adaptability
│   ├── system VMs: VMM between hardware and OS; whole-system, hosted, codesigned
│   └── taxonomy tree: process/system × same/different ISA
│
├── 2. Virtual machines for high-level languages (13–72)
│   ├── design goals: platform independence, security, simple to interpret,
│   │   efficient to JIT-compile                        -> [[java-bytecode]]
│   ├── class file, constant pool, type descriptors, 202 instructions
│   ├── memory areas, frames, slots                     -> [[jvm-memory-areas]]
│   ├── instruction families: stack, locals, arithmetic, constants, arrays,
│   │   fields, control flow, invokes, returns, allocation
│   ├── interpretation: FDE, code location problem, threaded, predecoding,
│   │   super instructions, stack caching (static/dynamic register counts)
│   ├── type inference = abstract interpretation over stack types
│   └── method calls: vtable, multiple inheritance, interfaces, object layout
│
└── 3. Garbage collection (74–109)               -> [[garbage-collection]]
    ├── why: double free, leak, early free, bad order; mutator and chunks
    ├── reference counting (incremental, cycle-blind)
    ├── mark and sweep (root set, 2 bits, pointer reversal, sweep, compaction)
    ├── two-space copying (forwarding pointers, bump allocation, half the heap)
    ├── conservative (Boehm), concurrent (tri-colour, Dijkstra 1978),
    │   generational (remembered list / card marking / page marking)
    └── cost model: (aR+bH)/(H−R) vs cR/(½H−R); Appel a≈10, b≈3, c≈10
```

## Key Concepts at a Glance

| Page | One-line idea |
|------|---------------|
| [[java-bytecode]] | A typed stack instruction set whose operands are constant-pool indices, verifiable before execution. |
| [[jvm-memory-areas]] | Five areas, frames as locals + operand stack, everything counted in 4-byte slots. |
| [[garbage-collection]] | Three algorithms and the cost model that decides between them. |
| [[abstract-interpretation]] | The frame the stack-type inference is an instance of (Semester 1 page, same idea). |
| [[virtualization-vs-abstraction]] | The process/system VM distinction this lecture re-derives from the ABI/ISA split. |
| [[warren-abstract-machine]] | The previous lecture's implementation machine: a compiler target for Prolog, not an execution target for Java. |

## What the deck actually delivers

The agenda on slide 1 lists three parts. All three are delivered, and the deck runs to the last slide:

| Part | Slides | Delivered |
|---|---|---|
| 1. Introduction: machine definition, process vs system VMs, emulation, binary translation, binary optimisation, HLL VMs, codesigned VMs, taxonomy | 2–11/109 | yes, complete |
| 2. VMs for high-level languages: design goals, JVM class file and bytecode, memory areas, every instruction family, interpretation (FDE, threading, predecoding, super instructions, stack caching), type inference, method calls | 13–72/109 | yes, complete |
| 3. Garbage collection: reference counting, mark and sweep, two-space copying, conservative, concurrent, generational, cost model | 74–109/109 | yes, complete |

The last slide is 109/109: the cost table with the Appel parameters and the conclusion that generational GC (copying for the young generation, mark and sweep for the old) is the practical choice. There is no outlook slide, no exercises slide, and no fourth topic tacked on. Nothing that the agenda promises is missing.

What is missing is everything the agenda never listed:

- **JIT compilation is a column in a table, not a chapter.** Slide 56/109 compares FDE, threaded, direct-threaded and JIT on memory, start-up, performance and portability, and states that a good interpreter is within a factor 3–5 of an optimising JIT. How a JIT works is not taught here.
- **Verification is asserted, not specified.** Slide 18/109 calls load-time bytecode verification the JVM's main achievement; the algorithm (dataflow over stack-map frames) never appears, even though slides 59–64 build exactly the analysis it needs.
- **No class loading, linking or initialization.** The constant pool is described as data, never as something resolved lazily.
- **No exception handling.** The `Code` attribute's exception table is named once (slide 20/109); `athrow`, handler search and unwinding are absent, although lecture 3 covered exceptions in C.
- **No threads or monitors**, although the instruction set has `monitorenter`/`monitorexit` and MiniVM's predecoder emits them (its interpreter does not implement them).
- **No modern collectors.** G1, ZGC, Shenandoah, write-barrier costs and region-based heaps postdate the model given here.

## Where it sits relative to lecture 3

Lecture 3 ended with the Warren Abstract Machine: an abstract machine used as a *compiler target*, chosen because a logic language needs unification, backtracking and a trail. Lecture 4 does not continue that thread; it restarts at the definition level (slide 2/109: a machine is an instruction set plus interfaces) and then spends sixty slides on a single execution target and thirty-six on a single runtime service.

The unity is the course's thesis, stated in [[virtualization-vs-abstraction]]: a VM is an ISA plus an API. The WAM is the ISA of a Prolog implementation; the JVM is the ISA of a portable, verifiable, garbage-collected execution environment; the garbage collector is the runtime service that makes "no explicit `free`" a language guarantee rather than a leak.

## Exam-Relevant Points

1. **The two axes.** Process VM = user ISA + syscalls (the ABI), virtualisation software between OS and process; system VM = full ISA including privileged instructions + hardware interfaces, VMM between hardware and OS. Same ISA vs different ISA gives the four cells of the taxonomy on slide 11/109, with hosted VMs (VMM inside the OS) and codesigned VMs (Transmeta Crusoe: VLIW inside, x86 outside) as the special cases.
2. **Emulation vs dynamic binary translation.** Interpretation is simple and slow; DBT compiles source ISA to target ISA at run time. Binary optimisation uses the same machinery when source and target ISA are equal, because run-time information (actual CPU, profiles) beats compile-time information.
3. **What platform independence costs.** No word width, no registers (hence stack architectures), no object layout, no SIMD — so the JIT has to vectorise, i.e. the VM pays for portability in compilation effort.
4. **The class file.** Magic, version, constant pool, access flags, super class, interfaces, fields, methods, attributes — and the descriptor encoding (`I`, `Ljava/lang/String;`, `[D`, `(…)V`), which is asked about constantly because it appears in every `invoke` argument.
5. **The five invoke instructions and their stack effect** `… [this] arg1…argN → … [result]`; why `invokespecial` exists at all (see [[virtual-machines-and-runtime-systems-exercise-5]], Problem 2).
6. **Interpreter engineering.** FDE loop, code location problem, threading, predecoding, super instructions (frequency-dependent, thousands needed for a 50% instruction reduction), stack caching with static or dynamic register counts, Ertl's rule for when `n` cached values beat `n−1`, overflow handling by extra automaton states.
7. **Type inference is abstract interpretation** and is undecidable without the restriction that the stack state at a code location is path-independent; the payoff is verification, stack caching by register class, 64-bit references and precise GC roots.
8. **Dispatch.** One vtable per class appending overridden methods; multiple inheritance breaks local indices (global indices complicate separate compilation; several vtables make casts address computations); `invokeinterface` needs a search plus a remembered-method cache.
9. **The GC cost model.** `(aR+bH)/(H−R) → b` versus `cR/(½H−R) → 0`: copying wins when little is live, marking wins when most of the heap is live, and generation separation gets both.

## Connections

- [[virtual-machines-and-runtime-systems-lecture-3]] — the previous deck: abstract machines as specification (C) and as compiler target (WAM). This lecture switches to abstract machines as *execution* targets.
- [[virtual-machines-and-runtime-systems-lecture-2]] — C runtime services; garbage collection is the same problem (`malloc`/`free`) solved by removing the programmer.
- [[virtual-machines-and-runtime-systems-lecture-1]] — the process/system VM distinction introduced there is formalised here on slide 2–11.
- [[virtual-machines-and-runtime-systems-exercise-5]] — the sheet that makes the bytecode and frame layout concrete: jasmin programs, `invokespecial`, and a MiniVM to implement.
- [[java-bytecode]], [[jvm-memory-areas]], [[garbage-collection]] — the three concept pages this deck produced.
- [[java-for-software-analysis]] — the reverse-engineering view of the same bytecode: reading class files instead of generating them.

## Open Questions

- **Where does JIT compilation go?** The deck defers it to a comparison table; the exam may still ask for the interpreter/JIT trade-off, which is only one slide deep here.
- **Verification algorithm.** Slides 18 and 58–64 give the *what* (types on the stack are consistent) but not the *how* (stack-map frames, the `StackMapTable` attribute, the split verifier). Unknown whether it is examinable.
- **No lecture date is printed in the deck**; only the exercise sheet's dates (hand-in 26.11.2026, MiniVM part 03.12.2026, discussion 27.11.2026, for Problem 3 04.12.2026 per its heading, 05.12. in the folder name) locate it in the term.
- **The two "12 H" figures on slide 109** are `½H` in the PDF extraction; the cost table's garbage term for two-space copying is `½H − R`, which is also what makes the formula's limit 0. The extraction is unreliable there, the mathematics is not.
- Whether the course will cover containers (the syllabus' fourth block) after this deck is still open — the deck stops at GC.
