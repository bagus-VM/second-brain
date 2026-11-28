---
title: "Cubic Constraint Solver (Points-to / CFA)"
tags: [concept, reverse-and-reengineering, semester-2, static-analysis, constraint-solving]
course: "Reverse- and Reengineering"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[andersens-points-to-analysis]]", "[[data-flow-analysis]]"]
---

## One-line Summary

A cubic-time solver for constraint systems of the form `t ∈ x` and `t ∈ x ⇒ y ⊆ z`: one DAG node per
set variable, one bitvector per node, one pair list per bit, and strongly connected components merged
as soon as a cycle closes.

## Core Intuition

Andersen's constraints all have the same two shapes. Either a variable is *known* to contain a token
(`[[X]] ∋ &Y`), or the containment of one token *implies* an inclusion between two variables
(`&α ∈ [[X1]] ⟹ [[α]] ⊇ [[X2]]`). Nothing else. That uniformity is what buys the cubic bound: there
are only two things to do, "set a bit" and "add an edge", and each can be made cheap.

The data structure makes the implication lazy. Variables are nodes in a DAG, and an inclusion
`y ⊆ z` is an edge `y → z`. A bit set in `y` must appear in every node reachable from `y`, so bits flow
along edges. A conditional constraint whose trigger bit is not yet set cannot become an edge yet, so it
is parked in a list attached to that bit; when the bit is finally set, the list is drained and every
parked pair becomes an edge.

The elegance is the invariant: at every moment, the bitvectors equal the minimal solution of the
constraints processed so far. There is no final "solve" step — the answer is always current, and adding
one more constraint preserves it.

Cycles are the one wrinkle. In a cycle, every node in it must contain exactly the union of the bits in
the cycle, so keeping them separate is pure overhead: merge them into one node with the union of their
bitvectors, concatenate their pair lists, and remap their variables.

## Formal Definition / Statement

**Framework.** Given tokens `{t_1, …, t_k}`, variables `{x_1, …, x_n}` ranging over subsets of tokens,
and constraints of exactly two shapes:

```
t ∈ x
t ∈ x  ⇒  y ⊆ z
```

there is a unique minimal solution, because the set of solutions is closed under intersection: if two
assignments satisfy all constraints, so does their pointwise intersection. Minimality is what makes the
analysis the least fixed point rather than merely *a* fixed point.

**Solver state.**

- one DAG node per variable; edges are inclusion constraints `y ⊆ z`, direction `y → z`;
- one `k`-bit vector per node, initialised to all zeros;
- for each bit `t`, a (possibly empty) list of variable pairs `(y, z)` — the conditional constraints
  waiting on `t`.

**Adding `t ∈ x ⇒ y ⊆ z`.** If bit `t` is already 1 in `x`, add the edge `y → z`. Otherwise append
`(y, z)` to the list attached to bit `t` of node `x`.

**Adding `t ∈ x`.** Set bit `t` in `x`. If `x`'s list for bit `t` is non-empty, add an edge per parked
pair and empty the list.

**Propagating.** Every newly set bit is copied along all outgoing edges from its node, transitively.

**Collapsing a cycle.** When a new edge closes a cycle, merge all nodes of the cycle into one: union
their bitvectors, concatenate their pair lists, and update the variable-to-node map.

**Cost.** `O(n)` tokens and `O(n)` variables for a program of size `n`; `O(n)` singleton and `O(n²)`
conditional constraints; `O(n²)` edges and `O(n)` bits per node. Cycle collapsing, pair-list handling
and bit propagation are each `O(n³)`, so the total is `O(n³)` — the *cubic time bottleneck*.

## Key Properties

- **Two instantiations, one machine.** Tokens are locations and variables are cells for Andersen's
  analysis; tokens are functions and variables are AST nodes for control-flow analysis. The solver does
  not change.
- **Incremental correctness.** The bitvectors hold the minimal solution of the constraints seen so far,
  so constraints can be added in any order and the result is the same (slides 13–16).
- **Lazy implications cost nothing extra.** A conditional constraint whose trigger never fires is never
  built into an edge; the parked pair just sits in a list.
- **Merging is exact, not an approximation.** In a cycle every node contains the same set, so one node
  with the union of the bitvectors is the exact solution; the merge exists to stop carrying duplicates,
  not to make the answer sound.
- **The bound is per O(n) additions.** With `O(n)` singleton constraints and `O(n²)` conditional ones,
  a naive fixed-point iteration is already "iterate until stable", but the pairwise propagation inside
  each step is what costs the third factor.
- **`O(n³)` is a ceiling.** The deck notes `O(n²)` in practice for Java; the bound is worst case.

## Worked Example

Homework 7's question 3 program, `a = alloc; while (1 == 1) { b = &a; a = b; }`, is the smallest
interesting instance; here is the deck's own example instead, because it exercises every mechanism.
Tokens `(&alloc-1, &y, &z)`, trace from the lecture page:

| Statement | Mechanism | `p` | `q` | `x` `y` `z` |
|---|---|---|---|---|
| `p = alloc` | set bit `&alloc-1` | 100 | 000 | 000 |
| `x = y`, `x = z` | edges `y → x`, `z → x` | 100 | 000 | 000 |
| `*p = z` | `&alloc-1` set → edge `z → alloc-1`; `(z,y)` parked on `&y`, `(z,z)` parked on `&z` | 100 | 000 | 000 |
| `p = q` | edge `q → p` | 100 | 000 | 000 |
| `q = &y` | `q` = 010; propagate along `q → p`, whose `&y` pair fires → edge `z → y` | 110 | 010 | 000 |
| `x = *p` | `&alloc-1` set → edge `alloc-1 → x`; `&y` set → edge `y → x`; `(z,x)` parked on `&z` | 110 | 010 | 000 |
| `p = &z` | `p` = 111, `&z` list fires → edges `z → z`, `z → x` | 111 | 010 | 000 |

`pt(p) = {alloc-1, y, z}`, `pt(q) = {y}`, `pt(x) = pt(y) = pt(z) = ∅`. The last line is the point of
the invariant: `x` has three incoming edges and still ends empty, because `y` and `z` are variables
that are never assigned a location. Edges propagate bits; they do not create them.

**Cycle collapsing, checked arithmetically.** On slide 18 three nodes `x`, `y`, `z` with vectors
`11000`, `10101`, `00100` are merged; the merged vector is printed `11101`. That is exactly the bitwise
OR: position 4 has no set bit in any of the three, and survives as 0. Nothing is lost in the merge,
which is the reason merging is sound.

## Common Pitfalls

- **Confusing the DAG with the points-to graph.** The DAG holds *constraint* inclusions; the points-to
  graph is the relation the bits encode. A cycle in the points-to graph (a variable pointing to itself)
  is not a cycle in the DAG and triggers no collapsing — homework 7 question 3 shows exactly this.
- **Forgetting to remap after a merge.** After collapsing, the variable-to-node map must point every
  merged variable at the surviving node; forgetting one silently drops that variable's constraints.
- **Propagating before adding the edge.** Adding a bit and then an edge to it is fine, but the bits
  already in the new edge's source must be propagated afterwards, or the invariant breaks.
- **Assuming a token per variable.** Tokens are *locations* (`&X`, `&alloc-i`), not variables; the
  number of tokens is `O(n)` for a program of size `n`, which is what keeps `O(n)` bits per node.
- **Believing the cubic bound is tight for real programs.** The deck says `O(n²)` in practice for Java;
  the `O(n³)` is the accounting from the worst-case shape counts, not a measurement.
- **Expecting the solver to handle `⋃` constraints.** The framework has two shapes only; anything else
  (e.g. a union of two variables into a third) must be decomposed into conditional constraints first.

## Connections

- [[andersens-points-to-analysis]] — the constraint system this solver was built for.
- [[points-to-analysis]] — where the tokens and variables come from.
- [[pointer-normalization]] — produces the one-constraint-per-statement form the solver consumes.
- [[reverse-and-reengineering-lecture-7]] — slides 12–25, the source of the framework, the data
  structure and the `O(n³)` accounting.
- [[data-flow-analysis]] — the same "least fixed point of monotone constraints" pattern, with a
  worklist instead of bitvectors.
- [[steensgaards-points-to-analysis]] — the other solver on the same problem, `O(n α(n))` because it
  unifies instead of propagating.
- [[unification-and-backtracking]] — the algorithm family that replaces propagation with merging.
- [[tip-language]] — the language the example program is written in.

## Open Questions

- The deck states `O(n³)` and `O(n²)` in practice for Java but never says where the practical bound
  comes from (fewer live cycles? smaller SCCs?). Not stated in the ingested material.
- Whether the course expects the SCC merging to be implemented (Tarjan on the DAG) or only described
  is not stated; the deck gives the merge rule and no algorithm.
- The deck does not state a worklist order for propagation, and the bound does not depend on it; whether
  any order is measurably better in practice is not discussed.
- How the solver interacts with the flow-sensitivity the agenda promises later is not stated — a
  flow-sensitive variant needs a set variable per program point, which multiplies `n` by the program
  size and makes the cubic bound the real obstacle.
