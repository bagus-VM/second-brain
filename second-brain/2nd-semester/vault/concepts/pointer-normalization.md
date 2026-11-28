---
title: "Pointer Normalization"
tags: [concept, reverse-and-reengineering, semester-2, points-to-analysis, static-analysis]
course: "Reverse- and Reengineering"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[points-to-analysis]]"]
---

## One-line Summary

Pointer normalization rewrites every pointer statement into one of six canonical shapes — `X = alloc`,
`X = &Y`, `X = Y`, `X = *Y`, `*X = Y`, `X = null` — introducing temporary variables so that every
sub-expression has a name.

## Core Intuition

Constraint generation is a syntax-directed table: look at one statement, emit one constraint. That
only works if statements come in a fixed, small number of shapes. Real code does not cooperate.
`*p = **q` is one statement, but it is a store through `p` of a value loaded twice through `q`; the
table would need a case for every nesting depth of `*` on each side. `r = &(*q)` has an address-of
applied to a dereference, which the table cannot express at all.

Normalization removes the nesting instead of extending the table. Every time a sub-expression is not
already a variable name, a temporary is introduced and assigned to it, bottom-up, until each statement
has at most one dereference, either on the left or on the right. The six forms are exactly the shapes
the constraint table can consume: three that put a value into a variable, one that reads through a
pointer, one that writes through a pointer, and the null literal.

The price is admitted in the deck: "Potentially introduces lots of temporary variables". The gain is
that the analysis afterwards never needs to handle composition — and since the analysis is
flow-insensitive anyway, the temporaries do not even need to respect statement order.

## Formal Definition / Statement

A program is *normalized* when every pointer-relevant statement has one of these forms, with `X`, `Y`
variables or cells:

| Form | Meaning | Andersen constraint (deck slide 9) |
|------|---------|-----------------------------------|
| `X = alloc` | allocate, take the fresh cell | `[[X]] ∋ &alloc-i` |
| `X = &Y` | address of a cell | `[[X]] ∋ &Y` |
| `X = Y` | copy a pointer value | `[[X]] ⊇ [[Y]]` |
| `X = *Y` | load through a pointer | `&α ∈ [[Y]] ⟹ [[X]] ⊇ [[α]]` |
| `*X = Y` | store through a pointer | `&α ∈ [[X]] ⟹ [[α]] ⊇ [[Y]]` |
| `X = null` | null literal | no row in the deck's table |

The rewrite rules, applied bottom-up to each statement:

- a non-variable operand on the right of `*X = Y` becomes a temporary: `*p = &x` ⟶ `t = &x; *p = t`;
- a non-variable operand on the right of `X = Y` becomes a temporary: `r = &(*q)` ⟶ `t = *q; r = &t`;
- nested dereferences are peeled one level per statement: `**p` ⟶ `t = *p; ... *t`;
- `**r = alloc` needs two temporaries: `t = *r; t2 = alloc; *t = t2`.

Two assumptions come with the definition. Variable declarations and `alloc` produce cells, and the
deck *chooses to ignore* that those cells are uninitialized — so a load from a never-assigned pointer is
analysed as if some cell had been written. And every declared identifier is assumed unique (the
unique-identifier simplification), so a temporary name cannot collide with a source name.

## Key Properties

- **Shape-preserving, not semantics-preserving-on-the-nose.** The rewrite is valid only while the
  temporaries are defined. Because uninitialized reads are ignored, the analysis never has to prove
  that condition.
- **One dereference per statement.** After normalization a statement contains at most one `*`, on one
  side — which is exactly what makes the two conditional constraint shapes sufficient.
- **Temporaries are cells too.** They enter `Cells`, they get their own set variable, and they can pick
  up targets. Andersen's analysis keeps them separate, so the original information survives one hop
  further out (`r` points at `t4`, `t4` at `q`'s targets) but a query about the original variable now
  needs the extra indirection; Steensgaard's unification does worse, merging `t` with the variable it
  was copied from into one class and changing the direct answer for that variable.
- **Flow-insensitive, so order-free.** The temporaries are a purely syntactic device; the solver does
  not care that `t = *q` appears before or after its use.
- **`&(*q)` is not simplified to `q`.** The canonical rewrite introduces a temporary instead. The
  algebraic identity holds only when `q` points somewhere valid, and the analysis deliberately does not
  know that.
- **`X = null` is a form without a constraint.** The deck lists it as one of the six but gives no row
  for it: null is not a location, so it adds nothing to `pt(X)`.

## Worked Example

Homework 6's `foo`, normalized here (the sheet asks for exactly this rewrite; the solution is not
printed on the sheet):

```
foo() {                     foo() {
  var p, q, r, x;             var p, q, r, x, t1, t2, t3, t4, t5, t6, t7;
  p = alloc;                  p  = alloc;
  *p = &x;                    t1 = &x;
                              *p = t1;
  q = alloc;                  q  = alloc;
  *q = **p;                   t2 = *p;
                              t3 = *t2;
                              *q = t3;
  r = &(*q);                  t4 = *q;
                              r  = &t4;
  **r = alloc;                t5 = *r;
                              t6 = alloc;
                              *t5 = t6;
  return *(*q);               t7 = *q;
                              return *t7;
}
```

Every statement is now one of the six forms (`return *t7` is a return, not a constraint). Note what the
four temporaries cost: `t4` is a fresh cell that is *not* `q`'s target, even though `&(*q)` denotes
exactly that target; `t5` stands for `*r`, which is `t4`. An alias-aware reader sees
`r` pointing at `t4` pointing at whatever `q` points at; the constraint generator sees only
`t4 = *q; r = &t4; t5 = *r`. The information is still recoverable — it is in the constraint system, not
lost — but it is no longer local to the statement.

## Common Pitfalls

- **Normalizing only the left-hand side.** `*X = Y` has two operands; a non-variable `Y` needs a
  temporary just as much as a nested `*X` does.
- **Forgetting that `X = *Y` and `*X = Y` are different constraints.** They generate different
  conditional shapes (one copies *out of* `Y`'s targets, the other copies *into* them); a rewrite that
  confuses the direction silently inverts the analysis.
- **Treating temporaries as free.** They are cells. In Steensgaard's analysis a temporary merged with a
  real cell changes the answer for that cell, and homework 7's first question shows it.
- **Assuming `X = null` needs no handling.** It needs none in the constraint table, but a null-pointer
  analysis (promised later on the deck's agenda, not delivered here) would need it to be *tracked*,
  which is why it is a separate form rather than an ordinary assignment.
- **Expecting the normal form to be unique.** Different peeling orders give different temporaries; the
  points-to sets of the original variables are unaffected in Andersen's analysis, but the cell count is.
- **Reading `&(*q)` as `q` inside the analysis.** True in the concrete semantics under definedness,
  false as a rewriting rule, because it presumes exactly the alias information the analysis is trying
  to compute.

## Connections

- [[points-to-analysis]] — the analysis whose constraint table dictates the six forms.
- [[reverse-and-reengineering-lecture-7]] — the deck that states the six forms and the two assumptions
  (slide 7).
- [[andersens-points-to-analysis]] — consumes the normal form, one constraint per statement.
- [[steensgaards-points-to-analysis]] — consumes it too, but unification makes temporaries visible in
  the results.
- [[cubic-constraint-solver]] — the solver that runs after normalization.
- [[tip-language]] — the language whose expression grammar (`&X`, `alloc`, `*E`, `null`, computed
  calls) produces the nesting that normalization removes.
- [[abstract-syntax-tree]] — the flow-insensitive representation the rewrite operates on.

## Open Questions

- The deck states that normalisation "potentially introduces lots of temporary variables" but gives no
  bound and no measurement of the resulting constraint count; how badly it inflates `n` in the `O(n³)`
  bound is not stated in the ingested material.
- Whether the course expects `&(*q)` to be normalised at all, or simplified to `q` on the grounds that
  it is an identity under definedness, is not stated. Homework 6's second problem contains that exact
  expression, and both readings are defensible.
- The deck chooses to ignore uninitialised cells but does not say what the analysis then reports for a
  read of an uninitialised pointer — nothing in the deck states whether that is a sound
  over-approximation for TIP or a deliberate unsoundness.
- No normal form is given for array indexing, struct fields or pointer arithmetic, because TIP has
  none; whether the course later extends the six forms is not stated.
