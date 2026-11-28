---
title: "Reverse- and Reengineering — Homework 6 Overview (Normalization and Points-to Analysis)"
tags: [topic, reverse-and-reengineering, semester-2, exercise, static-analysis]
course: "Reverse- and Reengineering"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[reverse-and-reengineering-lecture-6]]"]
---

## One-line Summary
Homework 6 asks students to normalise identifiers and pointers and to run address-taken and Andersen's points-to analyses on small TIP programs; the sheet is explicitly not for submission.

## Core Map

```
Homework 6 (dated 24.11.2026; not for submission)
├── Problem 1: identifier normalization — make every declared identifier globally unique
├── Problem 2: pointer normalization — rewrite into the six canonical pointer forms with temporaries
├── Problem 3: address-taken points-to — list abstract cells, compute conservative pt(X)
└── Problem 4: Andersen's constraints — write the constraint table for a given program
```

## Key Concepts at a Glance

| Page | What the sheet practices |
|------|--------------------------|
| [[tip-language]] | All four listings are TIP programs using the unique-identifier simplification, heap allocation and pointers. |
| [[points-to-analysis]] | Problems 3 and 4 exercise allocation-site abstraction, address-taken analysis and Andersen's constraint generation. |
| [[abstract-syntax-tree]] | Both normalisations are syntactic rewrites on the flow-insensitive AST (Semester 1). |
| [[reverse-and-reengineering-lecture-6]] | The lecture defines the canonical forms, the cells/locations abstraction and the constraint table. |

## Exercise Structure

Problem 1 (Identifier Normalization) gives a program with `main`, `foo` and `bar`, each declaring parameters and locals that reuse the names `x` and `a`; the task is to rename every declared identifier so that all become globally unique under the lecture's simplifying assumption.

Problem 2 (Pointer Normalization) gives a single function `foo` using `alloc`, `&x`, `*`, `**`, `&(*q)` and `**r`; the task is to rewrite it into the six canonical pointer assignment forms, introducing temporary variables where necessary.

Problem 3 (Address-Taken Points-to Analysis) gives a `main` with `alloc`, `&b`, `&a` and an `if (input)` branch; part 1 asks for all abstract cells `Cells` (allocation sites indexed `alloc-1` … `alloc-4`), part 2 for the conservative `pt(X)` of each pointer variable using the simple address-taken analysis.

Problem 4 (Andersen's Analysis Constraint Generation) gives a `main` with `alloc`, `&x`, a `∗p = ...` store and a `while (input)` loop allocating into `t`; the task is to write down the constraints generated for Andersen's points-to analysis.

The sheet states it is not for submission and encourages students to bring their own solutions to the tutorials for discussion (dated 24.11.2026). This page describes the tasks; it does not solve them.

## Exam-Relevant Points

- Identifier normalisation rests on the lecture's unique-identifier assumption; a name reused across functions must become a distinct global identifier.
- Pointer normalisation targets exactly the six forms `X = alloc`, `X = &Y`, `X = Y`, `X = *Y`, `*X = Y`, `X = null`; nested dereferences and address-of-dereference patterns need temporary variables so every sub-expression is named.
- Address-taken analysis is trivial: include every `alloc-i` cell, and include `X` whenever the expression `&X` occurs anywhere in the program. It ignores control flow entirely.
- Andersen's constraints are generated per statement, not per execution path: the `if`/`else` and `while` branches contribute their assignments as independent subset constraints on the flow-insensitive AST.
- Reassignment does not kill a target in a flow-insensitive analysis, so an `alloc` and a later `&x` both stay in the same cell's points-to set.

## Connections

- [[reverse-and-reengineering-lecture-6]] — defines TIP, allocation-site abstraction and Andersen's constraint table.
- [[tip-language]] and [[points-to-analysis]] — the two concept pages the sheet's four problems practice.
- [[abstract-syntax-tree]] — normalisation and constraint generation both work on the flow-insensitive AST (Semester 1).
- [[control-flow-graph]] — the `if` and `while` in Problems 3 and 4 have CFGs, but the analysis ignores them (Semester 1).

## Open Questions

- The sheet is explicitly not for submission; no due date or discussion date is stated beyond the printed 24.11.2026.
- The extraction preserves the program listings but not the sheet's exact formatting; the original PDF should be used for layout.
