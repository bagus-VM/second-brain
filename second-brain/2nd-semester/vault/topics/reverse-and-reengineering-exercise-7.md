---
title: "Reverse- and Reengineering — Homework 7 Overview (Andersen vs Steensgaard)"
tags: [topic, reverse-and-reengineering, semester-2, exercise, static-analysis]
course: "Reverse- and Reengineering"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[reverse-and-reengineering-lecture-7]]"]
---

## One-line Summary
Homework 7 runs Andersen's and Steensgaard's analyses by hand on three small programs and asks for the
efficiency comparison; the sheet is explicitly not for submission.

## Core Map

```
Homework 7 (dated 01.12.2026; not for submission)
├── Q1  z=&x; w=&a; a=42; if (a>b) { *z=&a; y=&b; } else { x=&b; y=w; }
│   ├── 1. all Andersen constraints, solved
│   ├── 2. all Steensgaard constraints, solved
│   └── 3. which is faster, justified
├── Q2  a=&c; c=&b; b=&a; b=a; *b=c; d=*a;   → show d may point to c
└── Q3  a=alloc-1; while (1==1) { b=&a; a=b; }
    ├── 1. Andersen's points-to
    └── 2. precision difference against Steensgaard's
```

## Key Concepts at a Glance

| Page | What the sheet practices |
|------|--------------------------|
| [[points-to-analysis]] | Allocation-site abstraction and the may-points-to reading of every answer. |
| [[andersens-points-to-analysis]] | Q1.1, Q2 and Q3.1: subset constraints, one per normalised statement. |
| [[steensgaards-points-to-analysis]] | Q1.2 and Q3.2: equality constraints and their precision loss. |
| [[cubic-constraint-solver]] | Q1.3: the `O(n³)` side of the efficiency answer. |
| [[pointer-normalization]] | Q1's `*z = &a` needs a temporary before it is a constraint. |
| [[tip-language]] | All three listings are TIP fragments; the non-type-safe arithmetic is why `a` is both an `int` and a target of `&a`. |
| [[reverse-and-reengineering-lecture-7]] | Constraint tables, the worked example and the complexity slide this sheet tests. |

## Exercise Structure

**Question 1** gives a ten-line program with one `if`/`else`. Two branches write the *same* cells
(`z` is dereferenced in the then-branch, `w` is copied in the else-branch), which is the point: a
flow-insensitive analysis must take both, so `y` ends up with two possible targets and `x` with two as
well. Part 1 asks for Andersen's constraints and their solution, part 2 for Steensgaard's, part 3 for
the efficiency argument. The `a = 42` line is a red herring for the constraint table — a constant
assignment to a non-pointer cell generates no points-to constraint.

**Question 2** gives a six-line program whose assignments form a cycle `a → c → b → a`, then breaks it
with a copy (`b = a`), a store through the cycle (`*b = c`) and a load through the cycle (`d = *a`). The
task is to show that `d` may point to `c` — which requires the fixed point, not one pass, because `pt(b)`
grows in the second sweep.

**Question 3** gives the smallest program that makes the two algorithms disagree visibly: `a` receives
an allocation, then the loop makes `b` point at `a` and `a` copy `b`, so `a` points to itself as well as
to the heap cell. The loop is irrelevant to a flow-insensitive analysis — it contributes its two
assignments once — and the sheet uses it to make the self-loop structural.

The sheet says it is not for submission and encourages bringing prepared solutions to the tutorial;
worked solutions and the verified answer sets are in
`study/homework/reverse-and-reengineering/hw07.md` with the solver in `hw07-verify.py`.

## Exam-Relevant Points

- **One constraint per statement, two shapes.** `X = &Y` and `X = alloc` are "add a token"; `X = Y` is
  inclusion; `X = *Y` and `*X = Y` are conditional inclusions that fire per target of the dereferenced
  pointer.
- **The `if` costs nothing.** Both branches contribute constraints; no path merging, no condition
  evaluation (`a > b` is not analysed), no killing of earlier assignments.
- **`a = 42` generates no constraint.** Only pointer assignments matter; the cell `a` is in `Cells`
  because `&a` occurs, and its points-to set stays empty.
- **Order does not matter, but direction does.** The analyses are flow-insensitive; `p = q` and `q = p`
  still differ, because inclusion has a direction.
- **Steensgaard's answer must be justified by a unification trace**, not by "union everything". The
  trace is: each `&` writes a pointee edge, each copy unifies two terms, and unifying terms unifies
  their pointees.
- **Efficiency has a one-line justification and a caveat.** Andersen is `O(n³)` worst case (cubic
  framework, slide 25); Steensgaard is almost linear via union-find, so it is faster; the deck also notes
  `O(n²)` in practice for Andersen on Java.
- **Precision differences are visible at the cell level.** In Q1 only `w`'s set differs (`{a}` vs
  `{a,b}`) plus a temporary leaking into `z`'s set; in Q2 everything collapses; in Q3 the heap cell is
  fused with a variable.

## Connections

- [[reverse-and-reengineering-lecture-7]] — the deck that supplies both constraint tables and the
  complexity accounting.
- [[andersens-points-to-analysis]] and [[steensgaards-points-to-analysis]] — the Semester-1 pages with
  the general algorithms and a C-pointer worked example.
- [[cubic-constraint-solver]] — what "cubic" means concretely, for Q1.3.
- [[pointer-normalization]] — why Q1's `*z = &a` is two constraints, not one.
- [[reverse-and-reengineering-exercise-6]] — the previous sheet, which asked for constraints without
  solving them; this one asks for the solutions.
- [[reverse-and-reengineering]] — the course page.

## Open Questions

- The sheet is not for submission; no discussion date is stated beyond the printed 01.12.2026, which is
  also in the future relative to this ingestion.
- Q1.3 asks "which analysis is more efficient" without saying whether the comparison is worst case,
  observed, or asymptotic — the answer differs in emphasis (`O(n³)` vs `O(n α(n))` worst case, versus
  `O(n²)` in practice for Andersen on Java, which is still worse than near-linear).
- The sheet does not say whether temporaries introduced by normalisation count as cells in the answers;
  they do change Steensgaard's sets, so an answer that ignores them and one that includes them will not
  match character for character.
- Q2 says "show", not "compute"; whether the expected answer is the full points-to table or only the
  derivation of `c ∈ pt(d)` is not stated.
