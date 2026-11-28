---
title: "Virtual Machines and Runtime Systems — Exercise Sheet 5 Overview (Java bytecode, invokespecial, MiniVM)"
tags: [topic, virtual-machines, semester-2, exercise, java, bytecode, garbage-collection]
course: "Virtual Machines and Runtime Systems"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[java-bytecode]]", "[[jvm-memory-areas]]"]
---

## One-line Summary
Three problems that all sit on the same object: write a real Java bytecode program by hand (a sieve in jasmin), explain why `invokespecial` is not `invokevirtual` and what changed between JDK 1.0 and 1.1, and implement enough of a 200-line JVM interpreter to run `Print42` and `SumUp` on class files produced elsewhere.

## Core Map

```
Exercise Sheet 5 (05.pdf) — due 26.11.2026, MiniVM part 03.12.2026, 18:00
│
├── Problem 1 — sieve of Eratosthenes in jasmin              -> [[java-bytecode]]
│   ├── read n = Integer.parseInt(args[0])
│   ├── A = new boolean[n+1]  (zero-filled = "not prime")
│   ├── for p = 2..n: if !A[p] { print p; mark 2p, 3p, ... <= n }
│   └── shipped: SumUp.j (1..100) and Solution/Primes.j (the reference)
│
├── Problem 2 — invokespecial
│   ├── (a) why a dedicated instruction: constructor / private / super
│   │       calls must not be dispatched dynamically
│   └── (b) JDK 1.0 invokenonvirtual A/f()V breaks when B later gains f();
│           invokespecial selects from the caller's direct superclass
│           at run time (ACC_SUPER decides which semantics)
│
└── Problem 3 — MiniVM                                       -> [[jvm-memory-areas]]
    ├── skeleton: predecoder, class loader, heap, GC, vtable — interpreter stubbed
    ├── implement execute() cases for Print42 and SumUp
    ├── implement startMethod() / returnFromMethod() consistent with walkUpStack()
    └── frame: [locals][ret addr][caller Method*][operand stack]
        -> study/homework/virtual-machines-and-runtime-systems/sheet-05/
```

## Key Concepts at a Glance

| Page | What the sheet exercises |
|------|--------------------------|
| [[java-bytecode]] | The instructions the three `.j` programs use: `aload`/`astore`/`aaload`, `arraylength`, `newarray`, `baload`/`bastore`, `iinc`, `dup`, `getstatic`, the `invoke*` family. |
| [[jvm-memory-areas]] | The frame layout `startMethod` has to build and `walkUpStack` already assumes. |
| [[garbage-collection]] | MiniVM ships `SimpleHeap` and `TwoSpaceHeap`; the copying collector is the lecture's algorithm in C++. |
| [[abstract-interpretation]] | MiniVM's `Method::inferStackTypes` is the deck's type inference, and `getRoots` needs it. |
| [[exception-handling-implementation]] | `throwException` is stubbed the same way `execute` is; unwinding is the same stack walk. |

## The Sheet

*"Exercise Sheet 5 (Java Byte Code, MiniVM)"*, Dr. Armin Größlinger, WS 2026/27. Printed facts:

- **Due Thursday, November 26, 2026, 18:00**; the **MiniVM problem is due December 3, 2026**, 18:00.
- **Discussion dates disagree in the source**: the footer says discussion on November 27, 2026 and introduction of MiniVM on November 27; Problem 3's heading says introduction on Nov. 27, **discussion on December 04**; the folder name says November 27/December 5. Three dates, none reconciled in the text — treat 27.11. as the first session and 04.12.–05.12. as the MiniVM session.
- Hand-in is **optional**, via the "Submissions" folder in Stud.IP.
- jasmin is available in the CIP pool as `/home/groessli/bin/jasmin`; Debian/Ubuntu package `jasmin-sable`.
- Instruction reference: `https://jasmin.sourceforge.net/instructions.html` and the Wikipedia bytecode listing (stack effect per instruction).
- MiniVM is built with cmake: two directories `build` and `install`, then `cmake -DCMAKE_INSTALL_PREFIX=.../install .../minivm`, `make install`.
- MiniVM's class path is `install/lib/classlib`, `install/lib/tests` and `.`; `minivm [-l interp] CLASSNAME`; `-l interp` logs the interpreter.
- The class library is Java source compiled by cmake (`find_package(Java REQUIRED)`, `add_jar`), so the build needs a JDK as well as a C++ compiler.

## Problem 1 — the sieve

**The task.** Read `n` from `args[0]` with `Integer.parseInt`, allocate `boolean[n+1]` (zero-filled, so `false` = "not marked"), then for `p = 2 … n`: if `A[p]` is false, print `p` and set every multiple `2p, 3p, …` inside the array to `true`.

**The shipped reference** (`Solution/Primes.j`, five locals, operand stack limit 3):

- locals: 0 = `String[] args`, 1 = `n`, 2 = `i`, 3 = `j`, 4 = `boolean[] A`.
- `aload_0; iconst_0; aaload; invokestatic Integer.parseInt(String)I; istore_1` — `args[0]` to `n`.
- `iload_1; iconst_1; iadd; newarray boolean; astore 4` — the array of `n+1` bytes.
- outer loop: `aload 4; iload_2; baload; ifne notprime` — skip marked values; otherwise print, then
- inner loop: `j = i`, then `j = j + i` with `iload_3; iload_2; iadd; dup; istore_3`, loop while `j <= n` marking `A[j]`.
- the `dup` is not decoration: it keeps one copy of the new `j` on the stack for the comparison while the other is stored into local 3 — a stack machine's version of `j += i` in an expression.

Two details worth knowing before writing this yourself: `newarray boolean` takes the count from the stack and leaves a reference; and the first multiple marked is `2p`, because `j` is incremented once before the first `bastore`. Marking `p` itself would print nothing.

**Tooling.** jasmin is a JVM program (`java -jar jasmin.jar Primes.j`), and its output `Primes.class` must sit in MiniVM's class path (`"."`). The links in the sheet are the two references for opcode names and stack effects.

**Status here: neither assembled nor run.** There is no JDK on this host, so jasmin cannot even start; the program is checked by hand-execution instead. Full trace and the expected output in `study/homework/virtual-machines-and-runtime-systems/sheet-05/sheet-05-solution.md`.

## Problem 2 — `invokespecial`

### (a) Why these three cases need their own instruction

All three share a property that `invokevirtual` deliberately destroys: **the target is fixed by the symbolic reference, not by the receiver's run-time class**, and the receiver must still be passed and checked.

- **Constructors.** `new C` produces an *uninitialized* object of class C; only `C.<init>` may run on it. A virtual call would dispatch on the object's run-time class — for `class C extends B`, the `aload_0; invokespecial B/<init>` inside B's constructor would dispatch back to `C.<init>` and recurse forever, and the object would be initialized twice.
- **Private methods.** They are not inherited and cannot be overridden. A subclass may declare an unrelated method with the same name and descriptor; virtual dispatch would call *that* one for a call that lexically means the private method in the current class, breaking both encapsulation and static binding.
- **Super calls.** `super.f()` means "start lookup above my own class". A virtual call dispatches on the receiver's run-time class, which is the subclass itself — so `C.f()` calling `super.f()` through `invokevirtual` would re-enter `C.f()` and never terminate.

`invokestatic` cannot substitute either: it passes no receiver and performs no receiver check. `invokespecial` is the third kind: fixed target, receiver required, `this` passed as the first argument.

### (b) The JDK 1.0 bug and what JDK 1.1 changed

`invokenonvirtual A/f()V` meant: resolve `f` **in the named class A** and call it, no dynamic binding. The problem is what "the named class" is. A compiler emits the class that *declared* the method it resolved at compile time. In

```
class A           { void f() { ... } }
class B extends A { /* no f() */ }
class C extends B { void f() { super.f(); } }
```

compiling `C` with today's `B` resolves `super.f()` to `A.f`, so the constant pool entry names **A**. If `B` is later given its own `f()` — a change that must be binary compatible — then:

- `C.class` compiled yesterday still calls **`A.f`**, silently skipping `B.f`;
- `C.class` recompiled today resolves `super.f()` to `B.f` and calls **`B.f`**.

Same source, same hierarchy, two different behaviours depending on when the client was compiled. The new method in `B` is invisible to old binaries, and code that adds an override to a superclass cannot rely on it being used.

`invokespecial` (JDK 1.1) fixes this by making the **selection** depend on the caller, not only on the symbolic reference: if the resolved method's class is a superclass of the current class, the method is selected by searching **from the current class's direct superclass upward**. So `super.f()` is evaluated against the hierarchy that exists at run time: old `C.class` calling `invokespecial A/f()V` also finds `B.f`, exactly like a freshly compiled `C`. Adding a method to `B` becomes behaviour-preserving for old clients and consistent with new ones.

The class file's **`ACC_SUPER` flag** selects the semantics: unset → the old `invokenonvirtual` behaviour, set → the new selection. Since class-file version 51 (Java 7) every class must set it, and modern VMs ignore the bit and assume it is set.

## Problem 3 — MiniVM

**What is shipped** (`minivm.zip`, C++11, ~5 000 lines): class-file loader and predecoder (`ByteCode.cc`, 894 lines, turns every opcode into an enum plus precomputed operands), constant pool, class/method/field model, heap with `SimpleHeap` and `TwoSpaceHeap`, vtable lookup, native-method loader, stack-type inference (`Method::inferStackTypes`), and a logging interpreter skeleton.

**What is missing** — deliberately, that is the exercise: `MachineState::startMethod`, `startVirtualMethod`, `returnFromMethod`, `throwException`, the locals part of `getRoots`, and almost every `case` in `MachineState::execute`. The shipped `execute` handles only `AConst`, `Const`, `Const2`, `I2C`, `I2L`, `I2D`, `Store`, `DoNativeMethod`, `InvokeStatic`/`InvokeSpecial` and `InvokeVirtual`; everything else hits `default:` and `Log::notimpl`, which *throws* `InternalError`. So the skeleton does not run `Print42` — it dies on the first instruction it does not know.

**The contract the sheet warns about.** `walkUpStack` is already implemented and reads the administrative area: the return address in the slot at `operands − 3`, the caller's `Method*` in the two slots at `operands − 2`. A frame is therefore

```
[ locals: max_locals slots ][ ret addr ][ caller Method* (2 slots) ][ operand stack ]
                              <-- 3 admin slots -->
```

and `startMethod` must reserve exactly `max_locals − n_argSlots + max_stack + 3` further slots, put the callee's locals base at `sp − n_argSlots` (so the caller's argument slots *become* the callee's parameters, no copy), and set `operands = locals + max_locals + 3`. `returnFromMethod` must move the return value down to the caller's operand base, restore `nextIP` from the admin slot, and pop the frame. If either disagrees with this layout, `walkUpStack`, `getRoots` and exception unwinding break silently.

**Tests to pass:** `Print42` (`int x = 42; minivm.Native.printLong(x); minivm.Native.printChar('\n')`) and `SumUp` (`sum = 0; for i in 0..10 sum += i; minivm.Print.println(sum)` → `55`). Note the classlib does not use `System.out` for these: `minivm.Print.println` calls the native `printLong`, so `DoNativeMethod` and `InvokeStatic` are the heart of it.

**Hand-executed trace, in brief.** The whole stack of a `main` with `max_locals = 1`, `max_stack = 2` is `[local 0][ret addr][caller][operand 0][operand 1]`, i.e. indices 0…5 with `operands = 4`. For `A.j` against that frame:

| instruction | operand stack | sp |
|---|---|---|
| `getstatic System.out` | `[P]` | 5 |
| `aload_0` | `[P, args]` | 6 |
| `arraylength` | `[P, 0]` | 6 |
| `invokevirtual println(I)` | `[]` | 4 |
| `return` | — | — |

So `minivm A` prints `0`, `minivm A x y` prints `2`. `SumUp.j` needs 101 iterations of the do-while loop (`i = 0 … 100`, test at the bottom), ending with `sum = 5050`. `Primes.j` with `n = 10` marks `4,6,8,10` for `i = 2`, `6,9` for `i = 3`, `10` for `i = 5`, skips `4,6,8,9,10` and prints `2 3 5 7`. Full stack tables, instruction indices and the per-iteration loop state are in the homework note.

**Status here: not built, not run.** `java`, `javac`, `jasmin` and even `cmake` are absent on this host, and the build requires `find_package(Java REQUIRED)` plus `javac` for the class library. Everything in the homework note is **hand-executed** from the source semantics, including the expected outputs `0` (A.j without arguments), `5050` (SumUp.j) and `2 3 5 7` (Primes.j with `n = 10`).

## Exam-Relevant Points

1. **Sieve by hand.** `newarray boolean` zero-fills; `baload`/`bastore` for `boolean[]`; first marked multiple is `2p`; loop condition `j <= n` with array length `n+1`.
2. **`invokespecial` in one sentence.** Fixed target, receiver required, no dynamic binding — because constructors, private methods and `super` calls must not dispatch on the receiver's run-time class.
3. **The JDK 1.0 → 1.1 change.** Selection starts at the caller's direct superclass; `ACC_SUPER` selects the semantics; the failure it fixes is a binary-compatibility break when a superclass gains a method.
4. **`invokevirtual` cost.** One vtable load plus an indirect call; overrides replace the slot, subclasses append; `invokeinterface` needs a search and a remembered-method cache.
5. **Frame layout arithmetic.** `max_locals − n_argSlots` extra locals, 3 admin slots, `max_stack` operands; parameters are the caller's operand slots.
6. **Why the interpreter needs `ss` (stack state) at every instruction** — for `getRoots`, and for `walkUpStack`'s recomputation of the caller's `operands`.
7. **What a stack machine costs.** Every `j += i` becomes `iload; iload; iadd; dup; istore`, and the lecture's stack caching is the answer.

## Connections

- [[virtual-machines-and-runtime-systems-lecture-4]] — the deck this sheet follows: bytecode (slides 25–38), interpretation (40–56), method calls (66–72).
- [[java-bytecode]] — the instruction set both jasmin and MiniVM implement.
- [[jvm-memory-areas]] — the frame layout Problem 3 is really about.
- [[garbage-collection]] — `TwoSpaceHeap` is the lecture's copying collector; `getRoots` is the type-inference payoff.
- [[virtual-machines-and-runtime-systems-exercise-1]] — the other "write a tiny execution engine" sheet (a JIT in C, which did run here).
- `raw/lectures/Virtual Machine and Runtime System/Ubung/Sheet_05_Java_Byte_Code,_MiniVM-_discussion_on_November_27December_5/` — `05.pdf`, `A.j`, `SumUp.j`, `Solution/Primes.j`, `minivm.zip`.
- `study/homework/virtual-machines-and-runtime-systems/sheet-05/sheet-05-solution.md` — the worked sheet with the hand traces.

## Open Questions

- **Nothing on this sheet was executed.** No JDK, no jasmin, no cmake on this host, so the expected outputs are derived from the instruction semantics, not observed. The risk is a wrong stack-effect assumption, not a wrong algorithm: the traces were cross-checked against a small program that models only the instructions used.
- **Does `invokespecial`'s receiver check still apply to nestmates?** Since Java 11 private members of a nest are callable across classes; the JVMS relaxes the "current class or subclass" requirement accordingly. The sheet predates the question.
- **`A.j` is never explained on the sheet** — it prints `args.length`, so `minivm A` prints `0` and `minivm A x y` prints `2`. It is presumably the trivial first test.
- **Why MiniVM's classlib compiles with `--boot-class-path`** and Java 8 source level is not discussed; the VM implements a subset of the JVM and the classlib must not use anything outside it.
