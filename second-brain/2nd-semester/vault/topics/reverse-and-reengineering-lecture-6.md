---
title: "Reverse- and Reengineering — Lecture 6: Static Program Analysis"
tags: [topic, reverse-and-reengineering, semester-2, static-analysis]
course: "Reverse- and Reengineering"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[reverse-and-reengineering-lecture-5]]"]
---

## One-line Summary
Lecture 6 introduces static program analysis, motivates it as a decided over-approximation of undecidable questions, and defines the TIP toy language and the points-to analysis setting (allocation-site abstraction and Andersen's constraints) the course builds on.

## Core Map

```
Static program analysis (Winter 2026/27, Prof. Dr-Ing. Christian Hammer)
├── Motivation: null pointers, deadlocks, SQL injection, crashes (slides 2–3)
├── Why analysis is hard
│   ├── behaviour is undecidable for Turing-complete languages (slide 4)
│   ├── soundness vs completeness (slide 5)
│   └── Rice's theorem: any non-trivial property is undecidable (slide 6)
├── The way out: over-approximation
│   ├── false positives, but safe answers (slides 7–13)
│   └── may (could) vs must (guaranteed) answers (slide 9)
├── A language small enough to analyse: TIP (slides 18–23)
│   ├── while language + arithmetic, non-type-safe comparison, non-deterministic input
│   ├── functions, heap allocation, function pointers, no pointer arithmetic
│   └── AST (flow-insensitive) and CFG (single entry/exit) representations (slides 23–25)
└── Analysing programs with pointers (slides 26–34)
    ├── allocation-site abstraction: cells and locations
    ├── may points-to sets, absence of aliasing
    ├── address-taken analysis and pointer normalisation
    └── Andersen's constraint generation and a worked example
```

## Key Concepts at a Glance

| Page | One-line idea |
|------|---------------|
| [[tip-language]] | The course's toy language: a while language with heap allocation, functions and function pointers; each analysis uses a subset. |
| [[points-to-analysis|Points-to analysis]] (Semester 1) | Allocation-site abstraction plus may points-to sets. This deck's TIP formulation is in "What this deck adds" below. |
| [[andersens-points-to-analysis|Andersen's analysis]] (Semester 1) | The subset-based algorithm; the deck's constraint generation is a TIP-notation instance of it. |
| [[rices-theorem]] | Any non-trivial property of program behaviour is undecidable — the reason analyses must over-approximate (Semester 1). |
| [[soundness-and-completeness]] | Soundness makes "true" answers trustworthy; completeness is unattainable in general (Semester 1). |
| [[abstract-interpretation]] | The over-approximation framework the lecture's "Maybe" answers fit into (Semester 1). |
| [[data-flow-analysis]] | A constraint system solved to a fixed point has the same shape as the data-flow framework (Semester 1). |
| [[reverse-and-reengineering-lecture-5]] | The prior lecture's CFG structuring is the control-flow analysis this deck defers. |

## Lecture Structure

The deck (35 slides, "Static Program Analysis", Winter 2026/27, slides based on Anders Møller's Aarhus course) opens with motivating bugs — a null `l.next`, a possible deadlock between two mutexes locked in opposite orders, and a SQL injection through `stmt.executeQuery` (slides 2–3). Slide 4 defines static analysis as analysing behaviour without executing, notes it is undecidable for any Turing-complete language, and lists the properties it can nevertheless approximate. Slides 5–6 give the soundness/completeness definitions and Rice's theorem, sketched by reduction to the halting problem. Slides 7–13 explain the escape: take an over-approximation, accept false positives, and balance scalability against precision. Slide 14 lists the features that make real languages hard — higher-order functions, objects, dynamic binding, exceptions, reflection, inheritance, loops, `eval` — motivating the toy language choice. Slides 15–16 show a null/dangling-pointer example and real tools (Facebook Infer, Coverity, AppScan, AbsInt, Cppcheck). Slides 18–23 define TIP; slides 23–25 give its AST and CFG. Slides 26–34 do pointers: the `*x = 42` ambiguity, heap pointers, cells and locations, points-to sets, address-taken and pointer normalisation, and Andersen's analysis with a worked example. Slide 35 lists references.

## Exam-Relevant Points

1. Static analysis approximates behaviour without running the program; because the question is undecidable, the answer is an over-approximation with false positives (slides 4, 7).
2. Soundness is `analysis(P) = true` implies `P` satisfies the property; completeness is the converse. In general you cannot have both (slide 5).
3. Rice's theorem: every non-trivial behavioural property of a Turing-complete language is undecidable (slide 6).
4. Answers may be *must* (guaranteed) or *may* (could happen); points-to is a *may* analysis that is still safe for proving absence of aliasing (slide 9).
5. TIP is a while language with heap allocation, functions and function pointers, no pointer arithmetic, non-type-safe comparison (0 = false), and non-deterministic `input` (slides 18–21).
6. Allocation-site abstraction names one abstract cell `alloc-i` per allocation site and `X` per variable; `Locs = {&p | p ∈ Cells}`; one abstract cell may stand for many concrete cells (slide 28).
7. Address-taken is the trivial analysis: include all `alloc-i`; include `X` if `&X` occurs. Andersen's refines it with subset constraints solved to a fixed point (slides 30, 33).
8. Pointer normalisation forces six canonical forms so every sub-expression is named; it deliberately ignores uninitialised cells (slide 31).

## Connections

- [[reverse-and-reengineering-lecture-5]] — the previous deck structured a CFG; this one defers control-flow analysis and does the pointer analysis that runs before it.
- [[points-to-analysis]], [[andersens-points-to-analysis]], [[steensgaards-points-to-analysis]] — the Semester-1 pages carrying the general concept and the two algorithms.
- [[tip-language]] — the new concept page this lecture introduces, and the language the pointer analysis is defined on.
- This deck **adds** what the Semester-1 theory pages do not: the concrete [[tip-language]], the points-to setting with allocation-site abstraction and may sets, and the address-taken and Andersen's material. The general framework behind it is in [[abstract-interpretation]], [[rices-theorem]], [[soundness-and-completeness]] and [[data-flow-analysis]] (all Semester 1), which cover the theory but not this language or these constraints.
- [[software-analysis]] — the broader discipline this lecture is an instance of (Semester 1).
- [[reverse-and-reengineering]] — the course whose later analyses (control flow, interprocedural) build on this deck's setting.

## What this deck adds over the Semester-1 pages

The general concept and both algorithms already exist in Semester 1 ([[points-to-analysis]],
[[andersens-points-to-analysis]], [[steensgaards-points-to-analysis]]); this deck does not repeat them.
What is specific to it and is not on those pages:

- **Allocation-site abstraction, stated concretely.** The set of abstract cells `Cells` holds one
  `alloc-i` per allocation site plus one `X` per program variable, and `Locs = {&p | p ∈ Cells}`.
  One abstract cell may stand for many concrete memory cells at runtime (slide 28).
- **The constraint-variable formalism.** For every cell `c`, a set variable ranges over locations,
  written as a function from `Cells` to `2^Locs`; a variable's points-to set is the value of its own
  cell's variable. This notation is the deck's, and it is what makes the constraints below readable
  (slide 33).
- **Andersen's constraints in TIP notation**, one per normalised statement:

  | Statement | Constraint |
  |-----------|------------|
  | `X = alloc` | the cell of `X` gains `&alloc-i` |
  | `X1 = &X2` | the cell of `X1` gains `&X2` |
  | `X1 = X2` | the cell of `X1` includes the cell of `X2` |
  | `X1 = *X2` | for every `&alpha` in the cell of `X2`, the cell of `X1` includes the cell of `alpha` |
  | `*X1 = X2` | for every `&alpha` in the cell of `X1`, the cell of `alpha` includes the cell of `X2` |

  The constraints are solved to the least fixed point. The cell/location notation is written with
  double brackets in the deck; it is spelled out in words here because the literal brackets collide
  with Obsidian's wikilink syntax.
- **Address-taken analysis** as the trivial baseline: include every `alloc-i` cell, and include the
  cell `X` whenever `&X` occurs anywhere in the program. For a typed language the deck offers the
  refinement of dropping cells whose types do not match, and concludes it is "sometimes good enough"
  and "clearly very fast to compute" (slide 30).
- **Pointer normalisation** into six canonical forms — `X = alloc`, `X = &Y`, `X = Y`, `X = *Y`,
  `*X = Y`, `X = null` — with temporaries introduced so that every sub-expression is named, and with
  the explicit decision to ignore that declared and allocated cells start uninitialised (slide 31).
- **The deck's worked example.** The program `p = alloc; x = y; x = z; *p = z; p = q; q = &y;
  x = *p; p = &z;` solves to `pt(p) = {alloc-1, y, z}` and `pt(q) = {y}` (computed, and consistent
  with slide 34). Because the analysis is flow-insensitive, the later `p = q` and `p = &z` do not
  kill the earlier `p = alloc`: all three targets stay in `pt(p)`. This is the example exercise 6.3
  and 6.4 build on.


## Open Questions

- The agenda slide promises Steensgaard's analysis, control-flow analysis, interprocedural points-to, null-pointer analysis and flow-sensitive points-to analysis; none are developed in this deck.
- The PDF extraction garbles several figures (the approximation diagrams on slides 10–12 and the CFG drawing on slide 25); only the legible textual claims are used here.
- The deck does not state a fixed-point algorithm or complexity for Andersen's analysis, only the constraints and one example.
