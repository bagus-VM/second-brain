---
title: "TIP Language"
tags: [concept, control-flow, semester-2, reverse-and-reengineering]
course: "Reverse- and Reengineering"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[abstract-syntax-tree]]", "[[control-flow-graph]]"]
---

## One-line Summary
TIP (Tiny Imperative Programming) is a miniature while-language with heap allocation, function calls and function pointers, used throughout the course so that each static analysis can be defined precisely on a language small enough to reason about.

## Core Intuition
Real programming languages are hard to analyse: the slides list function calls and higher-order functions, mutable records and objects, dynamic binding, exceptions, reflection and dynamic class loading, inheritance, loops and `eval` as the features that break naive analyses (slide 14). Rather than attack all of them at once, the course fixes a toy language that is trivial but still contains the features an analysis must confront. TIP is that language. It is a while language extended just far enough — heap allocation, functions, function pointers — and each lecture uses only the subset its analysis needs (slide 18, "will use a subset of language befitting to each analysis").

## Formal Definition / Statement
TIP is concrete syntax over integer literals `I`, variable names `X` (written `a`, `b`, `c`, ...), and the following grammar.

Statements:
```
S → S; S | X = E | output E | skip
  | if (E) {S} [else {S}] | while (E) {S}
```

Expressions:
```
E → I | X | E + E | E − E | E ∗ E | E / E
  | E > E | E == E | (E) | input
```

Two semantic points matter more than the grammar. Comparison is **not type-safe**: `0` stands for false and anything else for true. And `input` reads one value from the input stream and is **non-deterministic**; `output` writes to the output stream.

The language is then extended with functions and pointers:

```
F → f(X1, ..., Xn) { [var x1, ..., xn;] S return E }
E → f(E, ..., E) | & X | alloc | ∗ E | null | (E)(E, ..., E)
```

A function takes a number of values and returns a single value; the optional `var` block declares a list of *uninitialised* variables; function calls are expressions. There is **no pointer arithmetic**. The call form `(E)(E, ..., E)` is a *generalised call*, so a function pointer is an expression that may be called — TIP's function pointers are higher-order functions.

A **program** is a collection of functions; `main` initiates execution, arguments are read from the input stream and results are placed in the output stream, and all declared identifiers are unique.

## Key Properties
- TIP is deliberately a *subset chosen per analysis*, not one fixed language.
- Values are integers plus pointers, but comparison flattens them: `0` is false, any non-zero is true.
- `input` is non-deterministic, so every analysis question is implicitly "for all inputs".
- `var` declares **uninitialised** variables; the deck later chooses to ignore that cells start uninitialised.
- `alloc` allocates a single cell, so only linear heap structures can be built.
- No pointer arithmetic: address values come only from `&X`, `alloc` and `null`.
- Function pointers make call resolution a data-flow question, not a purely syntactic one.
- Identifiers are unique, which lets analyses treat a name as a globally distinct cell.
- The **AST** is TIP's flow-insensitive representation: each node is a variable or keyword, with no control-flow information (slide 23).
- The **CFG** is a directed graph `G = (N, E)` whose nodes `N` are program points and whose edges `E = N × N` denote possible flow of control; each function has a single entry `fentry` and a single exit `fexit`, edges may be labelled with boolean conditions (as in the true/false branches of a `while`), and `pred(v)` / `succ(v)` give a node's predecessors and successors (slides 24–25).

## Worked Example
The deck's running example is factorial, written both iteratively and recursively (slide 22):

```
ite(n) {
  var f;
  f = 1;
  while (n>0) {
    f = f*n;
    n = n-1;
  }
  return f;
}

rec(n) {
  var f;
  if (n==0) {
    f=1;
  } else {
    f=n*rec(n-1);
  }
  return f;
}
```

`ite` exercises the while/assignment/arithmetic core; `rec` exercises the function extension, since a call is an expression usable on the right of `=`. The CFG of `ite` starts at `Entry`, runs through `var f` and `f=1`, tests `while (n>0)`, and exits with `return f` — the test has a `True` edge to the body and a `False` edge to the exit, exactly the boolean-labelled branching the CFG definition allows.

## Common Pitfalls
- Treating `true`/`false` as values: comparison is not type-safe, so any non-zero integer is "true".
- Assuming `input` has a fixed value; it is non-deterministic and analyses must cover every input.
- Expecting pointer arithmetic or arrays: TIP has neither, and `alloc` yields one cell at a time.
- Assuming declarations initialise: `var` declares uninitialised variables, and the points-to analysis explicitly ignores initialisation.
- Reading the grammar as permitting repeated identifiers: the unique-identifier assumption is a deliberate simplification for the static analyses.
- Confusing the two representations: the AST is flow-insensitive, so statement ordering only becomes visible once a CFG is built.

## Connections
- [[abstract-syntax-tree]] — TIP's flow-insensitive representation lives on the AST (a Semester-1 page).
- [[control-flow-graph]] — TIP functions get a single-entry, single-exit CFG whose nodes are program points (Semester 1).
- [[points-to-analysis]] — the pointer fragment (`&X`, `alloc`, `∗E`, `null`) is exactly the setting points-to analysis works over.
- [[abstract-interpretation]] — TIP is the concrete language whose behaviour the course's over-approximations describe (Semester 1).
- [[reverse-and-reengineering-lecture-6]] — the deck that introduces TIP and defines it here.

## Open Questions
- The slides give the concrete syntax and the non-determinism of `input` but no full formal semantics of TIP; not stated in the ingested material.
- The behaviour of `null` in arithmetic and comparison is not specified; not stated in the ingested material.
- How generalised calls are resolved (which functions a function pointer may reach) is described syntactically but not analysed in this deck; not stated in the ingested material.
