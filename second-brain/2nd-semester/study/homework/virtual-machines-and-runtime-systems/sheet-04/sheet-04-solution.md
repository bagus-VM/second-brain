---
title: "Virtual Machines and Runtime Systems — Exercise Sheet 4 Solution (Prolog, Logic Programming in Java)"
tags: [homework, virtual-machines, semester-2, prolog, logic-programming, java]
course: "Virtual Machines and Runtime Systems"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[unification-and-backtracking]]", "[[warren-abstract-machine]]"]
---

# Exercise Sheet 4 — Prolog, Logic Programming in Java

*Virtual Machines and Runtime Systems, WS 2026/27 (Dr. Armin Größlinger)*
*Sheet: `04.pdf` — due Thursday 12.11.2026, 18:00; discussion Friday 13.11.2026.*
*Hand-in is optional ("Submissions" folder in Stud.IP).*

| Problem | Deliverable here | State |
|---------|------------------|-------|
| 1(a) `leq` | `sheet-04.pl`, clause pair + generation trace | **hand-executed, not run** |
| 1(b) `allleq` | same file, sheet's example traced | **hand-executed, not run** |
| 1(c) `sorted` | same file, both sheet queries traced | **hand-executed, not run** |
| 1(d) Java | three predicate groups in `Main.java`'s style (code below) | **written, never compiled — hand-executed** |

Files: `sheet-04.pl` (the Prolog deliverable) and `prolog/` (the shipped skeleton,
copied unchanged from
`raw/lectures/Virtual Machine and Runtime System/Ubung/Sheet_4_Prolog,_Logic_Programming_in_Java-_discussion_on_November_13/prolog.zip`).

> **Environment note — read this before the traces.**
> This host has **no Prolog and no Java**: `swipl` and `prolog` are absent (the sheet says SWI-Prolog is
> installed *only in the CIP pool*, at `/home/groessli/bin/swipl`), and `java`/`javac` are absent and
> must not be installed. Therefore:
> * nothing in `sheet-04.pl` was loaded into an interpreter — the answers are **derived by hand**;
> * nothing in part (d) was compiled or run;
> * the one thing that *was* executed is a **~200-line Python port** of the engine
>   (`Str`, `Var`, the trail, `Str.unify`, and the predicates written in CPS exactly as in the Java
>   below), run under `python3` in the scratch directory. It is a *model of the code*, not the code.
>   Its output is quoted verbatim where it is used, and every number below is labelled either
>   **derived** (hand trace) or **model** (that port).

---

## Problem 1 — numbers and lists as compound terms

The sheet fixes the encoding, so there is nothing to design: `z` and `s/1` for numerals, `nil` and
`cons/2` for lists, `add/3` given as the model answer for how to recurse over them.

```prolog
add(z, B, B).                        % z + B = B
add(s(A), B, s(C)) :- add(A, B, C).  % A + B = C  =>  s(A) + B = s(C)
```

Both given clauses pattern-match on the **first** argument and let the second and third be whatever
they are — which is why `add` can also compute `3 + X = 5`. The three predicates asked for have the
same shape. Full source: `sheet-04.pl`.

### (a) `leq(A, B)` — A ≤ B

```prolog
leq(z, _).                        % 0 <= anything
leq(s(A), s(B)) :- leq(A, B).     % s(A) <= s(B)  iff  A <= B
```

**Why exactly two clauses suffice.** Every pair of numerals is either `z`/`s^k` (clause 1 matches) or
`s^m`/`s^n`; clause 2 strips one `s` from both sides and recurses. If `A` is a numeral and `B` is `z`
with `A ≠ z`, no head matches — `s(_)` never unifies with `z` — so `leq(s(z), z)` fails. If `B` is a
variable, clause 2 binds it to `s(_)` and recurses, which is what produces *answers* rather than a
single truth value.

**Clause 1 binds nothing.** `leq(z, B)` is a fact with a variable second argument: unifying it with
`leq(z, X)` binds `X` to the anonymous variable in the head, which is unbound, so `X` is still free
afterwards. That is deliberate — it is the reason `leq` works as a generator in (c).

**What it will not do.** `leq(z, foo)` succeeds. The predicate constrains only the constructor
structure it inspects, and clause 1 inspects nothing; there is no type check anywhere. For numerals
the relation is correct; for anything else it is vacuously generous.

### (b) `allleq(A, L)` — A ≤ every element of L

```prolog
allleq(_, nil).
allleq(A, cons(B, L)) :- leq(A, B), allleq(A, L).
```

The empty list is **vacuously** true for every `A` — including an unbound one — which is why clause 1
takes `_` rather than a numeral pattern. The recursive clause decomposes the list one element at a
time and puts `leq(A, B)` first: a conjunction is solved left to right, and testing the head first
prunes before the recursive call.

The sheet's example

```prolog
?- allleq(s(z), cons(s(z),cons(s(s(z)),nil))).
```

traced (**derived**):

| step | goal | clause | binding / result |
|---|---|---|---|
| 1 | `allleq(s(z), cons(s(z),R))` | 2 | `B = s(z)`, `L = cons(s(s(z)),nil)` |
| 2 | `leq(s(z), s(z))` | 2 | `A₁ = z`, `B₁ = z` |
| 3 | `leq(z, z)` | 1 | true |
| 4 | `allleq(s(z), cons(s(s(z)),nil))` | 2 | `B = s(s(z))`, `L = nil` |
| 5 | `leq(s(z), s(s(z)))` | 2 | `A₁ = z`, `B₁ = s(z)` |
| 6 | `leq(z, s(z))` | 1 | true |
| 7 | `allleq(s(z), nil)` | 1 | true |

→ `true`, as the sheet states. The model agrees: 1 solution, 24 `unify` calls.

Counter-example worth keeping: `allleq(s(s(z)), cons(z,nil))` fails at step `leq(s(s(z)), z)` — no
head matches, so the conjunction dies and there is no second clause of `allleq` to try. Model: 0
solutions, 8 `unify` calls.

### (c) `sorted(L)`

```prolog
sorted(nil).
sorted(cons(_, nil)).
sorted(cons(A, cons(B, L))) :- leq(A, B), sorted(cons(B, L)).
```

With list sugar the last clause is `sorted([A,B|L]) :- leq(A, B), sorted([B|L]).` — it consumes **one**
element per step and passes the tail on *with its head still attached*, so the pair `(A,B)` becomes
the pair `(B,C)` on the next call and the last pair is compared by the same clause as the first. No
special case for the final pair, and the singleton clause is what terminates the recursion.

Two-element lists never reach clause 2: their tail is `cons(B,nil)`, which clause 2 requires to be
`nil`. Clause 2 exists **only** for singletons. And "ascending" means **non-decreasing**: `leq`
admits equality, so `sorted(cons(z,cons(z,nil)))` is true.

#### Query 1 — ground input

```prolog
?- sorted(cons(z,cons(s(z),cons(s(s(s(z))),nil)))).      % [0,1,3]
```

**Derived** trace:

| step | goal | clause | binding / result |
|---|---|---|---|
| 1 | `sorted([z,s(z),s(s(s(z)))])` | 3 | `A = z`, `B = s(z)`, `L = cons(s(s(s(z))),nil)` |
| 2 | `leq(z, s(z))` | 1 | true — clause 1 matches at once, clause 2 would need `s(_)` on the left |
| 3 | `sorted([s(z),s(s(s(z)))])` | 3 | `A = s(z)`, `B = s(s(s(z)))`, `L = nil` |
| 4 | `leq(s(z), s(s(s(z))))` | 2 → 1 | `leq(z, s(s(z)))` → true |
| 5 | `sorted([s(s(s(z)))])` | 2 | tail is `nil` → true |

→ **`true`**, one answer, because the query is ground. Model: 1 solution, 37 `unify` calls.

#### Query 2 — partially instantiated input, the interesting one

```prolog
?- sorted(cons(z,cons(X,cons(s(s(s(z))),nil)))).          % [0,X,3], X free
```

**Derived** trace:

| step | goal | clause | binding / result |
|---|---|---|---|
| 1 | `sorted([z,X,s(s(s(z)))])` | 3 | `A = z`, `B = X`, `L = cons(s(s(s(z))),nil)` |
| 2 | `leq(z, X)` | 1 | true, **`X` still free** — clause 1 binds nothing observable |
| 3 | `sorted([X, s(s(s(z)))])` | 3 | `A = X`, `B = s(s(s(z)))`, `L = nil` |
| 4 | `leq(X, s(s(s(z))))` | 1 | `X = z` (first answer) |
| 5 | `sorted([s(s(s(z)))])` | 2 | singleton → true |
| 6 | *on backtracking* | 2 | `X = s(A₁)`, then `leq(A₁, s(s(z)))` → `A₁ = z`, so `X = s(z)` |
| 7 | *again* | 2 | `X = s(s(z))` |
| 8 | *again* | 2 | `X = s(s(s(z)))` |
| 9 | *again* | — | `leq(X, s(s(s(z))))` exhausted → backtrack into step 1: `sorted` has no further clause → fail |

Four answers, in this order:

```prolog
X = z ;
X = s(z) ;
X = s(s(z)) ;
X = s(s(s(z))).
```

Model: 4 solutions, 69 `unify` calls — same four, same order.

**The point of the query.** `leq` is a *generator*: clause 1's head unifies `X` with `z`, clause 2's
head unifies it with `s(_)` and recurses. Had `leq` been written as a test — comparing with `==`,
or dispatching on instantiation — `leq(X, s(s(s(z))))` would either fail or leave `X` unbound, and
`sorted` would answer once or not at all. The sheet's second query is chosen to make that difference
visible, and it is the single most examinable idea on the sheet.

A second, subtler point: step 2 succeeds *before* `X` is constrained, and Prolog does not re-check it
afterwards. That is sound only because nothing can bind `X` to something `leq(z, ·)` would reject —
`z` is the minimum. Reverse the two goals and the same program still works, but for a reason that
does not generalise to arbitrary predicates.

---

## Problem 1(d) — the same three predicates in Java

### What `prolog.zip` contains

One IntelliJ module `Prolog/` (six `.java` files, 330 lines, plus `Prolog.iml`; the six sources are
copied to `prolog/`, the `.iml` is not):

| File | Lines | Content |
|---|---|---|
| `src/prolog/Term.java` | 13 | abstract base class: `Term deref()`, `String toString()` |
| `src/prolog/Str.java` | 93 | constants and compound terms (`name` + `List<Term> args`), `toString` in `f(a,b)` syntax, static `unify` |
| `src/prolog/Var.java` | 75 | one variable (`Term binding`) plus the **trail** — `Stack<Set<Var>>` with `initTrail` / `pushTrail` / `popTrail` / `resetVars` / `bind` |
| `src/prolog/Continuation.java` | 10 | `@FunctionalInterface { void call(); }` |
| `src/Main.java` | 126 | worked examples: `edge` over `a→b→c→d`, `path/2` in two clauses, `conc/3` (append) and `sublist/2`; `query()` is active, `query_sublist()` is commented out |
| `src/Lambda.java` | 13 | a `Function<Integer,Integer>` demo printing `1..10` — nothing to do with Prolog, and the only reason it is there is to show the lambda syntax the engine's continuations use |

There is **no** `prg.pl`, no build file, no test harness, no Prolog parser and no reader — the module
is a library of hand-written clauses, and the `[prg].` line in the sheet's note refers to files *you*
write for the Prolog part.

### The engine, in one paragraph

No goal list, no choice-point stack. A predicate is a `static void` method taking a `Continuation`
plus the clause's arguments. Each clause of a predicate is its own method; a clause that matches runs
its body and calls `cont.call()`, which *is* the rest of the computation (this is continuation-passing
style — the "rest of the query" is a closure). The alternatives of a predicate are three calls
sandwiched between `Var.pushTrail()`, `Var.resetVars()` after each, and `Var.popTrail()`.

`Var.bind` records the variable in `trail.peek()`, i.e. the **innermost** set; `resetVars()` unbinds
exactly that set and clears it. So the undo granularity is one *clause boundary of the enclosing
predicate*: bindings made while a clause is running survive for the whole clause — which is what lets
the continuation see them — and disappear before the next clause starts. A conjunction is nested
continuations, and each nested predicate pushes its own trail level, so the inner predicate's undo
never touches the outer clause's bindings.

Two invariants this relies on, worth stating because they are what a wrong implementation breaks:

1. **`unify` is never called without an enclosing trail level.** `query()` calls `Var.initTrail()`,
   which pushes a base level, so there is always one to record into; a call to `unify` before
   `initTrail()` would throw `EmptyStackException` from `trail.peek()`.
2. **A bound variable is never rebound.** `unify` dereferences both sides first, so `bind` is only
   ever applied to an *unbound* variable — the trail set therefore never needs to distinguish first
   from later bindings.

What the design **cannot** do: a cut, if-then-else, or any undo finer than a clause boundary (a single
clause with a conjunction has no trail level of its own, so a failing second goal leaves the first
goal's bindings in place until the enclosing predicate resets). There is also no `copy_term`, no
occurs check, no arithmetic, and `trail` is `static` — one engine per JVM, not thread-safe.

### The three predicates

Paste into `Main.java` (or a new class with `import prolog.*;` and `import static prolog.Str.unify;`).
Convention: `pN` = clause *N* of `p`, and `p` = the dispatcher that owns the trail level.

```java
// ---- leq(A,B):  A <= B ------------------------------------------------
// leq(z,B).   --  the head's second argument is the anonymous variable, so it binds nothing
static void leq1(Continuation cont, Term A, Term B) {
    if (unify(new Str("z"), A))
        cont.call();
}

// leq(s(A),s(B)) :- leq(A,B).
static void leq2(Continuation cont, Term A, Term B) {
    Term A1 = new Var();
    Term B1 = new Var();
    if (unify(new Str("s", A1), A) && unify(new Str("s", B1), B))
        leq(cont, A1, B1);
}

static void leq(Continuation cont, Term A, Term B) {
    Var.pushTrail();
    leq1(cont, A, B);
    Var.resetVars();
    leq2(cont, A, B);
    Var.resetVars();
    Var.popTrail();
}

// ---- allleq(A,L):  A <= every element of L ----------------------------
// allleq(A,nil).
static void allleq1(Continuation cont, Term A, Term L) {
    if (unify(new Str("nil"), L))
        cont.call();
}

// allleq(A,cons(B,L)) :- leq(A,B), allleq(A,L).
static void allleq2(Continuation cont, Term A, Term L) {
    Term B  = new Var();
    Term L1 = new Var();
    if (unify(new Str("cons", B, L1), L))
        leq(() -> allleq(cont, A, L1), A, B);      // conjunction = the rest as a closure
}

static void allleq(Continuation cont, Term A, Term L) {
    Var.pushTrail();
    allleq1(cont, A, L);
    Var.resetVars();
    allleq2(cont, A, L);
    Var.resetVars();
    Var.popTrail();
}

// ---- sorted(L) --------------------------------------------------------
// sorted(nil).
static void sorted1(Continuation cont, Term L) {
    if (unify(new Str("nil"), L))
        cont.call();
}

// sorted(cons(_,nil)).
static void sorted2(Continuation cont, Term L) {
    Term H = new Var();
    Term T = new Var();
    if (unify(new Str("cons", H, T), L) && unify(new Str("nil"), T))
        cont.call();
}

// sorted(cons(A,cons(B,L))) :- leq(A,B), sorted(cons(B,L)).
static void sorted3(Continuation cont, Term L) {
    Term A  = new Var();
    Term B  = new Var();
    Term L1 = new Var();
    if (unify(new Str("cons", A, new Str("cons", B, L1)), L))
        leq(() -> sorted(cont, new Str("cons", B, L1)), A, B);
}

static void sorted(Continuation cont, Term L) {
    Var.pushTrail();
    sorted1(cont, L);
    Var.resetVars();
    sorted2(cont, L);
    Var.resetVars();
    sorted3(cont, L);
    Var.resetVars();
    Var.popTrail();
}
```

Three things in that code that are not obvious:

- **`leq1` ignores `B`.** The Prolog head `leq(z, _)` also unifies `B` with a fresh variable, which is
  a no-op; writing `unify(new Var(), B)` here would be faithful but pointless. Do not "fix" it into
  `unify(new Str("z"), B)` — that would turn the generator into a test and break query 2.
- **`new Str("s", A1)` is built fresh on every call**, and `sorted3` builds `cons(B,L1)` twice (once
  to match, once to pass on). `unify` is structural, so equal-but-distinct terms unify; nothing here
  needs identity.
- **The dispatcher resets after the *last* clause too**, before `popTrail()`. Without it, bindings
  from the last clause survive into the caller's arithmetic — visible as wrong answers only at the
  second level of nesting, which is why it is easy to miss.

### Driver and expected output

Same shape as `Main.query()`:

```java
public static void main(String[] args) {
    Var.initTrail();
    Term X = new Var();
    Term list = new Str("cons", new Str("z"),
                new Str("cons", X,
                new Str("cons", new Str("s", new Str("s", new Str("s", new Str("z")))),
                         new Str("nil"))));
    sorted(() -> System.out.println("Solution: X=" + X), list);
}
```

**Expected output (derived, then model-checked — never run; there is no JDK here):**

```
Solution: X=z
Solution: X=s(z)
Solution: X=s(s(z))
Solution: X=s(s(s(z)))
```

Four lines, same four bindings in the same order as the Prolog answer — which is the point of the
exercise: the CPS engine reproduces depth-first, left-to-right resolution with clause-level undo.
Note that `Str.toString` prints `cons(a,nil)`, never `[a]`; the Java side has no list syntax, so
`X=s(s(z))` is the only rendering available.

### Does the shipped `Main` itself work?

`query()` asks `path(S, c)` over `edge(a,b) edge(b,c) edge(c,d)`. **Derived** answer: two solutions,
`S=b` (via clause 1, the direct edge) then `S=a` (via clause 2, `a→b→c`), and the search terminates
because `d` has no outgoing edge, so `path(d,c)` fails on both clauses. Model: **2 solutions, 54
`unify` calls** — and it matches the worked example on [[unification-and-backtracking]] exactly, which
is a nice independent check on the shipped code.

```java
// query_sublist(), commented out in main(): sublist(S, [a,b,c])
// S=nil, cons(a,nil), cons(a,cons(b,nil)), cons(a,cons(b,cons(c,nil))),
// S=nil, cons(b,nil), cons(b,cons(c,nil)), S=nil, cons(c,nil), S=nil
```

10 solutions including the empty list four times — `sublist/2` as defined is *contiguous sublist*, and
`conc(L1,L2,L)` enumerates the split point outermost, which is why the order groups by start position.
Model: 10 solutions, 74 `unify` calls.

---

## What was run, and what was not

| Claim | Status |
|---|---|
| `sheet-04.pl` loads in SWI-Prolog and the three predicates are accepted | **not verified** — no Prolog here; the source is syntax-checked by eye only (clauses, `.` terminators, no operators beyond `:-` and `,`) |
| Query 1 → `true` | **derived** by hand; **model-checked** (1 solution, 37 `unify` calls) |
| Query 2 → 4 answers `X = z, s(z), s(s(z)), s(s(s(z)))` | **derived**; **model-checked** (4 solutions, 69 calls, same order) |
| `allleq` example → `true`; `allleq(s(s(z)),[z])` → fail | **derived**; **model-checked** (1 / 0 solutions) |
| The Java in (d) compiles | **not verified** — no `javac`, and installing one is out of scope on this host |
| The Java in (d) prints the four `Solution: X=…` lines | **derived**; **model-checked** by the same port used above |
| `Main.query()` → `S=b`, then `S=a` | **derived**; **model-checked** (2 solutions, 54 calls) |
| `query_sublist()` → 10 solutions as listed | **derived**; **model-checked** (74 calls) |

The port is the only thing that actually executed: `python3`, ~200 lines, mirroring `Str`/`Var`/`Term`,
`Str.unify`, the static trail stack-of-sets, and the predicates written in CPS with the same
clause-per-method split. Its residual risk is the usual one — if the port and the Java are wrong in
the *same* way, this check cannot see it. What it does rule out is arithmetic or ordering mistakes in
hand traces, which is where the real errors would have been (the four-answer count in query 2 is
exactly such a count).

## Open Questions

- **`leq(z, _)` accepts non-numerals.** `leq(z, foo)` and even `sorted([z,foo])` succeed. Any guard
  changes query 2's answer count, so the sheet cannot be read as requiring one — but an examiner can
  ask, and the honest answer is "the relation is only defined on numerals; the clauses do not enforce
  the domain."
- **`main` runs `query()` unconditionally**, so running the module to test (d) also prints the path
  solutions first. Cheap to change, worth knowing before you diff outputs.
- **Where do (d)'s predicates go?** The sheet says "extend prolog.zip" and stops. A new `Sheet04`
  class would avoid editing `Main`, but then `unify` must be imported statically and `main` written
  there — the note above keeps everything in `Main`'s style because that is what the skeleton
  demonstrates.
- **The `trail` is `static`.** Two engines (or two threads) cannot coexist. Irrelevant for the sheet,
  relevant if you extend the skeleton towards a real Prolog.
- **No occurs check.** `unify(X, cons(a,X))` loops forever on `deref`. The sheet does not mention it,
  and none of the three predicates can construct a cyclic term.
