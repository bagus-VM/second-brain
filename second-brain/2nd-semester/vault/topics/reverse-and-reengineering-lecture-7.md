---
title: "Reverse- and Reengineering — Lecture 7: Pointer Analysis"
tags: [topic, reverse-and-reengineering, semester-2, static-analysis, points-to-analysis]
course: "Reverse- and Reengineering"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[reverse-and-reengineering-lecture-6]]"]
---

## One-line Summary
Lecture 7 takes the pointer setting from lecture 6 and finishes it: pointers are normalised into six
statement forms, Andersen's subset constraints are solved by a cubic DAG-plus-bitvector worklist that
collapses cycles, Steensgaard's unification trades precision for almost-linear time, and control-flow
analysis recovers the call graph the CFG needs before any dataflow analysis can start.

## Core Map

```
Pointer analysis (Winter 2026/27, Prof. Dr-Ing. Christian Hammer, 43 slides)
├── Why pointers break dataflow            (slides 2–5)
│   ├── *x = 42; *y = -87; z = *x  →  is z 42 or -87? undecidable without aliasing
│   ├── TIP with pointers: E → &X | alloc | *E | null; S → *X = E; computed calls
│   ├── heap pointers are weak: alloc is one cell, only linear structures
│   └── cells = {alloc-i} ∪ {X}; Locs = {&p | p ∈ Cells}; allocation-site abstraction
├── Obtaining points-to information         (slide 6)
│   └── address-taken: all alloc-i, plus X when &X occurs; type filter as refinement
├── Pointer normalisation                   (slide 7)
│   └── six forms: X = alloc | &Y | Y | *Y; *X = Y; X = null   (concept page: pointer-normalization)
├── Andersen's analysis                     (slides 9–11)
│   ├── one set variable per cell over 2^Locs
│   ├── five constraint shapes, one per normalised statement
│   └── unique least solution, O(n³) worst case, O(n²) observed for Java
├── The cubic solver                        (slides 12–18)
│   ├── framework: tokens, variables, t ∈ x and t ∈ x ⇒ y ⊆ z
│   ├── DAG of variables + one bitvector per node + per-bit pair lists
│   ├── add singleton / add inclusion, propagate bits, collapse cycles
│   └── O(n³) with the accounted parts                    (concept page: cubic-constraint-solver)
├── Worked example and its cost             (slides 19–25)
│   ├── p=alloc; x=y; x=z; *p=z; p=q; q=&y; x=*p; p=&z
│   ├── pt(p) = {alloc-1, y, z}, pt(q) = {y}
│   └── cubic time bottleneck
├── Steensgaard's analysis                  (slides 27–32)
│   ├── assignments are bidirectional; equalities, not subsets
│   ├── term variables with one unary constructor &t; unification never fails
│   ├── union-find: MakeSet / Find / Union, almost linear
│   └── same example: pt(p) = pt(q) = {alloc-1, x, y, z} — coarser
└── Control-flow analysis for TIP           (slides 34–42)
    ├── function pointers make the CFG depend on dataflow, which needs the CFG
    ├── CFA on the AST: tokens are functions, `[[v]]` is a set of functions
    ├── rules for definitions, assignments, direct and computed calls
    └── least solution feeds the call/return edges of the interprocedural CFG
```

## Key Concepts at a Glance

| Page | One-line idea |
|------|---------------|
| [[pointer-normalization]] | Six canonical statement forms plus temporaries, so constraint generation has one case per shape. |
| [[cubic-constraint-solver]] | Include-constraints over sets solved as a DAG of bitvectors, with SCCs merged; O(n³). |
| [[andersens-points-to-analysis]] (Semester 1) | Subset-based, precise; this deck supplies the solver behind it. |
| [[steensgaards-points-to-analysis]] (Semester 1) | Equality-based, almost linear; this deck derives it as term unification. |
| [[points-to-analysis]] (Semester 1) | The general problem, allocation-site abstraction and alias reasoning. |
| [[tip-language]] | The language the constraints are defined on; non-type-safe, so `a = &a` is legal. |
| [[unification-and-backtracking]] | The term-unification machinery Steensgaard's instance uses, minus backtracking. |
| [[control-flow-graph]] (Semester 1) | What CFA must approximate before the interprocedural CFG exists. |

## Lecture Structure

Slides 2–3 pose the problem the whole deck answers. With `*x = 42; *y = -87; z = *x;` the value of
`z` is undecidable until you know whether `x` and `y` are aliases; TIP is extended with `&X`, `alloc`,
`*E`, `null`, the store statement `*X = E` and computed calls `(E)(E, …, E)`. Heap pointers stay weak —
`alloc` allocates one cell and only linear structures can be built — and function pointers are set
aside until the end. Slides 4–6 fix the abstraction: `Cells` holds one `alloc-i` per allocation site
plus one `X` per variable, `Locs = {&p | p ∈ Cells}`, one abstract cell stands for many concrete ones,
and the analysis is a flow-insensitive may analysis run on the AST. Address-taken is the trivial
baseline, refined by dropping type-mismatched cells in a typed language.

Slide 7 is normalisation. Slides 9–11 give Andersen's constraints, one per form, plus the claim that
they fit the cubic framework, that the solution is unique and minimal, and that it costs `O(n³)` —
`O(n²)` in practice for Java — while remaining flow-insensitive but *directional*, because an
assignment still points the flow of values one way. Slides 12–18 build the solver: the framework, the
graph and bitvector data structure, the two ways of adding a constraint, bit propagation, and cycle
collapsing. Slides 19–24 run it on the eight-statement example and print `pt(p)` and `pt(q)`. Slide 25
accounts for the cubic bound, naming the *cubic time bottleneck*. Slides 27–31 derive Steensgaard's
analysis as unification over terms `&t`, solved with union-find; slide 32 gives a second example in
which an extra `b1 = &c2` couples two independent chains. Slides 34–42 turn to control-flow analysis:
function pointers make the set of callees depend on dataflow, dataflow needs a CFG, so CFA approximates
the CFG first, on the AST, and slide 41's least solution `⟦f⟧ = {inc, dec, ide}` supplies the call and
return edges of slide 42's interprocedural CFG. Slide 43 credits Møller's Aarhus course.

## Exam-Relevant Points

1. **The question behind everything.** A pointer analysis answers "what locations can this pointer
   point to"; the deck's opening example is unanswerable without it, and that is the justification for
   the whole lecture (slide 2).
2. **Allocation-site abstraction.** `Cells = {alloc-i} ∪ {X}`, `Locs = {&p | p ∈ Cells}`; one abstract
   cell may stand for arbitrarily many concrete cells, and that choice is what makes the analysis
   finite (slide 4).
3. **Six normalised forms.** `X = alloc`, `X = &Y`, `X = Y`, `X = *Y`, `*X = Y`, `X = null`;
   temporaries make every sub-expression a name. The deck accepts the cost ("potentially introduces
   lots of temporary variables") and knowingly ignores uninitialised cells (slide 7).
4. **Andersen, five constraint shapes.** `X = alloc` gives `[[X]] ∋ &alloc-i`; `X1 = &X2` gives
   `[[X1]] ∋ &X2`; `X1 = X2` gives `[[X1]] ⊇ [[X2]]`; `X1 = *X2` gives `&α ∈ [[X2]] ⟹ [[X1]] ⊇ [[α]]`;
   `*X1 = X2` gives `&α ∈ [[X1]] ⟹ [[α]] ⊇ [[X2]]` (slide 9). `X = null` has no row.
5. **The solver is not Andersen-specific.** Any constraint system of the two shapes `t ∈ x` and
   `t ∈ x ⇒ y ⊆ z` is in the cubic framework, and the unique minimal solution is the least one because
   solutions are closed under intersection (slide 12).
6. **Why the solver is correct at every step.** Each variable is a DAG node with a `k`-bit vector;
   conditional constraints sit in per-bit pair lists until their bit is set, then become edges. The
   bitvectors always hold the minimal solution of the constraints seen so far (slide 13).
7. **Cycles are merged, not iterated.** A new edge that closes a cycle merges the nodes, unions their
   bitvectors, concatenates their pair lists and remaps variables to the merged node (slide 18).
8. **The cost breaks into thirds.** O(n) tokens and variables, O(n) singleton and O(n²) conditional
   constraints, O(n²) edges, O(n) bits per node; cycle collapsing, pair lists and bit propagation each
   cost O(n³), so the bound is O(n³) (slides 12, 25).
9. **Steensgaard is unification.** `X = Y` unifies the terms; `X = &Y` links `⟦X⟧ = &⟦Y⟧`; `X = *Y`
   and `*X = Y` each introduce a fresh `α` and unify through it. Only one constructor exists, so
   unification never fails (slide 27).
10. **Precision is the price of speed.** On the deck's example Andersen gives `pt(p) = {alloc-1, y, z}`
    and `pt(q) = {y}`; Steensgaard gives `pt(p) = pt(q) = {alloc-1, x, y, z}`, because `p = q`,
    `x = y`, `x = z` and `p = &z` chain the terms into one class, dragging `alloc-1`, `x`, `y` and `z`
    together.
11. **CFA approximates the CFG.** Tokens are functions; every AST node gets a set variable; computed
    calls generate constraints only for functions whose signature fits, and for typeable programs only
    for type-correct ones (slides 37–38). The trivial answer (all functions) is sound and useless.
12. **CFA feeds the CFG, not the other way round.** CFA is flow-insensitive and lives on the AST
    because the CFG does not exist yet; the interprocedural CFG is built afterwards from the CFA result
    (slides 35, 41–42).

## Worked Example

The deck's example (`p = alloc; x = y; x = z; *p = z; p = q; q = &y; x = *p; p = &z;`), recomputed
with the solver rather than transcribed. Tokens are `&alloc-1, &y, &z`; the deck prints
`{&a, &y, &z}` and sets `p`'s first bit, so its first token is really `&alloc-1`. Trace in program
order, though the flow-insensitive result does not depend on that order:

| Statement | What the solver does | `p` | `q` | `x` | `y` | `z` |
|---|---|---|---|---|---|---|
| `p = alloc` | set bit `&alloc-1` on `p` | 100 | 000 | 000 | 000 | 000 |
| `x = y` | edge `y → x` | 100 | 000 | 000 | 000 | 000 |
| `x = z` | edge `z → x` | 100 | 000 | 000 | 000 | 000 |
| `*p = z` | `&alloc-1` is set, so edge `z → alloc-1`; pair `(z,y)` parks on the `&y` bit of `p`, `(z,z)` on its `&z` bit | 100 | 000 | 000 | 000 | 000 |
| `p = q` | edge `q → p` | 100 | 000 | 000 | 000 | 000 |
| `q = &y` | set `&y` on `q`, propagate along `q → p`; `p`'s parked `&y` pair fires, adding edge `z → y` (nothing to carry, both empty) | 110 | 010 | 000 | 000 | 000 |
| `x = *p` | `&alloc-1` set, so edge `alloc-1 → x`; `&y` is already set, so edge `y → x` appears at once; pair `(z,x)` parks on `&z` | 110 | 010 | 000 | 000 | 000 |
| `p = &z` | set `&z` on `p`; its list fires, adding edges `z → z` and `z → x`; `z` holds nothing, so propagation stops | 111 | 010 | 000 | 000 | 000 |

Final: `pt(p) = {alloc-1, y, z}`, `pt(q) = {y}`, and `pt(x) = pt(y) = pt(z) = ∅`. The empty sets are
correct and worth understanding: `y` and `z` are variables that are never assigned a location, so the
constraints `[[x]] ⊇ [[y]]`, `[[x]] ⊇ [[z]]`, `&α ∈ [[p]] ⟹ [[α]] ⊇ [[z]]` and
`&α ∈ [[p]] ⟹ [[x]] ⊇ [[α]]` all contribute nothing. The conditional edges exist in the graph; their
triggers just lead to empty nodes. This matches slide 24 and the slides' bitvectors, which show `x`,
`y`, `z` at all zeros throughout.

## What this deck adds over the Semester-1 pages

Semester 1 already carries the general problem ([[points-to-analysis]]), the subset algorithm
([[andersens-points-to-analysis]]) and the equality algorithm ([[steensgaards-points-to-analysis]]),
including the `O(n³)` vs almost-linear contrast and a worked example on C pointers. This deck does not
repeat that. What it adds:

- **Normalisation as a prerequisite, in full.** The six forms, the temporaries, and the explicit
  decision to ignore uninitialised cells are stated as the preconditions of constraint generation —
  formalised on [[pointer-normalization]]. Semester 1 assumes the four C/Java statement kinds without
  asking whether the source is in a form where one constraint per statement is enough.
- **A solver, not just a fixed point.** Semester 1 says "solve to the least fixpoint". The deck gives
  the actual machine: one DAG node per variable, `k`-bit vector per node, a pair list per bit, two
  insertion procedures, bit propagation, and SCC merging on cycle creation — on
  [[cubic-constraint-solver]], together with the per-component `O(n³)` accounting that names the cubic
  time bottleneck.
- **The cubic framework as a general result.** Tokens, variables over token subsets, and the two
  constraint shapes are stated independently of pointers, so CFA and points-to are two instances of one
  solver.
- **Steensgaard as term unification.** Semester 1 presents it as union of equivalence classes. The deck
  makes the term algebra explicit — term variables and the single constructor `&t`, the axiom
  `&α1 = &α2 ⟹ α1 = α2`, and the observation that unification cannot fail with one constructor — which
  is why the cost drops to union-find.
- **The same example run through both algorithms.** The deck's `pt(p) = {alloc-1, y, z}` versus
  `pt(p) = {alloc-1, x, y, z}` is one program, two answers, and the difference is not cosmetic: the
  unification that makes `p = q` cheap also drags the variable cells `x`, `y` and `z` into the same
  class as the heap cell, so `p` appears to target three variables it never targets.
- **Control-flow analysis for computed calls**, including the CFA constraint rules, the
  `inc`/`dec`/`ide` example, and the construction of the interprocedural CFG from the CFA result. None
  of that is in Semester 1's dataflow material, which starts from a given CFG.
- **Direction in a flow-insensitive analysis.** The deck's phrase: flow-insensitive but *directional*,
  because an assignment still says which way values travel. That distinction is the usual exam trap.

## Connections

- [[reverse-and-reengineering-lecture-6]] — defines TIP, allocation-site abstraction and Andersen's
  constraint table; this deck starts from normalisation and never re-derives them.
- [[pointer-normalization]] — the rewrite pass that makes one constraint per statement possible.
- [[cubic-constraint-solver]] — the DAG/bitvector machine and its cycle collapsing.
- [[points-to-analysis]], [[andersens-points-to-analysis]], [[steensgaards-points-to-analysis]] — the
  Semester-1 pages carrying the concept and both algorithms.
- [[tip-language]] — the language whose non-type-safety makes `a = &a` legal in homework 7's third
  program.
- [[unification-and-backtracking]] — the general unification view Steensgaard's instance is a special
  case of (no backtracking, one constructor).
- [[control-flow-graph]] — what CFA approximates before it exists.
- [[data-flow-analysis]] — what consumes the CFG that CFA helps build.
- [[reverse-and-reengineering-exercise-7]] — the sheet that exercises this deck.
- [[reverse-and-reengineering]] — the course.

## Open Questions

- The deck promises interprocedural points-to, null-pointer analysis and flow-sensitive points-to
  analysis on its agenda (slides 8 and 26) and delivers none of them in this deck. Whether they arrive
  in lecture 8 is not stated in the ingested material.
- Whether the six normalised forms are claimed to preserve semantics is not stated. `r = &(*q)`
  becomes `t = *q; r = &t`, which is equivalent only while `t` is defined; with uninitialised cells
  ignored, that condition is dropped without comment.
- The deck gives no bound on how many temporaries normalisation introduces, and no evidence on whether
  the extra cells cost precision in Andersen's analysis (they visibly do in Steensgaard's — homework 7
  question 1 shows the temporary merging with a real cell).
- Slide 32's "another example" figure is not legible in the extraction, so the claimed difference
  between the two algorithms on that program cannot be quoted as numbers.
- The agenda lists interprocedural points-to between CFA and null-pointer analysis; the deck stops at
  the interprocedural CFG, so the relationship between CFA and the points-to analysis of earlier slides
  (which runs first?) is not stated.
- The deck's reference is one line, "Static Program Analysis, Anders Møller, Aarhus University", with
  no chapter or edition, and several slides carry textbook figure fragments (Section 9.2, Exercises
  9.5/9.6) that the deck does not otherwise reference.
- **Extraction damage, recorded rather than repaired.** The PDF's symbol font did not survive: slide 11
  prints `pt(X) = { ∈ Cells | & ∈ ⟦X⟧}` with both `α` glyphs missing, slide 9 shows the string
  "X a l l o c" as loose letters, slides 11 and 27 carry stray `𝛼` glyphs outside the constraint rows,
  and slide 27's `X = *Y` and `*X = Y` rows read "⟦Y⟧=& ⋀ ⟦X⟧= where is fresh" — the `α` and the
  distinguished term variable are gone. Slide 19 lists the tokens as `{&a, &y, &z}` although its first
  constraint adds `&alloc-1`, and slide 28's caption (`pt(p) = pt(q) = {alloc-1, y, z}`) contradicts the
  unification result printed on the same slide (`{alloc-1, x, y, z}`, which recomputation confirms).
  Figures on slides 14, 17 and 32 are reduced to empty boxes or floating `1`s, so the deck's remaining
  visual content cannot be quoted.
