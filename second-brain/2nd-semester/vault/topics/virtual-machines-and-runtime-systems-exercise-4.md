---
title: "Virtual Machines and Runtime Systems — Exercise Sheet 4 Overview (Prolog, Logic Programming in Java)"
tags: [topic, virtual-machines, semester-2, exercise, prolog, logic-programming, java]
course: "Virtual Machines and Runtime Systems"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[unification-and-backtracking]]", "[[warren-abstract-machine]]"]
---

## One-line Summary
Three Prolog predicates over Peano numerals and `cons` lists — `leq`, `allleq`, `sorted` — and then the same three written as clauses in the 330-line Java continuation-passing Prolog engine shipped as `prolog.zip`.

## Core Map

```
Exercise Sheet 4 (04.pdf) — due 12.11.2026 18:00, discussion 13.11.2026
│
├── Problem 1 — numbers and lists as compound terms     -> [[unification-and-backtracking]]
│   ├── z, s(z), s(s(z)), ...          numerals (one unary constructor, no arithmetic)
│   ├── nil, cons(H,T)                 lists, == [] and [H|T]
│   ├── given: add(z,B,B).  add(s(A),B,s(C)) :- add(A,B,C).
│   │
│   ├── (a) leq(A,B)       0 <= B and s(A) <= s(B) <= A <= B
│   │        two clauses; clause 1 binds nothing, so leq also *generates*
│   ├── (b) allleq(A,L)    all elements of L are >= A
│   │        recursion over cons; reuses leq as the single-step test
│   ├── (c) sorted(L)      nil / singleton / head <= second element + recurse
│   │        sheet's query 2 is partial -> 4 answers, not "true"
│   └── (d) the same three in Java, extending prolog.zip
│            -> CPS: every predicate is void m(Continuation cont, Term...)
│            -> alternatives = Var.pushTrail() ... Var.resetVars() ... popTrail()
│            -> no JDK on this host: written, hand-executed, never compiled
│
└── Note: SWI-Prolog exists only in the CIP pool (/home/groessli/bin/swipl);
    [prg]. loads prg.pl. Hand-in optional, "Submissions" folder in Stud.IP.
```

## Key Concepts at a Glance

| Page | What the sheet exercises |
|------|--------------------------|
| [[unification-and-backtracking]] | Both halves of the sheet: Prolog's own resolution, and what "backtracking" costs when you build it yourself out of continuations plus a trail. |
| [[warren-abstract-machine]] | The machinery the Java engine is imitating without the WAM: no choice-point stack, no `try_me_else`, only a trail for undoing bindings. |
| [[virtual-machines-and-runtime-systems-lecture-3]] | The lecture this sheet follows — relations, unification, backtracking, and the WAM that implements them efficiently. |
| [[virtual-machines-and-runtime-systems-exercise-5]] | The next sheet, same course: here you hand-write Prolog in Java, there you hand-write Java bytecode. |

## The Sheet

*"Exercise Sheet 4 (Prolog, Logic Programming in Java)"*, Dr. Armin Größlinger, WS 2026/27. Printed facts:

- **Due Thursday, November 12, 2026, 18:00**; **discussion Friday, November 13, 2026**.
- One problem with four parts, (a)–(d); parts (a)–(c) are Prolog, (d) is the same thing in Java.
- **Hand-in is optional**, via "Submissions" in Stud.IP — the sheet says so explicitly.
- SWI-Prolog is **only in the CIP pool**, at `/home/groessli/bin/swipl`; `[prg].` loads a file `prg.pl`.
- The sheet's own note: `cons(A,L)` is what `[A|L]` means, and `[1,2,3]` is sugar over `cons`.
- Part (d) is marked "discussed in next week's tutorial when the lecture discussed how to implement Prolog in Java" — i.e. the Java part is **not** expected to be solved before the tutorial.

## Problem 1(a) — `leq`

```prolog
leq(z, B).                          % 0 <= B, for every B
leq(s(A), s(B)) :- leq(A, B).       % s(A) <= s(B)  iff  A <= B
```

Two clauses, and the whole relation is in them: `s(A) <= z` fails because no head matches, and the recursion strips one `s` from each side until the left one is `z`. It is "less than **or equal**" precisely because the second clause fires on equal arguments and bottoms out in clause 1.

Two things to notice, both exam fodder:

1. **Clause 1 binds nothing.** `leq(z, B)` matches *any* second argument, so `leq(z, X)` succeeds with `X` still free. That is not sloppiness: it is what makes `leq` usable as a **generator** in part (c).
2. **`leq` is not a type check.** `leq(z, foo)` succeeds, because clause 1 never looks at `B`. The relation is only "less or equal" for arguments that really are numerals — see Open Questions.

## Problem 1(b) — `allleq`

```prolog
allleq(A, nil).                                   % vacuously true
allleq(A, cons(B, L)) :- leq(A, B), allleq(A, L).  % head ok, and the rest ok
```

The empty list is the base case and it is true for every `A` — `A` is below *all* of no elements. The recursive case is a conjunction in the right order: test the head first, then the tail.

The sheet's example, hand-executed:

`allleq(s(z), cons(s(z),cons(s(s(z)),nil)))`

| goal | resolution | result |
|---|---|---|
| `allleq(s(z), cons(s(z),…))` | clause 2, `B = s(z)`, `L = cons(s(s(z)),nil)` | body |
| `leq(s(z), s(z))` | clause 2 → `leq(z, z)` → clause 1 | true |
| `allleq(s(z), cons(s(s(z)),nil))` | clause 2, `B = s(s(z))` | body |
| `leq(s(z), s(s(z)))` | clause 2 → `leq(z, s(z))` → clause 1 | true |
| `allleq(s(z), nil)` | clause 1 | true |

Holds, as the sheet says. A counter-example to keep: `allleq(s(s(z)), cons(z,nil))` fails, because `leq(s(s(z)), z)` has no matching head.

## Problem 1(c) — `sorted`

```prolog
sorted(nil).                                                  % empty
sorted(cons(_, nil)).                                         % one element
sorted(cons(A, cons(B, L))) :- leq(A, B), sorted(cons(B, L)).  % >= 2 elements
```

Read with sugar: `sorted([A,B|L]) :- leq(A, B), sorted([B|L]).` The third clause consumes **one** element per step and hands the tail on with its head intact, so the last two elements are compared by the same clause as all the others — no special case for the pair, and the singleton clause is what stops the recursion.

A list of two elements never reaches clause 2 (its tail is `cons(B,nil)`, not `nil`), so clause 2 exists only for singletons. Ascending here means **non-decreasing**: `sorted(cons(z,cons(z,nil)))` is true, because `leq` allows equality.

### Query 1 — fully instantiated

```prolog
?- sorted(cons(z,cons(s(z),cons(s(s(s(z))),nil)))).
```

`[0,1,3]`. Clause 3 gives `A = z`, `B = s(z)`, `L = cons(s(s(s(z))),nil)`:

1. `leq(z, s(z))` — clause 1 matches immediately (clause 2 would need `s(_)` on the left and fails). True.
2. `sorted(cons(s(z),cons(s(s(s(z))),nil)))` — clause 3 again, `A = s(z)`, `B = s(s(s(z)))`.
   - `leq(s(z), s(s(s(z))))` → clause 2 → `leq(z, s(s(z)))` → clause 1. True.
   - `sorted(cons(s(s(s(z))),nil))` → clause 2, singleton. True.
3. Result: **`true`** — one answer, the query is ground.

### Query 2 — partially instantiated, and this is the real question

```prolog
?- sorted(cons(z,cons(X,cons(s(s(s(z))),nil)))).
```

`[0, X, 3]` with `X` free. Clause 3: `A = z`, `B = X`, `L = cons(s(s(s(z))),nil)`.

1. `leq(z, X)` — clause 1 matches and **binds nothing**; `X` is still free.
2. `sorted(cons(X, cons(s(s(s(z))),nil)))` — clause 3: `A = X`, `B = s(s(s(z)))`.
3. `leq(X, s(s(s(z))))` — now clause 1 *does* bind: it is `leq(z, …)`, so `X` unifies with `z`. And on backtracking clause 2 binds `X` to `s(_)`, recursing until `leq` bottoms out.
4. `sorted(cons(s(s(s(z))),nil))` — clause 2, singleton. True for every `X` that passed step 3.

So the query has **four** answers, `X` ∈ {`z`, `s(z)`, `s(s(z))`, `s(s(s(z)))`} — i.e. 0, 1, 2, 3:

```
X = z ;
X = s(z) ;
X = s(s(z)) ;
X = s(s(s(z))).
```

`leq` is a *generator* here, not a test: clause 1's head unifies `X` with `z`, and clause 2's head unifies it with `s(_)`. Whether your `leq` generates or only checks is the difference between 4 answers and a failure — the sheet's second query is chosen to expose exactly that.

## Problem 1(d) — the same three in Java

`prolog.zip` is one IntelliJ module, `Prolog/`, 330 lines total, **and it already contains a working Prolog engine** — what is missing is only the three predicates.

| File | Lines | Content |
|---|---|---|
| `src/prolog/Term.java` | 13 | abstract base: `deref()`, `toString()` |
| `src/prolog/Str.java` | 93 | constants and compound terms as `name` + `args`; **`Str.unify`** — deref both sides, bind a variable, else compare name/arity and recurse |
| `src/prolog/Var.java` | 75 | a variable plus the **trail**: `Stack<Set<Var>>`, `bind` records into `trail.peek()`, `resetVars()` unbinds the top set and clears it |
| `src/prolog/Continuation.java` | 10 | `@FunctionalInterface` with `void call()` — the "what to do on success" callback |
| `src/Main.java` | 126 | worked examples: `edge`/`path` over `a→b→c→d`, `conc` and a `sublist`, i.e. the *programming pattern* to copy |
| `src/Lambda.java` | 13 | 10-line Java-lambda demo, unrelated to Prolog — it exists to show that `Continuation` can be a lambda |

**The engine in one paragraph.** There is no goal list and no choice-point stack. A predicate is a `static void` method that takes a `Continuation` and the clause's arguments; each clause is tried in its own method; success calls `cont.call()`, which is the rest of the computation. Alternatives are a `pushTrail()` / `resetVars()` / `popTrail()` sandwich around the clause calls: `resetVars()` unbinds exactly the variables bound since the previous reset, so the next clause starts from a clean state. Bindings survive as long as control is still inside the clause — which is what makes the continuation see them — and vanish when control returns to the dispatcher. That is chronological backtracking with **clause-level** undo granularity, and it is exactly the trail half of [[warren-abstract-machine]] implemented naively.

**The convention.** One method per clause, `pN`, plus a dispatcher `p` that owns the trail level:

```java
// ---- leq(A,B) ---------------------------------------------------------
// leq(z,B).  -- head's second argument is the anonymous variable: no observable binding
static void leq1(Continuation cont, Term A, Term B) {
    if (unify(new Str("z"), A))
        cont.call();
}

// leq(s(A),s(B)) :- leq(A,B).
static void leq2(Continuation cont, Term A, Term B) {
    Term A1 = new Var(), B1 = new Var();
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

// ---- allleq(A,L) ------------------------------------------------------
// allleq(A,nil).
static void allleq1(Continuation cont, Term A, Term L) {
    if (unify(new Str("nil"), L))
        cont.call();
}

// allleq(A,cons(B,L)) :- leq(A,B), allleq(A,L).
static void allleq2(Continuation cont, Term A, Term L) {
    Term B = new Var(), L1 = new Var();
    if (unify(new Str("cons", B, L1), L))
        leq(() -> allleq(cont, A, L1), A, B);   // conjunction = nested continuation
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
static void sorted1(Continuation cont, Term L) {              // sorted(nil).
    if (unify(new Str("nil"), L))
        cont.call();
}

static void sorted2(Continuation cont, Term L) {              // sorted(cons(_,nil)).
    Term H = new Var(), T = new Var();
    if (unify(new Str("cons", H, T), L) && unify(new Str("nil"), T))
        cont.call();
}

static void sorted3(Continuation cont, Term L) {              // sorted([A,B|L]) :- leq(A,B), sorted([B|L]).
    Term A = new Var(), B = new Var(), L1 = new Var();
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

Driver for the second query — the same shape as `Main.query()`:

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

**Expected output — hand-executed, not run:** four lines, `Solution: X=z`, `Solution: X=s(z)`, `Solution: X=s(s(z))`, `Solution: X=s(s(s(z)))`, matching the Prolog answer exactly. Note `Str.toString` prints `cons(a,nil)`, never `[a]` — the Java side has no list syntax.

**Status here: nothing was run.** No `java`, no `javac`, no `swipl`/`prolog` on this host (only the CIP pool has SWI-Prolog), so neither the Prolog nor the Java was executed. The clauses and the Java control flow were checked by hand and then against a Python port of the same engine; full reasoning, traces and the port's output are in `study/homework/virtual-machines-and-runtime-systems/sheet-04/sheet-04-solution.md`.

## Exam-Relevant Points

1. **Two clauses for `leq`, and the first one binds nothing.** That is why `leq` can generate: `leq(X, s(s(s(z))))` has four answers, `leq(z, X)` has one and binds nothing.
2. **`allleq`'s base case is vacuous truth.** `allleq(A, nil)` for every `A`, including an unbound one.
3. **`sorted` needs three clauses**, and the singleton clause is not optional: the 2-element list never reaches it, the 1-element list always does.
4. **`sorted` is a relation, not a test.** The sheet's second query returns four answers; a version that tested with `==` instead of unifying would return none.
5. **`cons`/`nil` vs `[H|T]`.** `cons(A,cons(B,L))` is `[A,B|L]`; the sheet prints both forms and expects you to see them as one thing.
6. **CPS as a backtracking mechanism.** Success = `cont.call()`; alternative = `pushTrail` / `resetVars` / `popTrail`; conjunction = nesting the continuation; the trail records `Var` objects, not copies.
7. **Where the Java version is weaker than the WAM**: no choice-point stack, no cut, no `copy_term`, no occurs check, and undo is per clause, not per subgoal.

## Connections

- [[virtual-machines-and-runtime-systems-lecture-3]] — the deck this sheet follows: relations, unification, backtracking, and the WAM.
- [[unification-and-backtracking]] — its worked example (`path(S,c)` → `S=b`, then `S=a`) is `Main.java`'s `query()`, so the shipped Java reproduces the lecture's example line for line.
- [[warren-abstract-machine]] — the trail and the choice points the Java engine approximates with a `Stack<Set<Var>>` and continuations.
- [[virtual-machines-and-runtime-systems-exercise-3]] — the previous sheet in sequence.
- [[virtual-machines-and-runtime-systems-exercise-5]] — the next one; its Problem 3 is another "the skeleton is given, the interpreter is not" exercise.
- `raw/lectures/Virtual Machine and Runtime System/Ubung/Sheet_4_Prolog,_Logic_Programming_in_Java-_discussion_on_November_13/` — `04.pdf`, `prolog.zip`, `Submissions/`.
- `study/homework/virtual-machines-and-runtime-systems/sheet-04/sheet-04-solution.md` — worked sheet, traces and the honesty table.

## Open Questions

- **`leq(z, B)` accepts anything.** `leq(z, foo)` succeeds and so does `sorted([z, foo])`, because clause 1 never inspects `B`. Guarding it (a `number/1`-style predicate, or `var(B) -> ...` ordering) is not asked for by the sheet, and any guard changes the generator behaviour of query 2 — worth deciding deliberately, not by accident.
- **Nothing on this sheet was executed.** No `swipl` outside the CIP pool, no JDK at all. The Prolog answers and the Java output are derived, then cross-checked against a Python port of the same CPS engine — a model of the code, not the code.
- **The Java mapping is not specified.** The sheet says "extending the program prolog.zip" and nothing about method naming or how `leq`/`allleq`/`sorted` should be split into clause methods. The clause-per-method convention above is the only one the trail discipline supports directly; other splits need a trail level per alternative, which the skeleton does not provide helpers for.
- **`Lambda.java` is unexplained** — a self-contained lambda demo that nothing in `Main.java` references. Read it as the hint that `Continuation` is meant to be written as `() -> …`, which is how `Main` itself uses it.
- **The sheet has no WAM task**, although lecture 3 covers the WAM in detail and part (d) asks for the naive implementation instead. Whether the exam expects WAM-level argument (structure copying, `try_me_else`, environment/choice-point frames) is not stated.
