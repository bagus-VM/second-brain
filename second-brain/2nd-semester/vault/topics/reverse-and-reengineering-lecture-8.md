---
title: "Reverse- and Reengineering — Lecture 8: Dataflow Analysis"
tags: [topic, reverse-and-reengineering, semester-2, static-analysis, dataflow-analysis]
course: "Reverse- and Reengineering"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[reverse-and-reengineering-lecture-7]]", "[[data-flow-analysis]]", "[[lattice]]", "[[monotone-framework]]"]
---

## One-line Summary

Lecture 8 turns the pointer/call-graph machinery of lectures 6–7 into a general dataflow framework:
constraints over a CFG, lattices and monotone transfer functions, a worklist that computes the
least fixed point, and sign analysis as the worked instance — plus the OO call-resolution
ladder from name/arity to CHA, RTA and VTA.

## Core Map

```text
Dataflow Analysis (08-DataflowAnalysis.pdf, 45 slides)
├── CFA example: inc/dec/ide
│   ├── generated constraints on the AST
│   ├── least solution ⟦f⟧ = {inc, dec, ide}
│   └── call/return edges complete the interprocedural CFG
├── OO call resolution
│   ├── simple: all methods named m with matching arity
│   ├── CHA: restrict to the declared receiver type's subtree
│   ├── RTA: restrict to classes actually instantiated with new
│   └── VTA: propagate variable types intraprocedurally
├── Flow-sensitivity
│   ├── pointer analysis is usually flow-insensitive (AST)
│   └── constant propagation needs the CFG and flow sensitivity
├── Lattice machinery
│   ├── partial order, upper/lower bounds, LUB/GLB
│   ├── complete lattice, top/bottom, height
│   ├── powerset, product, map and flat lattices
│   └── monotone and extensive functions
├── Fixed points
│   ├── unique least fixed point on a finite-height lattice
│   ├── naive iteration from ⊥
│   └── worklist with a dependency map
└── Sign analysis
    ├── Vars → {⊥, +, -, 0, ?}
    ├── declaration/assignment/other-node constraints
    ├── abstract evaluation of operators
    └── fixpoint and worklist tables; precision improvements
```

## Key Concepts at a Glance

| Page | What this lecture contributes |
|---|---|
| [[class-hierarchy-analysis]] | The OO call-resolution ladder and the A/B `foo` example. |
| [[rapid-type-analysis]] | Instantiation-set filtering and the VTA contrast. |
| [[data-flow-analysis]] (Semester 1) | The general gen/kill and IN/OUT framework this lecture instantiates. |
| [[lattice]] (Semester 1) | Orders, bounds, complete lattices and the powerset construction. |
| [[monotone-framework]] (Semester 1) | Monotone transfer functions and the fixed-point guarantee. |
| [[iterative-data-flow-analysis]] (Semester 1) | The worklist algorithm and its complexity. |
| [[sign-analysis]] (Semester 1) | The sign domain and abstract operators, here used on a loop. |
| [[abstract-interpretation]] (Semester 1) | Why the least fixed point is a sound over-approximation. |

## Lecture Structure

Slides 2–5 are the bridge from lecture 7. The `inc/dec/ide` example generates constraints on the
AST; the least solution is `⟦inc⟧={inc}`, `⟦dec⟧={dec}`, `⟦ide⟧={ide}`,
`⟦f⟧={inc,dec,ide}`, `⟦foo⟧={foo}`, `⟦main⟧={main}`. That solution is what makes it possible
to add call and return edges to the interprocedural CFG: the CFG is needed for dataflow, but the
call targets are themselves a dataflow result.

Slides 6–10 are object-oriented call resolution. The simplest analysis takes every method named
`m` with the right arity. **Class Hierarchy Analysis** restricts that set to the part of the
hierarchy rooted at the declared type of the receiver. **Rapid Type Analysis** restricts it
further to classes that actually occur in `new` expressions. The A/B example makes the difference
visible: with `B p = new B(); p.foo(); A q = p; q.foo();`, simple analysis gives
`{A::foo(), B::foo()}` for both calls, CHA gives `{B::foo()}` for `p.foo()` but
`{A::foo(), B::foo()}` for `q.foo()`, and RTA gives `{B::foo()}` for both. Slide 9 names
**Variable Type Analysis**, which propagates type information intraprocedurally, as a further
refinement.

Slide 11 is the flow-sensitivity distinction. Pointer analysis is usually flow-insensitive because
it runs on the AST and ignores control flow; constant propagation needs flow sensitivity because
the value of `a` depends on which assignments have executed. This is why the same program can
have a flow-insensitive points-to solution and a flow-sensitive constant solution.

Slides 12–21 build the lattice vocabulary: partial orders (reflexive, antisymmetric, transitive),
upper and lower bounds, least upper bounds and greatest lower bounds, complete lattices, unique
top and bottom, powerset lattices, height, product lattices ordered pointwise, map lattices, and
flat/lifted lattices. The deck's question slides are diagrams; the text layer does not preserve
their answers, so the structural claims above are the ones that can be read.

Slides 22–27 add monotone functions (including the multi-argument and composition cases),
extensive functions, and the fixed-point theorem: on a finite-height lattice every monotone
function has a unique least fixed point, obtained by iterating from `⊥`. The "lattice points as
answers" picture places the least fixed point between the true answer and the useless top
answer, which is the soundness statement.

Slides 28–32 instantiate the monotone framework: one constraint variable per CFG node, monotone
constraints relating neighbours, and the combined function `f(x1,…,xn)` whose least fixed point is
the analysis result. The naive algorithm starts at `(⊥,…,⊥)` and iterates until nothing changes.

Slides 33–40 are the application. The sign lattice is `⊥ ⊑ {+, -, 0} ⊑ ?`, states are maps
`Vars → Sign`, declarations set variables to `⊥`, assignments update one variable with
`eval(JOIN(b), E)`, and other nodes copy the join of their predecessors. The worked example
`var a,b; a=42; b=a+input; a=a−b;` reaches `(a,?),(b,?)` after two iterations. Slide 40 notes
that precision can be recovered with a richer lattice and larger abstract-operator tables.

Slides 41–44 are the worklist algorithm. `dep(v)` records the nodes that use `v`'s variable; when
`x_i` changes, only `dep(v_i)` is re-added. The sign example's worklist is `[1,2,3,4] → [2,3,4]
→ [3,4] → [4] → []`. Slide 44 suggests priority-queue worklists and SCC-based ordering as further
improvements.

## Exam-Relevant Points

1. **CFA before dataflow.** Function pointers make the call graph a dataflow result; the least
   solution supplies the call/return edges.
2. **CHA vs RTA.** CHA uses the declared type's subtree; RTA uses the classes actually
   instantiated. On the A/B example, `q.foo()` is `{A::foo(),B::foo()}` under CHA but
   `{B::foo()}` under RTA.
3. **Flow sensitivity is a choice, not a detail.** Pointer analysis is usually flow-insensitive;
   constant propagation is not.
4. **The fixed-point theorem has two hypotheses:** a finite-height lattice and monotone transfer
   functions. Then the least fixed point exists and is unique, and iteration from `⊥` finds it.
5. **The worklist is an optimization, not a different answer.** It computes the same least fixed
   point by reprocessing only dependents of changed nodes.
6. **Sign analysis is a map lattice.** Join is pointwise; assignments update one component with
   abstract evaluation.
7. **The sign lattice loses magnitude.** `+ − (−)` is `+`, but `− + +` is `?`; this is why loops
   often converge to top even when a concrete run stays negative.

## Connections

- [[reverse-and-reengineering-lecture-7]] — the pointer/CFA machinery that produces the call
  graph.
- [[reverse-and-reengineering-exercise-8]] — the homework that computes a CFA solution, lattice
  bounds and a sign fixpoint.
- [[data-flow-analysis]] — the Semester-1 gen/kill and IN/OUT framework.
- [[lattice]] — the order/lattice reference.
- [[monotone-framework]] — the fixed-point guarantee.
- [[iterative-data-flow-analysis]] — the worklist algorithm.
- [[sign-analysis]] — the sign-domain reference, including its richer variants.
- [[class-hierarchy-analysis]] and [[rapid-type-analysis]] — the OO call-resolution pages.

## Open Questions

- **Several slides are diagrams with no text.** The Hasse-diagram question slides and the
  abstract-operator table do not extract; the answers are not reconstructed beyond what the
  worked examples show.
- **The formula layer is damaged in places.** The LUB/GLB definitions and some lattice products
  arrive as `latexml` fragments; the prose statements are used instead of the broken symbols.
- **VTA is named but not developed.** Only the one-line description "perform intraprocedural
  control flow analysis" is present.
- **The deck's sign example uses `input`, so its final state is top.** The homework's loop is a
  separate example, solved on the exercise page.
- **The richer 8×8 sign lattice is mentioned without its table.** The precision improvement is
  asserted, not specified.