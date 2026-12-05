---
title: "Interpreter Dispatch Techniques"
tags: [concept, virtual-machines, semester-2, interpreter, bytecode, performance]
course: "Virtual Machines and Runtime Systems"
source_count: 4
status: current
last_updated: 2026-12-04
prerequisites: ["[[virtual-machines-and-runtime-systems-lecture-4]]", "[[java-bytecode]]"]
---

## One-line Summary
Fetch-decode-execute interpretation, computed-goto threading, direct threading with predecoding, and superinstructions attack different parts of interpreter overhead: central dispatch, repeated instruction decoding, and the number of dynamically executed instructions respectively—without generating native machine code.

## Core Intuition

An interpreter spends time on two different activities: performing the operation meant by a bytecode instruction and finding/preparing the next operation. The second activity is pure dispatch overhead. A central `switch` makes that overhead easy to see: every instruction returns control to the same loop, which fetches and decodes the next opcode.

Threading shortens that path by jumping directly from one instruction's emulation code to the next. Direct threading goes further by decoding the program once into an internal array whose entries already contain emulation addresses and operands. Superinstructions change a different dimension: they make one emulation routine do the work of a frequent sequence, so there are fewer instructions to dispatch at all.

These optimizations are complementary, not synonyms. A direct-threaded interpreter can still execute one dispatch per original bytecode instruction, and a superinstruction interpreter still needs a dispatch mechanism. Their benefit must also be weighed against predecoding time, table memory, indirect-branch behavior, and the fact that the actual operation (arithmetic, stack traffic, or a taken branch) remains.

## Formal Definition / Statement

For a bytecode program with instruction pointer `ip`, the four variants can be stated as follows:

1. **Fetch-decode-execute (FDE).** Repeatedly fetch the opcode at `ip`, advance over its inline operands, select a `case` in a central switch, execute it, and return to the loop. Every dynamic execution repeats opcode selection and operand extraction.
2. **Threaded interpretation with computed gotos.** Keep a table mapping each opcode to the address of its handler label. The initial dispatch and the end of every handler use an indirect computed goto to enter the next handler. GNU C/C++ label addresses (`&&label`) and `goto *pointer` provide the mechanism used by the sheet's skeleton; this is a compiler extension, not standard C++.
3. **Direct threaded interpretation with predecoding.** Before execution, translate bytecode into entries containing an implementation pointer and decoded data such as a constant, offset, or resolved target. Execution follows a current-entry pointer and dispatches through `entry->impl`. Decoding happens once per static instruction rather than once per dynamic execution.
4. **Superinstructions.** During predecoding, replace selected instruction sequences with entries for combined emulation routines. A superinstruction has the same net stack and control-flow effect as the sequence it replaces, but consumes one dispatch instead of several.

The lecture's **code-location problem** is the prerequisite for reliable predecoding: instruction starts and jump targets must be known, without self-modifying code or undiscoverable computed targets. The sheet's tiny bytecode format satisfies that condition trivially.

## Key Properties

| Technique | Mechanism | Work removed | Work that remains or is added |
|---|---|---|---|
| FDE switch | Central fetch, decode, `switch`, execute loop | Baseline; no dispatch stage removed | Opcode decode and operand extraction on every execution; return to the central loop after every instruction |
| Computed-goto threading | Opcode-indexed handler table; handler jumps directly to handler | Central switch and loop-back control path | Opcode fetch/table lookup, runtime operand decode, one indirect dispatch per instruction |
| Direct threading | Predecoded implementation pointers, operands, and targets | Repeated bytecode/operand/branch-target decoding in steady state | One indirect dispatch per instruction; startup decoding and decoded-program storage |
| Superinstructions | Predecode-time replacement of frequent sequences | Dynamic instruction executions and their associated dispatches | Dispatch for each superinstruction; pattern-matching/predecode cost and more handler code |

**Why this is not JIT compilation.** All four variants execute handwritten C++ emulation routines. Threading changes control flow among those routines; predecoding changes the representation they consume; superinstructions merge some routines. None selects host instructions, allocates host registers for guest values, emits executable memory, or translates the guest program into the host ISA. A JIT performs that translation, usually with profiling and optimization. A predecoded entry is interpreter data, not generated machine code.

**Relation to stack caching.** Stack caching keeps one or more top-of-stack values in host-side registers or local variables, reducing operand-stack memory accesses and top-of-stack pointer updates. It does **not** by itself reduce the number of guest instructions or dispatches. Superinstructions reduce the latter but can still perform naïve stack manipulation internally. The optimizations are therefore orthogonal and can be combined: a superinstruction may also use a stack-cached representation.

**Performance is workload-dependent.** A tight loop makes predecoding and dispatch differences visible, while superinstruction coverage depends on the program. The sheet's timing protocol uses `time ./interp N 100000000` for implementation selectors `N=0,1,2,3`; actual measurements belong to the companion solution note, not to this concept page.

## Worked Example

The sheet's loop has the following static layout:

| Byte offset | Instruction | Bytes | Stack effect |
|---:|---|---:|---|
| 0 | `Cst -1` | 2 | `… x → … x −1` |
| 2 | `Add` | 1 | `… a b → … a+b` |
| 3 | `Dup` | 1 | `… x → … x x` |
| 4 | `IfNe -6` | 2 | `… x → …`; jump if `x != 0` |
| 6 | `Stop` | 1 | terminate |

`IfNe`'s offset is relative to the following instruction at offset 6, so `6 + (-6) = 0`: the target is the `Cst`. Main supplies the initial counter before calling the interpreter, and every iteration executes `Cst`, `Add`, `Dup`, and `IfNe`—**four dynamic instructions**.

- **FDE:** executes the central switch four times per iteration and reads the `-1` and `-6` operands each time.
- **Threaded:** still reads those operands, but each handler jumps directly to the next handler; the `IfNe` handler jumps back to the `Cst` handler when appropriate.
- **Direct threaded:** predecoding stores `-1` with the Cst entry and resolves the IfNe target to the decoded Cst entry. The hot loop follows implementation pointers and decoded data.
- **Superinstructions:** predecoding recognizes two pairs:
  - **CstAdd** replaces `Cst -1; Add`, with net effect `… x → … x−1`;
  - **DupIfNe(target)** replaces `Dup; IfNe -6`, preserving one copy while testing the other and branching to the decoded loop head.

The loop now executes **two dynamic instructions per iteration**, a 50% reduction in instruction/dispatch count for this loop. That does not promise a 50% runtime reduction: the superinstructions still perform arithmetic, stack updates, and a conditional branch.

## Common Pitfalls

- **“Threaded” does not mean operating-system threads.** It means the control path is threaded through instruction handlers.
- **Computed goto and direct threading are not identical.** The former supplies handler-to-handler dispatch; the latter additionally uses a predecoded representation.
- **Predecoding does not eliminate dispatch.** Direct threading still needs an indirect jump for every decoded instruction.
- **Superinstructions do not merely make handlers longer for free.** Their sequences must be frequent enough to repay extra code and predecode complexity; two special cases do not generalize to every program.
- **The example fusions are operand-specific.** `CstAdd` as described means `Cst -1; Add`; fusing an arbitrary constant requires storing that constant in the superinstruction entry.
- **DupIfNe must preserve the stack exactly.** Removing the duplicate entirely would lose the loop-carried counter even though the branch condition might look correct.
- **Fewer instructions is not the same as proportionally less time.** Memory access, branch prediction, arithmetic, startup cost, and host compiler optimization still matter.
- **Computed goto is non-portable C++.** It relies on the GNU extension accepted by the Makefile's `g++`; standard C++ has no label-address operator.

## Connections

- [[virtual-machines-and-runtime-systems-exercise-6]] — the implementation tasks, timing protocol, and exact Cst/Add/Dup/IfNe loop.
- [[virtual-machines-and-runtime-systems-lecture-4]] — slides 40–56 cover FDE, code location, threading, predecoding, superinstructions, stack caching, and the JIT comparison.
- [[java-bytecode]] — the typed stack-machine instruction model that these interpreter techniques execute.
- [[virtual-machines-and-runtime-systems-exercise-5]] — MiniVM's predecoder is another example of moving bytecode decoding out of the execution loop.
- [[jvm-bytecode-type-inference]] — supplies type/register-class information needed by sophisticated stack caching and by verification/GC.

## Open Questions

- The ranking of the four variants on this host is unknown until the required timings are measured; dispatch count alone cannot predict it.
- The sheet's superinstructions are tailored to one loop. A production interpreter would need profile or static-frequency evidence to choose a useful set.
- The skeleton does not quantify predecode memory overhead, indirect-branch mispredictions, or interaction with the host compiler's optimization.
- Combining these handlers with static or dynamic stack caching would require a separate design for register fill states and spills; the sheet only asks for the dispatch variants.