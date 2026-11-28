---
title: "JVM Memory Areas and Stack Frames"
tags: [concept, virtual-machines, semester-2, java, memory-layout, jvm]
course: "Virtual Machines and Runtime Systems"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[java-bytecode]]", "[[process-memory-layout]]"]
---

## One-line Summary
A JVM owns five memory areas — heap, per-thread stacks, method area, runtime constant pool, native method stack — and only the heap and the stacks are visible to executing bytecode; a stack frame is locals plus an operand stack plus a saved return state, addressed in 4-byte slots.

## Core Intuition

The interesting fact about the JVM's stack is that the specification does not require a hardware stack at all. Bytecode cannot take the address of a local, cannot allocate on the stack, and cannot return a pointer into a frame. Frames appear on a call and disappear on a return, always in a well-nested order. A virtual machine is therefore free to put frames on the heap, to move them, or to copy them.

Everything else follows from that freedom. Because the VM controls frames, it also controls *what a frame contains*: locals are numbered, the operand stack is separate from them, and the split is known statically from the method's `max_locals` and `max_stack`. This is why the JVM can afford lazy, compact frame representations and why a garbage collector can walk the stack precisely instead of scanning it conservatively — the type inference over stack slots tells it exactly which slots hold references.

The contrast with the C process layout is sharp: there, the stack is a region of the address space with a hardware stack pointer, `alloca` exists, and a pointer into a frame is legal. The JVM deletes all three properties on purpose, because they are what makes precise garbage collection hard.

## Formal Definition / Statement

The JVM has five memory areas (deck slide 26/109):

1. **Heap** — global, shared by all threads; all objects and arrays live here.
2. **Stack** — per thread; one frame per active method call, holding parameters, local variables and operands.
3. **Method area** — the instructions and class metadata, analogous to the `TEXT` segment of a Unix process.
4. **Runtime constant pool** — the run-time representation of the constant pools loaded from class files, one per loaded class.
5. **Native method stack** — for methods not implemented in bytecode.

**Frame contents** (slide 27/109): a program counter (pointing at the current instruction), the local variables including the parameters, and the operand stack for intermediate values. The arguments of a method coincide with its first local variables. At a call the caller's program counter is saved in its frame and restored on return.

**Slot** (slides 28/109): 4 bytes — an `int`, a `float`, or a heap address. `long` and `double` occupy two slots. `byte`, `short`, `char` and `boolean` are treated as `int`. A slot may also hold an instruction address, which is what `jsr`/`ret` used for `finally` before Java 6.

The specification's one-slot-per-reference rule limits a naive implementation to 4 GiB of heap (16 GiB if only 4-byte-aligned addresses are used).

## Key Properties

- **Shared vs per-thread.** Heap and method area are shared; stacks and native stacks are per thread; the runtime constant pool is per loaded class but reachable from all threads.
- **Frames nest.** No explicit stack manipulation exists, so frames can be heap-allocated, copied, or moved — the "stack" is an abstraction, not an address range.
- **Static frame size.** `max_locals` and `max_stack` are constants of the method, so a frame's size is known before it is entered and a stack overflow is detectable on entry.
- **Two slot models.** A `long` occupies two *local variable* slots but is modelled as a single stack slot by the type inference on the operand stack (slide 63/109). Writing to half of a `long` local invalidates the other half, which is marked "unknown".
- **The verifier's type state is per instruction, not per run.** At any code location the number and types of stack slots must be identical on every path that reaches it; that restriction is what makes inference decidable.
- **GC roots come from here.** Global and static reference fields, reference locals and operand-stack slots, and registers form the root set; a precise collector needs the type inference to know which of them are references.
- **64-bit references are legal** precisely because the VM knows where one slot is used in place of two.

## Worked Example

The MiniVM frame for `A.main([Ljava/lang/String;)V`, which declares `max_locals = 1` and `max_stack = 2`. MiniVM puts the three administrative slots *between* the locals and the operand stack (`src/Interpreter.cc`, `nAdminSlotsPerFrame = 3`):

| index | contents |
|---|---|
| 0 | local 0 — the `String[]` argument |
| 1 | saved return address (the instruction after the `invoke*` in the caller) |
| 2–3 | saved pointer to the calling `Method` (empty for `main`) |
| 4 | operand stack, slot 0 (`sp` starts here) |
| 5 | operand stack, slot 1 (the `max_stack` limit) |

Executing `getstatic java/lang/System/out` pushes the `PrintStream` at index 4; `aload_0` pushes the argument array at index 5; `arraylength` replaces that top slot with the array's length; `invokevirtual println(I)` consumes both. Peak depth is 2, exactly the declared limit.

Now the call itself: the two argument slots at indices 4 and 5 *become* local 0 and local 1 of `PrintStream.println(I)`. Nothing is copied. A callee's frame is `[my locals][3 admin slots][my operands]`, and the callee's locals start at `sp − n_argSlots`, which is why `startMethod` only has to reserve `max_locals − n_argSlots + max_stack + 3` extra slots. The full mechanics, including the `walkUpStack` contract that has to agree with this layout, are in [[virtual-machines-and-runtime-systems-exercise-5]].

## Common Pitfalls

- **Thinking the JVM stack is the C stack.** It is a virtual structure; frames may live on the heap, and bytecode cannot address them.
- **Confusing heap and stack for objects.** Every object and array is on the heap; only references to them sit in frames.
- **Forgetting that parameters *are* locals 0…n−1.** For an instance method local 0 is `this`, which is why `aload_0; invokespecial <init>` is the constructor prologue.
- **Mixing the two slot models.** `long` = 2 local slots, but 1 operand-stack slot in the type inference; `max_stack` counts the latter.
- **Assuming the method area still means permanent generation.** The deck's method area is a logical area; HotSpot moved it out of the Java heap into native memory (Metaspace) in Java 8, which is a change of implementation, not of the model.
- **Assuming string constants are heap objects.** They belong to the runtime constant pool, which is why they are roots and are not collected like ordinary objects.
- **Believing `max_locals` is optional.** It is what makes stack overflow a load-time-checkable property instead of a crash.

## Connections

- [[java-bytecode]] — the instructions whose stack effects this layout has to implement.
- [[garbage-collection]] — the root set is exactly the reference slots of these frames plus static fields; frame layout is what makes a precise collector possible.
- [[process-memory-layout]] — the contrast: text/data/BSS/heap/stack of a real process, with a hardware stack pointer and legal pointers into frames.
- [[runtime-system]] — the class library that implements the API side of the same VM.
- [[exception-handling-implementation]] — unwinding walks these frames; MiniVM's `walkUpStack` is the same administrative-info problem in miniature.
- [[x86-assembly-and-abi]] — the register-plus-stack model the JVM deliberately avoids.
- [[virtual-machines-and-runtime-systems-lecture-4]] — slides 26–28 and 63 of the deck.

## Open Questions

- The deck lists five areas but never says where the run-time constant pool of an *unloaded* class lives, nor when entries are resolved. Class loading, linking and initialization are outside the deck.
- How a real JVM reconciles "one slot per reference" with 64-bit references in the class-file limits — whether `max_stack` counts declared or widened slots — is not stated.
- Whether the native method stack must be separate from the Java stack in an implementation that only uses JNI (HotSpot's native frames share the thread stack) is left open.
