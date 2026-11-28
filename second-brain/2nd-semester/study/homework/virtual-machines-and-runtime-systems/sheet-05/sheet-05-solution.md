---
title: "Virtual Machines and Runtime Systems — Exercise Sheet 5 Solution (Java Bytecode, MiniVM)"
tags: [homework, virtual-machines, semester-2, java, bytecode, jvm]
course: "Virtual Machines and Runtime Systems"
source_count: 4
status: current
last_updated: 2026-11-28
prerequisites: ["[[java-bytecode]]", "[[jvm-memory-areas]]"]
---

# Exercise Sheet 5 — Java Byte Code, MiniVM

*Virtual Machines and Runtime Systems, WS 2026/27 (Dr. Armin Größlinger)*
*Sheet: `05.pdf` — due Thursday 26.11.2026, 18:00 (MiniVM problem 03.12.2026); discussion 27.11.2026, MiniVM discussion 04.12. (05.12. in the folder name).*
*Hand-in is optional ("Submissions" folder in Stud.IP).*

| Problem | Deliverable here | State |
|---------|------------------|-------|
| 1 (sieve in jasmin) | annotated `Primes.j` (the sheet's shipped solution) | **hand-checked, not assembled, not run** |
| 2 (invokespecial a/b) | this page, both parts | answered |
| 3 (MiniVM) | frame layout, `startMethod`/`returnFromMethod` sketch, hand traces of `A.j`, `SumUp.j`, `Primes.j` | **not built, not run — hand-executed** |

Files: `A.j`, `SumUp.j`, `Primes.j` (copied from
`raw/lectures/Virtual Machine and Runtime System/Ubung/Sheet_05_Java_Byte_Code,_MiniVM-_discussion_on_November_27December_5/`).

> **Environment note — read this before the traces.**
> This host has **no Java runtime and no JDK**: `java`, `javac` and `jasmin` are all absent, and
> `cmake` is absent too (only `g++` exists). Therefore:
> * `Primes.j` was **not assembled** — jasmin is a Java program and cannot start.
> * MiniVM was **not built** — `CMakeLists.txt` calls `find_package(Java REQUIRED)` and compiles the
>   class library with `add_jar`, so configuration fails without a JDK; and no `.class` file of the
>   class library exists to load in any case.
> * **Nothing on this sheet was executed.** Every stack state and every output below is
>   **hand-executed** from the instruction semantics, and labelled as such. The expected outputs
>   (`0`, `5050`, `2 3 5 7`) are *derived*, not observed.
> The instruction semantics were taken from `minivm.zip`'s own source (`src/ByteCode.cc`,
> `src/Interpreter.cc`, `src/Method.cc`), which is the verification available without a JVM — and
> the three traces were cross-checked against a small model that implements only the instructions
> these programs use.

---

## Problem 1 — sieve of Eratosthenes in jasmin

### The program

`Primes.j`, the solution shipped with the sheet, annotated. Five locals, operand stack limit 3:

```jasmin
.class public Primes
.super java/lang/Object
.method public <init>()V            ; every class needs a constructor
    aload_0
    invokespecial java/lang/Object/<init>()V
    return
.end method

.method public static main([Ljava/lang/String;)V
    .limit locals 5
    .limit stack 3

; local 0: String[] args   local 1: int n   local 2: int i
; local 3: int j           local 4: boolean[] A

    aload_0                          ; args[0] -> n
    iconst_0
    aaload
    invokestatic java/lang/Integer/parseInt(Ljava/lang/String;)I
    istore_1

    iload_1                          ; A = new boolean[n+1], zero-filled
    iconst_1
    iadd
    newarray boolean
    astore 4

    iconst_2                         ; i = 2
    istore_2
    goto checkI

loopI:
    aload 4                          ; A[i]
    iload_2
    baload
    ifne notprime                    ; marked -> not prime
    getstatic java/lang/System/out Ljava/io/PrintStream;
    iload_2
    invokevirtual java/io/PrintStream/println(I)V

    iload_2                          ; j = i
    istore_3
    goto incJ
loopJ:
    aload 4                          ; A[j] = true
    iload_3
    iconst_1
    bastore
incJ:
    iload_3                          ; j = j + i
    iload_2
    iadd
    dup                              ; keep one copy for the test, store the other
    istore_3
    iload_1
    if_icmple loopJ                  ; while j <= n

notprime:
    iinc 2 1                         ; i++
checkI:
    iload_2
    iload_1
    if_icmple loopI                  ; while i <= n
    return
.end method
```

### Why each choice

- **`newarray boolean` zero-fills.** `false` therefore means "not marked", so no initialisation loop is needed and the first test `ifne notprime` is a test of primality, not of "visited".
- **Array length `n+1`, index bound `j <= n`.** The index `n` itself must be addressable; marking `A[n]` would be an `ArrayIndexOutOfBoundsException` with length `n`.
- **The first multiple marked is `2p`, not `p`.** `j = i` is followed by a `goto incJ`, and `incJ` adds `i` *before* the test, so the first `bastore` happens at `j = 2i`. Marking from `j = i` would erase the prime that was just printed.
- **`dup` in `incJ`.** A stack machine has no `j += i`; the value is computed once (`iadd`), duplicated, one copy stored into local 3, the other left for the comparison against `n`. Peak stack depth 3 (`aload 4; iload_3; iconst_1` before `bastore`) is exactly what `.limit stack 3` declares.
- **`parseInt` is classlib bytecode, not a native.** MiniVM's `java/lang/Integer.parseInt` is a Java loop over `charAt`; it runs on the VM itself, which is why `Primes` exercises far more of the interpreter than `SumUp` does.

### What is verified and what is not

Hand-checked: the local numbering, the branch targets, the operand-stack depth at every instruction (max 3), and the resulting output for `n = 10` and `n = 30` (traced below). **Not verified:** that jasmin accepts the source (not assembled), and that MiniVM's verifier-equivalent stack-state inference accepts the join at labels `incJ`, `notprime`, `checkI` — that inference is in `Method::inferStackTypes` and would run at class-load time.

---

## Problem 2 — `invokespecial`

### (a) Why a separate instruction is needed

`invokespecial` is used for **constructors, private methods and `super` calls**. In all three cases the method to run is fixed by the symbolic reference at compile time, and dynamic binding on the receiver's run-time class would pick a different — wrong — method:

1. **Constructors.** `new C` leaves an uninitialized reference to a C object on the stack; only `C.<init>` may be applied to it. If a constructor call were virtual, then inside `B.<init>` the call `aload_0; invokespecial B/<init>` (`class C extends B`) would dispatch on the receiver's run-time class, which is `C` — re-entering `C.<init>` recursively, and initializing the same object twice.
2. **Private methods.** They are not inherited and cannot be overridden. A subclass may declare an unrelated method with the same name and descriptor; `invokevirtual` would call *that* one for a call that lexically means the private method of the current class — a violation of encapsulation and of static binding.
3. **`super.f()`.** The meaning is "start the lookup above my own class". `invokevirtual` dispatches on the receiver's run-time class, which *is* the subclass, so `C.f()` calling `super.f()` virtually would call `C.f()` again and never terminate.

`invokestatic` is no substitute: it passes no receiver and performs no receiver check. `invokespecial` is the third kind of call — fixed target, `this` passed anyway, receiver checked to be an instance of the class that declares the method (the check is what stops `invokespecial` from being a jump to arbitrary code).

### (b) `invokenonvirtual` (JDK 1.0) and what `invokespecial` (JDK 1.1) changed

**Old semantics.** `invokenonvirtual A/f()V`: resolve `f` in the class named in the constant pool and call it, without dynamic binding.

**The problem.** The class named in the constant pool is the class in which the compiler *resolved* the method, not the caller's direct superclass. Compiling

```
class A           { void f() { ... } }
class B extends A { /* no f() */ }
class C extends B { void f() { super.f(); } }
```

against this hierarchy resolves `super.f()` to `A.f`, so `C.class` contains `invokenonvirtual A/f()V`. Now `B` is modified — a binary-compatible change — to add its own `f()`. Result:

- the **old** `C.class` still calls `A.f`, skipping the new `B.f`;
- `C.class` **recompiled** resolves `super.f()` to `B.f` and calls `B.f`.

Same source, same hierarchy, two different behaviours depending on the compilation date of the client. Adding a method to a superclass becomes observably unsafe, which is exactly what the JVM's compatibility rules are supposed to forbid.

**New semantics.** `invokespecial` keeps the symbolic reference but adds a **selection step that depends on the caller**: if the resolved method belongs to a superclass of the current class, the VM selects the method by searching **from the current class's direct superclass upward**. So `super.f()` is interpreted against the hierarchy that exists at run time. Old `C.class` with `invokespecial A/f()V` finds `B.f` (the search starts at `B`, `C`'s direct superclass), and a freshly compiled `C` also finds `B.f`. The behaviour is now independent of when `C` was compiled, and adding `B.f` is binary compatible again.

**The flag.** `ACC_SUPER` in the class file's access flags selects the semantics: unset → old `invokenonvirtual` behaviour, set → new selection. Class-file versions from 51 (Java 7) must set it, and current VMs assume it is set regardless of the bit.

---

## Problem 3 — MiniVM

### What the skeleton provides

`minivm.zip` is a complete C++11 class-file VM **except** for the parts the sheet asks for:

| Component | State |
|---|---|
| `ClassLoader.cc` (413 lines) | class path search, `java/lang/Object` bootstrap, arrays, string constants — given |
| `ByteCode.cc` (894 lines) | predecoder: every opcode → enum `Instruction` + precomputed operands (pool index, branch target, local number) — given |
| `ConstantPool`, `Class`, `Field`, `PrimType` | given |
| `Heap.cc` | `SimpleHeap`, `TwoSpaceHeap` (the lecture's copying collector), arrays, `newInstance` — given |
| `Method.cc` (620 lines) | descriptors, `n_argSlots`, `max_locals`, native-method linking, **`inferStackTypes`** (the deck's type inference) — given |
| `Interpreter.cc` | `walkUpStack`, `show`, `getRoots` (partly), `runMethod` — given; **`startMethod`, `startVirtualMethod`, `returnFromMethod`, `throwException` stubbed** |
| `MachineState::execute` | handles `AConst`, `Const`, `Const2`, `I2C`, `I2L`, `I2D`, `Store`, `DoNativeMethod`, `InvokeStatic`, `InvokeSpecial`, `InvokeVirtual`; **everything else falls into `default:` → `Log::notimpl` → throws `InternalError`** |

So the shipped interpreter cannot run `SumUp` at all: the second instruction (`istore_2`) is implemented, `iconst_0` is implemented, but `iload_1` (`Load`) is not, and `IAdd`, `IInc`, `IfIcmpLe`, `GetStatic`, `ReturnVoid`, `Goto` are missing too. `Print42` needs `I2L` (given by accident) and `DoNativeMethod` (given) but its `invokestatic` needs `startMethod` (stubbed).

### The frame layout the sheet warns about

`walkUpStack` is given and reads the administrative area of the *current* frame:

```cpp
*m      = ((dslot *)&stack[ops - 2])->maddr;   // caller Method*
*mip    = stack[ops - 3].ip - 1;               // address of the invoke instruction
```

`nAdminSlotsPerFrame = 3`, and the header comment in `Interpreter.cc` fixes the order: return address first, then the two slots of the `Method*`. The whole stack is therefore

```
 low addresses                                                       high addresses
 +---------------------+-----------+---------------------+---------------------------+
 | locals (max_locals) | ret addr  | caller Method* (2)  | operand stack (max_stack) |
 +---------------------+-----------+---------------------+---------------------------+
                       ^ operands-3  ^ operands-2           ^ operands
```

with `locals` = index of local 0, `operands` = `locals + max_locals + 3`, and `sp` starting at `operands` (empty operand stack).

A call is a *shift of the frame base*: the arguments are already the top `n_argSlots` slots of the caller's operand stack, so the callee's locals 0…n−1 **are** those slots. Nothing is copied. `startMethod` only has to reserve `(max_locals − n_argSlots) + max_stack + 3` more slots.

### `startMethod` / `returnFromMethod` — the frame arithmetic, not compiled

```cpp
void MachineState::startMethod(const Method &m) {
    unsigned reqStack = (m.max_locals - m.n_argSlots) + m.max_stack + nAdminSlotsPerFrame;
    if (sp + reqStack >= stackSize)
        throw StackOverflowError(L"Insufficient stack space to execute " + m.getFullName());

    unsigned base = sp - m.n_argSlots;          // args become the callee's parameters
    stack[base + m.max_locals].ip = nextIP;     // return address (already ip+1)
    ((dslot *)&stack[base + m.max_locals + 1])->maddr = currentMethod;

    currentMethod = &m;
    locals   = base;
    operands = base + m.max_locals + nAdminSlotsPerFrame;
    sp       = operands;                        // callee's operand stack is empty
    nextIP   = m.entry;
}

void MachineState::returnFromMethod() {
    unsigned nret = primTypeSlots(currentMethod->getReturnType());
    slot r;  dslot r2;
    if (nret == 1) r  = pop();                  // return value is on top
    else if (nret == 2) r2 = pop2();

    unsigned retAddr      = stack[operands - nAdminSlotsPerFrame].ip;
    unsigned calleeLocals = locals;             // == caller's sp with the args removed

    const Method *caller = currentMethod;
    unsigned cip = ip, clocals = locals, coperands = operands;
    walkUpStack(&caller, &cip, &clocals, &coperands);   // reads the admin area saved above

    currentMethod = caller;
    locals        = clocals;
    operands      = coperands;
    sp            = calleeLocals;               // caller resumes without the arguments
    nextIP        = retAddr;

    if (nret == 1) push(r);
    else if (nret == 2) push2(r2);
}
```

This is the frame arithmetic the exercise is about, written out — **not compiled, not run.** The part I would test first is `sp = calleeLocals`: it is correct only if `startMethod` put the callee's local base at exactly `sp − n_argSlots`. The invariant set it has to satisfy is what the exercise actually grades:

1. `walkUpStack` reads the return address at `operands − 3` and the caller pointer at `operands − 2`; both must be written by `startMethod` at exactly those offsets.
2. The callee's local base is `sp − n_argSlots`; parameters are never copied.
3. `operands = locals + max_locals + 3` must hold at all times, or `getRoots` and `show()` misreport the frame.
4. `nextIP` is saved *before* the frame is entered and restored on return; the saved value is the instruction after the `invoke*`, which is why `walkUpStack` subtracts 1.

### The `execute` cases the two tests need

| Program | Instructions the interpreter must handle |
|---|---|
| `Print42` | `Const`/`Store` (`int x = 42`), `Load`+`I2L` (widening for `printLong(long)`), `InvokeStatic`, `DoNativeMethod`, `ReturnVoid` |
| `SumUp` | `Const`, `Store`, `Load`, `IAdd`, `IInc`, `IfIcmpLe`, `Goto`, `InvokeStatic` (`minivm.Print.println`), `DoNativeMethod`, `ReturnVoid` |

A native method's "code" is synthesised by `Method::setNativeMethod`: two instructions, `DoNativeMethod` followed by `ReturnVoid`/`Return`/`Return2`. `DoNativeMethod` calls `currentMethod->invokeNative(&stack[locals])`, i.e. the native function reads its argument from the **local variable** area, not from the operand stack — so `startMethod` must have built a frame for the native method before `DoNativeMethod` runs.

---

## Hand-executed traces

All numbers below are **derived by hand from the bytecode and MiniVM's documented semantics**. Nothing was run. Instruction indices are MiniVM's predecoded instruction numbers (`ip`), because the predecoder turns byte offsets into table indices.

### A.j — `args.length`

```jasmin
.method public static main([Ljava/lang/String;)V
    .limit stack 2
    getstatic java/lang/System/out Ljava/io/PrintStream;
    aload_0
    arraylength
    invokevirtual java/io/PrintStream/println(I)V
    return
.end method
```

A.j declares no `.limit locals`; the method needs exactly one local (its argument). MiniVM initialises `max_locals = n_argSlots` before the code is loaded and then takes the class file's value, so the trace uses `max_locals = 1`, `n_argSlots = 1`, `max_stack = 2`.

Frame: `locals = 0`; admin `1…3`; `operands = 4`; operand slots `4…5`.

| step | instruction | operand stack | sp | note |
|---|---|---|---|---|
| — | `startMethod(main)` | `[]` | 4 | slot 0 = the `String[]` created by `runMain` (length = number of CLI arguments) |
| 1 | `getstatic System.out` | `[P]` | 5 | `P` = the static `PrintStream` from MiniVM's classlib |
| 2 | `aload_0` | `[P, A]` | 6 | peak depth 2 = `max_stack` |
| 3 | `arraylength` | `[P, 0]` | 6 | pops `A`, pushes `A.length`; with no arguments the array has length 0 |
| 4 | `invokevirtual println(I)V` | `[]` | 4 | `n_argSlots = 2` (`this` + `int`); `P`'s vtable slot for `println(I)` is selected |
| 5 | `return` | — | — | frame popped; `main` is void |

`PrintStream.println(int)` is classlib bytecode: it forwards to `minivm.Print.println(long)` → `Native.printLong` (+ newline). **Expected output, `minivm A`:** `0`. With `minivm A x y` the array has length 2 and the output is `2`. A.j is the trivial first test: it is the only shipped program that needs `getstatic`, `arraylength` and a virtual call.

### SumUp.j — 1 + 2 + … + 100

Frame: `max_locals = 3`, `n_argSlots = 1`, `max_stack = 3`; `locals = 0`; admin `3…5`; `operands = 6`; operand slots `6…8`. Locals: 0 = `args`, 1 = `i`, 2 = `sum`.

Instruction list: `0 iconst_0`, `1 istore_2`, `2 iconst_0`, `3 istore_1`, `4 iload_1`, `5 iload_2`, `6 iadd`, `7 istore_2`, `8 iinc 1 1`, `9 iload_1`, `10 bipush 100`, `11 if_icmple 4`, `12 getstatic`, `13 iload_2`, `14 invokevirtual println(I)`, `15 return`.

First iteration, step by step:

| step | instruction | operand stack | sp | locals after |
|---|---|---|---|---|
| — | entry | `[]` | 6 | `i`, `sum` not yet written |
| 0 | `iconst_0` | `[0]` | 7 | |
| 1 | `istore_2` | `[]` | 6 | `sum = 0` |
| 2 | `iconst_0` | `[0]` | 7 | |
| 3 | `istore_1` | `[]` | 6 | `i = 0` |
| 4 | `iload_1` | `[0]` | 7 | |
| 5 | `iload_2` | `[0, 0]` | 8 | |
| 6 | `iadd` | `[0]` | 7 | |
| 7 | `istore_2` | `[]` | 6 | `sum = 0` |
| 8 | `iinc 1 1` | `[]` | 6 | `i = 1` (no stack traffic) |
| 9 | `iload_1` | `[1]` | 7 | |
| 10 | `bipush 100` | `[1, 100]` | 8 | |
| 11 | `if_icmple 4` | `[]` | 6 | pops both; `1 <= 100` → jump to 4 |

The loop is a **do-while**: the test sits at the bottom, so the iteration with `i = 0` always runs. Iteration `k` (k = 1, 2, …) enters with `i = k − 1`, pushes `[k−1, sum]`, adds, increments `i` to `k`, and continues while `k <= 100`. Therefore exactly **101 iterations** (`i = 0 … 100`):

| iteration | `i` at entry | stack at `iadd` | `sum` after | `i` after | continue? |
|---|---|---|---|---|---|
| 1 | 0 | `[0, 0]` | 0 | 1 | yes |
| 2 | 1 | `[1, 0]` | 1 | 2 | yes |
| 3 | 2 | `[2, 1]` | 3 | 3 | yes |
| … | … | … | … | … | … |
| 100 | 99 | `[99, 4851]` | 4950 | 100 | yes |
| 101 | 100 | `[100, 4950]` | 5050 | 101 | **no** (`101 <= 100` false) |

Then `12 getstatic` → `[P]`, `13 iload_2` → `[P, 5050]`, `14 invokevirtual println(I)` → prints and empties the stack, `15 return`.

**Expected output, `minivm SumUp`:** `5050`. Peak operand depth 2, within `.limit stack 3`; `sum` stays inside `int` range, so no overflow wrap (MiniVM is compiled with `-fwrapv`, but it is never exercised here).

### Primes.j — `n = 10`

Frame: `max_locals = 5`, `n_argSlots = 1`; `locals = 0`; admin `5…7`; `operands = 8`; operand slots `8…10` (`.limit stack 3`). Locals: 0 = `args`, 1 = `n`, 2 = `i`, 3 = `j`, 4 = `A`.

Instruction indices (39 instructions; branch targets are indices):

```
 0 aload_0        1 iconst_0       2 aaload        3 invokestatic parseInt(String)I
 4 istore_1       5 iload_1        6 iconst_1      7 iadd
 8 newarray boolean                9 astore 4     10 iconst_2
11 istore_2      12 goto 35
13 aload 4       14 iload_2       15 baload       16 ifne 34
17 getstatic     18 iload_2       19 invokevirtual println(I)
20 iload_2       21 istore_3      22 goto 27
23 aload 4       24 iload_3       25 iconst_1     26 bastore
27 iload_3       28 iload_2       29 iadd         30 dup        31 istore_3
32 iload_1       33 if_icmple 23
34 iinc 2 1
35 iload_2       36 iload_1       37 if_icmple 13
38 return
```

**Prologue** (`minivm Primes 10` → `args = ["10"]`):

| step | instruction | operand stack | sp | locals after |
|---|---|---|---|---|
| 0 | `aload_0` | `[args]` | 9 | |
| 1 | `iconst_0` | `[args, 0]` | 10 | |
| 2 | `aaload` | `["10"]` | 9 | index 0 of the object array |
| 3 | `invokestatic parseInt` | `[10]` | 9 | one frame runs `java/lang/Integer.parseInt` (classlib bytecode: `length`, `charAt` loop); returns the `int` 10 |
| 4 | `istore_1` | `[]` | 8 | `n = 10` |
| 5–7 | `iload_1; iconst_1; iadd` | `[11]` | 9 | |
| 8 | `newarray boolean` | `[A]` | 9 | heap array of 11 bytes, all 0 |
| 9 | `astore 4` | `[]` | 8 | `A` |
| 10–11 | `iconst_2; istore_2` | `[]` | 8 | `i = 2` |
| 12 | `goto 35` | `[]` | 8 | test before the first iteration |

**Outer loop.** `A` starts all-zero. `i` runs 2 … 10; `j` is set to `i` and incremented by `i` before the first test, so the values written are `2i, 3i, 4i, …` while `≤ n`.

| `i` | `A[i]` before | printed? | marks written (`A[j] = 1`) | `j` when the loop stops |
|---|---|---|---|---|
| 2 | 0 | **2** | 4, 6, 8, 10 | 12 |
| 3 | 0 | **3** | 6, 9 | 12 |
| 4 | 1 | no | — (`ifne 34`) | — |
| 5 | 0 | **5** | 10 | 15 |
| 6 | 1 | no | — | — |
| 7 | 0 | **7** | (14 > 10: none) | 14 |
| 8 | 1 | no | — | — |
| 9 | 1 | no | — (marked by `i = 3`) | — |
| 10 | 1 | no | — (marked by `i = 2` and `i = 5`) | — |
| 11 | — | — | `11 <= 10` false → `return` | — |

Two rows are worth checking by hand, because they are where the marking scheme is easiest to get wrong: `9` is marked by `i = 3` (second pass of the inner loop, `j = 3 → 6 → 9`), and `10` is marked twice (`i = 2` at `j = 10`, and `i = 5` at `j = 10`). Both are correctly skipped when the outer loop reaches them.

Step-level trace of the body for `i = 2`:

| step | instruction | operand stack | sp | note |
|---|---|---|---|---|
| 13 | `aload 4` | `[A]` | 9 | |
| 14 | `iload_2` | `[A, 2]` | 10 | |
| 15 | `baload` | `[0]` | 9 | `boolean[]` element as `int` |
| 16 | `ifne 34` | `[]` | 8 | 0 → not taken |
| 17–19 | `getstatic; iload_2; invokevirtual` | `[]` | 8 | prints `2` + newline |
| 20–21 | `iload_2; istore_3` | `[]` | 8 | `j = 2` |
| 22 | `goto 27` | `[]` | 8 | first increment happens before the test |
| 27–29 | `iload_3; iload_2; iadd` | `[4]` | 9 | `j + i` |
| 30 | `dup` | `[4, 4]` | 10 | one copy for `istore_3`, one for the test |
| 31 | `istore_3` | `[4]` | 9 | `j = 4` |
| 32 | `iload_1` | `[4, 10]` | 10 | |
| 33 | `if_icmple 23` | `[]` | 8 | `4 <= 10` → jump to 23 |
| 23–26 | `aload 4; iload_3; iconst_1; bastore` | `[]` | 8→9→10→11→8 | peak depth 3 exactly; `A[4] = 1` |

Steps 23–33 repeat with `j = 6, 8, 10`, then `j = 12`, `12 <= 10` fails, fall through to `34 iinc 2 1` (`i = 3`), `35–37 iload_2; iload_1; if_icmple 13` → continue.

**Expected output, `minivm Primes 10`:** `2`, `3`, `5`, `7` on separate lines. **For `n = 30`** the same trace gives `2 3 5 7 11 13 17 19 23 29`. **For `n = 2`** it prints only `2` (inner loop immediately fails: `4 > 2`); for `n = 0` or `n = 1` it prints nothing and returns, because `i = 2 > n`.

---

## What could not be verified, and why

| Claim | Status |
|---|---|
| `Primes.j` assembles under jasmin | **not verified** — no JVM |
| `A.j`/`SumUp.j`/`Primes.j` pass MiniVM's stack-state inference | **not verified** — that runs at class load inside MiniVM |
| MiniVM builds and links | **not verified** — needs cmake (absent) and a JDK (`find_package(Java REQUIRED)`) |
| `startMethod`/`returnFromMethod` are correct | **not verified** — sketch only, never compiled; the `sp` recomputation in `returnFromMethod` is the part I would test first |
| Expected outputs `0`, `5050`, `2 3 5 7` | **derived by hand**, cross-checked against a model of the instructions used, never observed |
| Instruction semantics used in the traces | **verified against source**: `ByteCode.cc` predecoding, `Interpreter.cc` frame layout, `Method.cc` `n_argSlots`/native synthesis |

The residual risk is a wrong assumption about a stack effect or about jasmin's `.limit` default — not about the algorithms, whose arithmetic was checked independently.

## Exam-Relevant Points

1. **The sieve in bytecode.** Zero-filled `boolean[]`, `baload`/`bastore`, first mark at `2p`, `j <= n` with length `n+1`, `dup` to test and store at once.
2. **`invokespecial` rationale**, and the JDK 1.0 binary-compatibility bug with `invokenonvirtual A/f()`; `ACC_SUPER` as the switch.
3. **Frame layout**: `locals | ret addr | caller Method* | operands`, `operands = locals + max_locals + 3`, arguments reused as parameters.
4. **`walkUpStack` is the contract**: `stack[operands−3]` and `stack[operands−2]` must stay in sync with `startMethod`.
5. **Native methods are synthetic two-instruction bodies** (`DoNativeMethod` + return), and their arguments live in the locals area.
6. **`Log::notimpl` throws**, so an unimplemented instruction aborts the run — the skeleton fails at the first unknown opcode, not at the end.

## Open Questions

- **Does `invokespecial`'s receiver check survive nestmates?** Since Java 11 private members of a nest may be invoked across classes; the selection rule in (b) is unchanged, the receiver check is relaxed. Outside the sheet.
- **Is `A.j` supposed to be modified?** The sheet never mentions it; it prints `args.length`, so it is either the trivial warm-up or a template to overwrite.
- **How strict is MiniVM's inference at label joins?** `Primes.j` joins `incJ` from `goto 22` with an empty stack and falls through from `loopJ` (after `bastore`, also empty) — consistent, but only the real `inferStackTypes` could confirm it on a loaded class.
- **`SumUp` vs `SumUp2`** in MiniVM's tests: the sheet names `SumUp`, the zip also ships `SumUp2.java`; the second presumably needs `getstatic` or `StringBuilder` and is not required.
