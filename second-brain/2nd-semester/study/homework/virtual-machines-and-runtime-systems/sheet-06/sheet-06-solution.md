---
title: "Virtual Machines and Runtime Systems — Exercise 6 Solution"
tags: [homework, virtual-machines, semester-2, exercise, interpreters, type-inference]
course: "Virtual Machines and Runtime Systems"
source_count: 3
status: current
last_updated: 2026-12-04
prerequisites: ["[[interpreter-dispatch-techniques]]", "[[jvm-bytecode-type-inference]]", "[[java-bytecode]]", "[[virtual-machines-and-runtime-systems-lecture-4]]"]
---

# Exercise Sheet 6 — Worked Solution

Due 03.12.2026 18:00, discussion 04.12.2026. Problem 1 is implemented and **run** on this Linux
host with `g++ 16.2.1`; Problem 2 is hand-derived because there is no JDK here. The companion
overview is [[virtual-machines-and-runtime-systems-exercise-6]].

Artifacts in this folder:

- `interp-solution.cc` — the completed FDE, threaded, direct-threaded and superinstruction
  interpreters;
- `Makefile` — builds `interp` and `interp.debug`;
- `output-sheet-06.txt` — the real trace comparison and timings quoted below.

---

## Problem 1 — Interpreter Implementation

### (a) Threaded interpreter

The dispatch loop is replaced by a jump table of label addresses and a computed `goto`:

```cpp
void *impls[] = { &&cst, &&dup, &&add, &&ifne, &&stop };
int ip = 0;
goto *impls[codes[ip++]];
```

Every instruction ends with `goto *impls[codes[ip++]]`. The semantics are exactly the FDE loop's
semantics, including the relative `IfNe` offset: after fetching the offset, `ip` points at the next
instruction, so `ip += offset` is the same operation as in the skeleton.

### (b) Direct threaded interpreter

Predecoding removes the byte-level fetch and the opcode decode from the execution loop. The
implementation makes two passes over the byte array:

1. record the byte offset of every instruction (`offsets[]`);
2. fill `instrs[]` with the implementation pointer and either the `Cst` constant or, for `IfNe`,
   a pointer to the target instruction.

The target pointer is computed as `ip_after_operand + offset` and then translated from a byte
offset to an instruction index through `offsets[]`. Execution becomes

```cpp
push(current->val); ++current; goto *current->impl;       // Cst
if (pop() != 0) current = current->target; else ++current;
                                                          // IfNe
goto *current->impl;
```

### (c) Superinstructions

The example loop is `Cst -1; Add; Dup; IfNe -6; Stop`, four instructions per iteration. Two
fusions cover it:

| Superinstruction | Replaces | Effect |
|---|---|---|
| `CstAdd` | `Cst -1; Add` | `top() -= 1` |
| `DupIfNe` | `Dup; IfNe offset` | branch on `top()` without changing the stack |

`DupIfNe` is the subtle one. `Dup` leaves `[v, v]`; `IfNe` pops one copy and branches on it, so
the net stack effect is `[v] → [v]` and the branch condition is the old top. The implementation
therefore tests `top()` and leaves it in place.

The predecoder first decodes the original instructions, fuses those two pairs, and then remaps the
original byte offsets to the compressed instruction array. The loop shrinks from four instructions
per iteration to **two** (`CstAdd`, `DupIfNe`).

### (d) Correctness and measured performance

The debug builds print the operand stack before every instruction. For an initial counter of 2:

- FDE, threaded and direct threaded produce **byte-identical traces**;
- the superinstruction trace is shorter and ends with the same stack (`0` before `Stop`).

Real timings for `interp N 100000000`, three runs per variant, on this host (seconds, lower is
better):

| N | Variant | Run 1 | Run 2 | Run 3 | Median |
|---|---|---|---|---|---|
| 0 | fetch-decode-execute | 0.340 | 0.339 | 0.333 | 0.339 |
| 1 | threaded | 0.313 | 0.311 | 0.312 | 0.312 |
| 2 | direct threaded | 0.164 | 0.171 | 0.164 | 0.164 |
| 3 | direct threaded + superinstructions | 0.133 | 0.126 | 0.126 | 0.126 |

So threading alone is a small win (about 1.09×), predecoding roughly doubles throughput (about
2.07×), and the two superinstructions reach about 2.69× the FDE speed. This is one machine and one
compiler at `-O3`; the absolute numbers are not portable, but the ordering is the expected one:
each step removes work from the hot loop. The superinstruction variant also executes half as many
dispatches, which is why its gain exceeds the direct-threaded gain.

---

## Problem 2 — Type Inference

### The error

The method starts with an empty operand stack and uninitialized locals. Type inference finds two
independent violations:

1. The first `iadd` needs **two** `int` values, but `bipush -1` has put only one on the stack.
   This is a stack underflow.
2. `iload_0` reads local 0 before any instruction has written it. Its type is `⊥`
   (uninitialized), not `int`.

There is also a control-flow consequence: the back edge arrives at `loop` with one value on the
stack, while the initial fall-through arrives with zero. A verifier cannot merge those two stack
heights, so the loop head itself is ill-typed.

### The repair

Initialize the accumulator in local 0 and supply the initial counter on the stack. With a concrete
initial value of 5:

```text
        iconst_0          // local0 = 0 (sum)
        istore_0
        bipush 5          // initial counter on the operand stack
loop:
        bipush -1
        iadd
        istore_1
        getstatic java/lang/System/out Ljava/io/PrintStream;
        iload_1
        invokevirtual java/io/PrintStream/println(I)V
        iload_1
        dup
        iload_0
        iadd
        istore_0
        dup
        ifne loop
        iload_0
        ireturn
```

Both initializations are necessary: adding only `bipush 5` fixes the underflow but leaves
`iload_0` uninitialized; adding only `iconst_0/istore_0` leaves the `iadd` underflow.

### Type inference after the repair

Locals are shown as `(local0, local1)`, stack bottom-to-top. `PS` abbreviates the
`java/io/PrintStream` reference.

| Instruction | Operand stack | Locals |
|---|---|---|
| method entry | `[]` | `(⊥, ⊥)` |
| `iconst_0` | `[int]` | `(⊥, ⊥)` |
| `istore_0` | `[]` | `(int, ⊥)` |
| `bipush 5` | `[int]` | `(int, ⊥)` |
| `loop:` merged head | `[int]` | `(int, int)` |
| `bipush -1` | `[int, int]` | `(int, int)` |
| `iadd` | `[int]` | `(int, int)` |
| `istore_1` | `[]` | `(int, int)` |
| `getstatic out` | `[PS]` | `(int, int)` |
| `iload_1` | `[PS, int]` | `(int, int)` |
| `invokevirtual println(I)V` | `[]` | `(int, int)` |
| `iload_1` | `[int]` | `(int, int)` |
| `dup` | `[int, int]` | `(int, int)` |
| `iload_0` | `[int, int, int]` | `(int, int)` |
| `iadd` | `[int, int]` | `(int, int)` |
| `istore_0` | `[int]` | `(int, int)` |
| `dup` | `[int, int]` | `(int, int)` |
| `ifne loop` (taken) | `[int]` | `(int, int)` → back edge |
| `ifne loop` (not taken) | `[int]` | `(int, int)` |
| `iload_0` | `[int, int]` | `(int, int)` |
| `ireturn` | returns `int` | `(int, int)` |

The loop-head merge is now legal: the first entry has stack `[int]` and locals `(int, ⊥)`, the
back edge has stack `[int]` and locals `(int, int)`, and joining `⊥` with `int` gives `int`. The
stack height is one on both incoming edges.

Semantically, with initial counter `n`, the loop prints `n−1, n−2, …, 0` and accumulates those
values in local 0, so `ireturn` returns `n(n−1)/2`. For `n = 5` it prints `4 3 2 1 0` and returns
`10`. This is a hand-derived result; no JVM was available to execute it.