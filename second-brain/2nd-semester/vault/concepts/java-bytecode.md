---
title: "Java Bytecode"
tags: [concept, virtual-machines, semester-2, java, bytecode]
course: "Virtual Machines and Runtime Systems"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[abstract-machine-semantics]]", "[[runtime-system]]"]
---

## One-line Summary
Java bytecode is the instruction set of a stack machine in which every operation is typed, every operand is named by a constant-pool index instead of an address, and a class file must pass a verifier before a single instruction runs.

## Core Intuition

A real CPU is a poor target for portable code, because its registers, word width and object layout are exactly the things portability wants to hide. Bytecode hides them by refusing to name them. There are no registers — intermediate values sit on an operand stack. There is no address arithmetic — code refers to classes, fields and methods through numbered entries in a per-class constant pool, and the VM decides where those things actually live. And there is no untyped word: `iadd` adds ints, `fadd` adds floats, `aaload` pulls a reference out of an object array, `baload` pulls a `byte` or `boolean` out of a byte array.

That last choice is what buys security. A verifier can read a method, simulate the types on the operand stack at every instruction, and prove that no `int` value is ever used as a heap reference — statically, before execution. The same type information later tells the garbage collector which slots are pointers, which is why the JVM can afford 64-bit references while the specification still says a reference occupies one slot.

The price of the design is that the instruction set is Java-shaped. Others languages on the JVM either compile into awkward bytecode or ship their own runtime support; the deck says this plainly, and notes the younger .NET design avoided some of it.

## Formal Definition / Statement

A class file contains the magic number `0xCAFEBABE`, a version, the constant pool, the class access flags, a reference to the super class, the implemented interfaces, the fields, the methods and the class attributes.

**Constant pool entries:** int, long, float and double constants; modified-UTF-8 strings; `java.lang.String` constants (pointing at a UTF-8 entry); class references; `NameAndType` pairs (a name and a type descriptor); and field/method references built from a class reference plus a `NameAndType`.

**Fields and methods** are described by access flags, a name, a type descriptor and attributes. For methods the important attributes are `Code` (instruction bytes, operand-stack limit, local-variable limit, exception table) and `Exceptions` (declared checked exceptions). For fields the important one is `ConstantValue`, a constant-pool index giving the initial value of a `static` field.

**Type descriptors:** `Z B C I J F D V` for `boolean byte char int long float double void`; a class κ as `Lκ̃;` with `/` separating packages; an array of τ as `[τ̄`; a method as `(τ̄1 … τ̄n)τ̄`. So `main` is `([Ljava/lang/String;)V`.

**Instructions** are one byte, followed where needed by static operands: a constant-pool index for `ldc`/`getfield`/`invoke*`, a local variable number for `iload`/`istore`, a signed offset for branches. The deck counts 202 instructions. Stack effects are written `… s1 s2 → … s`.

## Key Properties

- **Stack discipline.** Every instruction is a before/after stack shape: `… i1 i2 → … i` for `iadd`, `… A n → … A[n]` for `iaload`, `… count → … a` for `newarray`.
- **Slots.** One slot is 4 bytes: an `int`, a `float`, or a heap reference. `long`/`double` take two slots. `byte`, `short`, `char` and `boolean` are carried on the stack as `int` and narrowed only when stored into an array or field.
- **Typed variants.** `iload/lload/fload/dload/aload`, `istore/…`, `iadd/ladd/fadd/dadd`, `iaload/baload/caload/saload/aaload`, plus shorthands for small operands (`iload_0 … iload_3`, `iconst_m1 … iconst_5`).
- **Bounded resources.** `max_stack` and `max_locals` are declared in the class file; a too-small limit is a load-time error, not a run-time overflow.
- **Field access carries no size suffix** — `getfield` reads the field descriptor to know whether it pushes one or two slots.
- **Five call instructions:** `invokestatic`, `invokevirtual`, `invokeinterface`, `invokespecial`, `invokedynamic`, all with stack effect `… [this] arg1 … argN → … [result]`. `invokeinterface` carries two additional historical bytes that are ignored.
- **Arguments are locals.** On entry, the arguments occupy the callee's first local variables, `this` first for instance calls.
- **No computed jumps, no self-modifying code.** `jsr`/`ret` (finally subroutines) exist but are avoided by modern compilers because they complicate verification.
- **Verification is the security argument:** typed instructions plus runtime type information plus null checks, bounds checks and no pointer arithmetic.

## Worked Example

Decode the entry point. `([Ljava/lang/String;)V` reads as: one argument, `[` = array of `Ljava/lang/String;` = references, result `V` = void. The callee therefore has one argument slot, local 0 holds the argument array, and the operand stack starts empty.

Now the four instructions of SumUp.j's loop body, with local 1 = `i` = 0 and local 2 = `sum` = 0:

| instruction | stack before | stack after | note |
|---|---|---|---|
| `iload_1` | `[]` | `[0]` | local 1 pushed |
| `iload_2` | `[0]` | `[0, 0]` | local 2 pushed |
| `iadd` | `[0, 0]` | `[0]` | pops two ints, pushes sum |
| `istore_2` | `[0]` | `[]` | top popped into local 2 |

Peak depth is 2, so the declared `.limit stack 3` is safe with one slot to spare. Each iteration of "sum += i" costs one stack round trip, and removing exactly that round trip is what the lecture's stack-caching optimisation is about. Running the same program to 100 gives 5050 — see [[virtual-machines-and-runtime-systems-exercise-5]] for the full trace.

The constant pool is what makes the call portable: `invokevirtual java/io/PrintStream/println(I)V` names a class, a method and a descriptor, never an address. The class loader resolves it at run time, and a different JVM on a different CPU can resolve the same bytes to different machine code.

## Common Pitfalls

- **Bytecode is not machine code.** No registers, no addresses, no vectors; operands are stack slots or constant-pool indices. This is the whole reason the instruction set can be verified.
- **`boolean`/`byte`/`short`/`char` are `int` on the stack.** Only array and field stores narrow them; `bastore` on a `boolean[]` writes 0 or 1.
- **"One slot per reference" does not mean a 4 GiB heap limit in practice.** It is a specification limit for a naive implementation; type inference lets an implementation use two slots where it knows the slot holds a reference.
- **`invokevirtual` is not the default call.** Constructors, private methods and `super` calls need `invokespecial`, because binding must not be dynamic.
- **`bipush 100` is not a pool index.** Small constants are inline; only `ldc`/`ldc2` index the pool, and only those can push a `String` constant.
- **The verifier is not the whole safety story.** Downcasts and array bounds still need run-time checks.
- **A `long` local takes two slots but the verifier models one stack slot** for it on the operand stack; confusing the two gives wrong `max_stack`/`max_locals` numbers.

## Connections

- [[jvm-memory-areas]] — where the operand stack and the locals on either side of an instruction actually live, and how a frame is laid out.
- [[garbage-collection]] — the verifier's stack-type information is what makes a precise root set possible.
- [[abstract-machine-semantics]] — bytecode is an abstract machine's instruction set, so its semantics are the language's semantics for that target.
- [[abstract-interpretation]] — stack-type inference is abstract interpretation over a type domain, with the "same state at every join" restriction making it decidable.
- [[runtime-system]] — the class library is the API half of the same VM; bytecode is the ISA half.
- [[x86-assembly-and-abi]] — the contrast case: registers, untyped fixed-width words, addresses and pointer arithmetic.
- [[virtual-machines-and-runtime-systems-lecture-4]] — the deck this page is built from.
- [[virtual-machines-and-runtime-systems-exercise-5]] — assembling this instruction set by hand with jasmin, and executing it on a 200-line VM.

## Open Questions

- The deck's count of 202 excludes the three reserved opcodes (`breakpoint`, `impdep1`, `impdep2`) that no compiler emits; whether the exam wants 202 or 205 is unstated.
- Verification is asserted, not specified. The actual algorithm (a dataflow analysis over stack-map frames, JVM spec §4.10) is not in the deck.
- `invokedynamic` appears in the list of call instructions and is never explained; its bootstrap-method indirection is the one place where bytecode gains a form of dynamic dispatch the verifier cannot see through.
- Why the JVM keeps `jsr`/`ret` in the instruction set at all, given that no modern compiler emits them, is a compatibility question the deck only hints at.
