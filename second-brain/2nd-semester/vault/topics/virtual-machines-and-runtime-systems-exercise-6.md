---
title: "Virtual Machines and Runtime Systems — Exercise Sheet 6 Overview (Interpreter Variants, Type Inference)"
tags: [topic, virtual-machines, semester-2, exercise, interpreter, jvm, type-inference]
course: "Virtual Machines and Runtime Systems"
source_count: 3
status: current
last_updated: 2026-12-04
prerequisites: ["[[virtual-machines-and-runtime-systems-lecture-4]]", "[[java-bytecode]]"]
---

## One-line Summary
Sheet 6 has two complementary tasks: remove interpreter overhead by implementing computed-goto threading, predecoded direct threading and two program-specific superinstructions, then use abstract type inference to diagnose and repair a JVM bytecode loop whose initial operand stack and local-variable state are invalid.

## Core Map

```
Exercise Sheet 6 — due 03.12.2026, 18:00; discussion 04.12.2026
│
├── Problem 1 — four interpreter variants             -> [[interpreter-dispatch-techniques]]
│   ├── N=0: fetch-decode-execute with a central switch
│   ├── N=1: computed-goto threading
│   ├── N=2: direct threading with predecoded operands/targets
│   ├── N=3: predecoding plus CstAdd and DupIfNe superinstructions
│   └── time ./interp N 100000000, N=0..3
│       └── implementation and real timings: companion solution note
│
└── Problem 2 — JVM bytecode type inference           -> [[jvm-bytecode-type-inference]]
    ├── entry: operand stack empty; locals 0 and 1 uninitialized
    ├── first iadd: stack underflow (only one int available)
    ├── first iload_0: reads an uninitialized local
    ├── repair: local0 = 0, then push an initial counter before loop
    └── loop head: merge [int], local0=int, local1=uninitialized
                    with [int], local0=int, local1=int
```

## Key Concepts at a Glance

| Page or concept | What the sheet exercises |
|---|---|
| [[interpreter-dispatch-techniques]] | The cost distinction between central switch dispatch, handler-to-handler threading, predecoded direct threading, and fewer dynamic instructions through superinstructions. |
| [[jvm-bytecode-type-inference]] | A flow-sensitive abstraction of operand-stack and local-variable types, including loop fixed points and the special `unknown` state for locals. |
| [[java-bytecode]] | Typed stack effects such as `iadd: … int int → … int`, local loads/stores, method-call arguments, and `ifne`. |
| [[jvm-memory-areas]] | The per-method operand stack and locals whose types are inferred; arguments occupy the first local slots on method entry. |
| [[garbage-collection]] | A consumer of the inferred reference information: precise stack maps identify which frame slots are roots. |
| Stack caching | An orthogonal optimization that keeps top operand-stack values in host registers, reducing stack-memory traffic rather than dispatch count. |

## Exercise Structure

The sheet is due **Thursday, 3 December 2026 at 18:00**, with discussion on **4 December**. Hand-in through the Stud.IP “Submissions” folder is optional. The supplied `Makefile` builds `interp` and `interp.debug` with `g++ -Wall -O3`; the debug build prints the operand stack and next instruction. The first program argument selects implementation 0–3, and the second selects the loop iteration count (default 3).

### Problem 1 — Interpreter implementation

The example program starts with one counter on the operand stack and executes:

```text
loop: Cst -1       ; push -1                         (2 bytes)
      Add          ; replace counter and -1 by sum   (1 byte)
      Dup          ; retain a copy for the next test (1 byte)
      IfNe -6      ; pop test copy; branch to loop   (2 bytes)
      Stop
```

The branch base is the instruction after `IfNe`, at byte offset 6; adding `-6` therefore targets byte offset 0. Each nonzero iteration executes four bytecode instructions before the branch repeats the sequence.

- **(a) `Threaded`:** use a computed-goto jump table indexed by opcode. Each instruction handler jumps directly to the next handler instead of returning to a central switch.
- **(b) `DirectThreaded`:** predecode every instruction into the supplied internal representation: an implementation pointer plus an immediate constant or a resolved jump target. Execution still performs one indirect dispatch per instruction, but no longer decodes bytecode operands and branch offsets each time.
- **(c) `SuperDirectThreaded`:** recognize `Cst -1; Add` as **CstAdd** (`… x → … x−1`) and `Dup; IfNe` as **DupIfNe** (`… x → … x`, branching on `x`). Predecoding replaces both pairs, reducing the loop from **four dynamic instructions to two per iteration**.
- **(d) Timing:** run `time ./interp N 100000000` for `N = 0,1,2,3`. Here `N` selects the implementation; the second argument fixes the workload at 100,000,000 iterations. The completed implementation and the real timings are in the companion solution note: medians 0.339 s (FDE), 0.312 s (threaded), 0.164 s (direct threaded), 0.126 s (superinstructions).

### Problem 2 — Type inference and repair

The analysis starts with `stack = []`, `local0 = uninitialized`, and `local1 = uninitialized`:

1. `bipush -1` produces `[int]`, so the following `iadd` has only one operand. Its required shape is `… int int → … int`; inference therefore reports **operand-stack underflow at loop entry**.
2. Supplying only a counter would expose a second error: the later `iload_0` reads a local that is still uninitialized on the first iteration.
3. The required prefix initializes the accumulator and supplies the loop-carried counter, for example `iconst_0; istore_0; bipush 10`. The constant 10 is only an example; its value is irrelevant to the types.

At the loop head, the first-entry state is `([int]; local0=int, local1=uninitialized)`. The back edge from `ifne` has `([int]; local0=int, local1=int)`. Their merge keeps stack height/type `[int]` and `local0=int`, while local 1 becomes `unknown` (uninitialized on one incoming path). This is a legal loss of local-variable precision, not an `int` type clash; `istore_1` establishes `local1=int` before the body loads it. The later `iload_0` is also safe because the prefix initializes local 0 on every entry path.

## Exam-Relevant Points

1. **Name the removed work precisely.** Threading removes the central dispatch loop/switch; direct threading additionally removes repeated bytecode and operand decoding; superinstructions reduce the dynamic instruction count itself.
2. **Predecoding is not free.** It moves decoding and branch-target resolution to startup and needs storage for the decoded program, but repeated loop execution reuses that work.
3. **Know the example's stack effects.** CstAdd maps `… x → … x−1`; DupIfNe preserves one copy while testing the other. Four executed instructions become two, not zero.
4. **Do not confuse the timing argument.** In `time ./interp N 100000000`, `N=0..3` is the implementation selector, not the iteration count.
5. **Distinguish stack and local merges.** Stack height and slot types must agree at a join; a local with incompatible incoming states can become `unknown`, and reading it then fails.
6. **Uninitialized is not zero.** A local becomes usable only after an explicit store or through a known method-argument slot.
7. **Know why inference matters.** Verification prevents an `int` from being treated as a reference, while GC and stack caching consume the resulting reference/register-class information.

## Connections

- [[virtual-machines-and-runtime-systems-lecture-4]] — interpretation, superinstructions, stack caching, and type inference on slides 40–64.
- [[interpreter-dispatch-techniques]] — the four execution strategies and the sheet's four-to-two-instruction worked example.
- [[jvm-bytecode-type-inference]] — transfer functions, fixed-point merging, the exact failure, and the repair.
- [[java-bytecode]] and [[jvm-memory-areas]] — the typed instruction semantics and frame state used by Problem 2.
- [[virtual-machines-and-runtime-systems-exercise-5]] — the preceding bytecode/MiniVM sheet, including another use of stack-type information for precise GC roots.
- `2nd-semester/raw/lectures/Virtual Machine and Runtime System/Ubung/Sheet_06_Interpreter_Variants,_Type_Inference-_discussion_on_December_04/` — the sheet, C++ skeleton, and Makefile.

## Open Questions

- **Which variant is fastest here?** Measured on this host: direct threaded with the two
  superinstructions (median 0.126 s), then direct threaded (0.164 s), threaded (0.312 s) and FDE
  (0.339 s). The traces of FDE, threaded and direct threaded are byte-identical; the
  superinstruction trace is shorter and ends in the same state.
- **How general should the superinstruction set be?** CstAdd and DupIfNe are deliberately specific to this loop; other programs have different frequent pairs and may need a much larger set for the same reduction.
- **How much does predecoding cost?** The 100,000,000-iteration run emphasizes steady-state execution; short programs can weigh startup decoding and memory more heavily.
- **What does the full JVM verifier add?** The sheet does not discuss class-file `StackMapTable` attributes, exception-handler merges, or reference-type hierarchy details; its small example isolates the core stack/local analysis.