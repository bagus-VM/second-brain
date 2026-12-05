---
title: "Reverse- and Reengineering — Homework 8: CFA, Lattices and Sign Analysis"
tags: [topic, reverse-and-reengineering, semester-2, exercise, dataflow-analysis, sign-analysis]
course: "Reverse- and Reengineering"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[reverse-and-reengineering-lecture-8]]", "[[cubic-constraint-solver]]", "[[sign-analysis]]", "[[lattice]]"]
---

## One-line Summary

Three exercises that make the lecture's machinery concrete: a function-pointer CFA solved to a
call target, two lattice bound computations, and a sign analysis whose loop head widens to top
because the abstract `− + +` is unknown.

## Core Map

```text
Homework 8 (08.12.2026, not for submission)
├── Q1 CFA with function pointers
│   ├── tokens: f, g, main
│   ├── direct calls f(g,a), f(g,C2): g ⊆ y, a/C2 ⊆ z, C1 ⊆ C2/C3
│   ├── computed call (y)(z): conditional rules for f, g, main
│   ├── least solution: ⟦y⟧ = {g}, integer expressions empty
│   └── call targets: f, f, and g for (y)(z)
├── Q2 lattice theory
│   ├── powerset: ⊔{{1,2},{2,3}} = {1,2,3}, ⊓ = {2}
│   └── N_k: join = max, meet = min, bottom 0, top k
└── Q3 sign analysis
    ├── CFG: init x=+, y=−, i=−; loop x=x−i; y=y+i; i=i+1
    ├── transfer functions with JOIN and abstract eval
    ├── i becomes ? after i+1; x and y follow on the next pass
    └── loop head and exit: (x,y,i) = (?,?,?)
```

## Key Concepts at a Glance

| Page | What the sheet exercises |
|---|---|
| [[cubic-constraint-solver]] | The token/conditional-constraint style used for CFA. |
| [[lattice]] | Join/meet in powerset and bounded-number lattices. |
| [[sign-analysis]] | The sign domain, abstract operators and the loop fixpoint. |
| [[iterative-data-flow-analysis]] | The worklist that computes the same least fixed point. |
| [[tip-language]] | The language of the function-pointer program. |
| [[reverse-and-reengineering-lecture-8]] | The framework the three questions instantiate. |

## Exercise Structure

**Q1** is CFA with a computed call. The tokens are the three function names, and the set variables
are the formals and call expressions. The two direct calls pass `g` into `y`, route `a` or `C2`
into `z`, and route the body result `C1` to the call result. The computed call `(y)(z)` generates
one conditional rule per possible callee; only the `g` rule fires in the least solution, because
`[[y]] = {g}`. The integer-valued expressions have empty token sets, which is not an error: CFA
tracks functions, not integers. The call targets are `f` for both direct calls and `g` for
`(y)(z)`, so the program returns `a+2`.

**Q2** is direct lattice arithmetic. In `(2^A, ⊆)`, join is union and meet is intersection, so
the two bounds are `{1,2,3}` and `{2}`. In `(N_k, ≤)`, join is `max` and meet is `min`, with
bottom `0` and top `k`.

**Q3** is the sign analysis. The initialization gives `(x,y,i) = (+,−,−)`. On the first pass,
`x = + − (−) = +`, `y = − + (−) = −`, and `i = − + + = ?`, because the sign lattice does not
track magnitude. Joining the back edge with the entry state gives `(+,−,?)` at the loop head.
On the next pass `x = + − ? = ?` and `y = − + ? = ?`, so the loop head becomes `(?,?,?)` and the
next pass confirms the fixed point. The exit state is the same. The analysis is sound and coarse:
the initialization is precise, the loop is top.

## Exam-Relevant Points

1. **CFA constraints are conditional on the operator's token set.** The computed call is the only
   place where new call edges can appear.
2. **Empty token sets for integer expressions are expected.** CFA is a function-token analysis;
   it does not compute integer values.
3. **The sign lattice has no magnitude.** `− + +` is `?`, and that single fact drives the loop to
   top.
4. **The worklist and the naive iteration compute the same least fixed point.** The worklist only
   avoids recomputing independent nodes.
5. **Join at a loop head includes the back edge.** Forgetting `X8` in `JOIN(5)` would incorrectly
   keep the initialization signs.
6. **The exit state is the loop-head state in this framework.** The condition `i <= 0` does not
   refine the abstract state.

## Connections

- [[reverse-and-reengineering-lecture-8]] — the framework and the sign-analysis example.
- [[cubic-constraint-solver]] — the constraint-solving style behind Q1.
- [[sign-analysis]] — the Semester-1 sign-domain reference.
- [[lattice]] — join/meet and the fixed-point setting.
- [[iterative-data-flow-analysis]] — the worklist algorithm.
- `study/homework/reverse-and-reengineering/hw08.md` — the full constraints, transfer functions
  and iteration table.
- `study/homework/reverse-and-reengineering/hw08-verify.py` — the assertions for all three
  questions.

## Open Questions

- **The sheet says "solve using the cubic algorithm" for a CFA instance whose non-token sets are
  mostly empty.** The solution shows the token propagation and the conditional inclusions; there
  is no large cubic worklist to run on this program.
- **The sign lattice's abstract-operator table is not printed in the text layer.** The operators
  used are the standard ones and are stated explicitly in the solution note.
- **The sheet is not for submission.** It is solved for the tutorial discussion, and the note is
  not a record of a graded deliverable.