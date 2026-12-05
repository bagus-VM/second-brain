---
title: "Rapid Type Analysis"
tags: [concept, reverse-and-reengineering, semester-2, static-analysis, call-graph]
course: "Reverse- and Reengineering"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[class-hierarchy-analysis]]", "[[data-flow-analysis]]"]
---

## One-line Summary

Rapid Type Analysis refines CHA by keeping only the classes that the program actually
instantiates with `new`, so a call through an `A` reference can resolve to `{B::foo()}` when `B`
is the only allocated subclass.

## Core Intuition

CHA's imprecision comes from classes that exist in the hierarchy but never in the running
program. RTA removes exactly those. It computes the set of classes instantiated anywhere in the
program, then intersects the CHA candidate set with the implementations belonging to those
classes.

The result is still a may-analysis and still context-insensitive: it does not know which
allocation reaches which call site. But it is strictly more precise than CHA whenever the program
does not instantiate every subclass, which is the common case. The lecture's phrasing is that
RTA restricts the hierarchy to classes "actually used in the program in new expressions".

VTA is the next step named in the lecture. Instead of a single program-wide instantiation set,
Variable Type Analysis propagates type information intraprocedurally, so different variables and
program points can have different candidate sets. RTA is the cheap global version; VTA is the
flow-sensitive refinement.

## Formal Definition / Statement

Let `Inst` be the set of classes `C` such that a `new C(...)` expression occurs in the program.
For a call `x.m(a1,…,ak)` with declared receiver type `T`,

```
RTA(x.m(a1,…,ak)) = { Impl(C, m, k) : C ∈ Sub(T) ∩ Inst, Impl(C, m, k) exists }.
```

Equivalently, take the CHA candidate set and remove every implementation whose class is never
instantiated. The analysis is flow-insensitive and context-insensitive; `Inst` is one global set
for the whole program.

## Key Properties

- **Strictly more precise than CHA when `Inst` is a proper subset of the hierarchy.** If every
  subclass is instantiated, RTA and CHA coincide.
- **Still a may-analysis.** Any object that exists at run time has its class in `Inst`, so no real
  target is removed.
- **One global set.** RTA does not know which `new` flows to which call; that is VTA's or a
  points-to analysis's job.
- **Cheap to compute.** Collect the `new` expressions, then filter the CHA sets; no iterative
  dataflow is required.
- **Sensitive to reflection and dynamic loading.** A class instantiated outside the analysed
  code is missing from `Inst`, which is why the closed-world assumption matters.
- **Arity and hierarchy rules are inherited from CHA.** RTA changes the class set, not the
  method-selection rule.

## Worked Example

Using the lecture's A/B program:

```java
B p = new B();
p.foo(1);
p.foo();
A q = p;
q.foo();
```

The only `new` expression is `new B()`, so `Inst = {B}`.

- `p.foo()` at line 12: CHA gives `{B::foo()}`; intersecting with `Inst` leaves `{B::foo()}`.
- `q.foo()` at line 14: CHA gives `{A::foo(), B::foo()}`; intersecting with `Inst = {B}` leaves
  `{B::foo()}`.

RTA therefore resolves both calls to the same single target. The difference from CHA is exactly
the `A::foo()` candidate that no run-time object can use, because no `A` is ever allocated.

Now add `A r = new A(); r.foo();` to the program. `Inst = {A,B}`, and RTA's answer for
`q.foo()` goes back to `{A::foo(), B::foo()}`: the global instantiation set cannot tell that the
new `A` is unrelated to `q`. This is the limitation VTA addresses by propagating types per
variable.

## Common Pitfalls

- **Treating RTA as a points-to analysis.** It does not track which object reaches which
  variable; it only knows which classes exist somewhere.
- **Forgetting the closed-world assumption.** Reflection, native code and dynamically loaded
  classes can invalidate `Inst`.
- **Expecting RTA to separate two variables of the same declared type.** It cannot; that needs
  VTA or a flow-sensitive analysis.
- **Assuming RTA is always cheaper than CHA.** It needs the instantiation scan, but the
  asymptotic difference is small; the point is precision, not a complexity class.
- **Confusing "instantiated" with "reachable from main".** A `new` in dead code still puts its
  class in `Inst` unless the analysis also does reachability.

## Connections

- [[class-hierarchy-analysis]] — the analysis RTA filters, and the A/B example.
- [[data-flow-analysis]] — the general framework for propagating type facts.
- [[points-to-analysis]] — the more precise receiver-type information RTA approximates.
- [[control-flow-graph]] — the consumer of the resolved call targets.
- [[reverse-and-reengineering-lecture-8]] — the simple/CHA/RTA/VTA ladder.
- [[reverse-and-reengineering-exercise-8]] — the lecture's companion homework on dataflow and
  sign analysis.

## Open Questions

- **The lecture gives no cost or precision measurement for RTA.** The claim is qualitative: more
  precise than CHA, cheaper than full CFA.
- **VTA is only named.** Its propagation rules and cost are not in the ingested material.
- **Reflection and dynamic class loading are not addressed.** The analysis is presented on a
  closed program, and the deck does not state how to handle classes created outside it.
- **Reachability is not part of the definition.** Whether a `new` in dead code should count is
  left open.