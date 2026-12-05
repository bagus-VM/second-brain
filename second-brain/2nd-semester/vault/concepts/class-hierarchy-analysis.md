---
title: "Class Hierarchy Analysis"
tags: [concept, reverse-and-reengineering, semester-2, static-analysis, call-graph]
course: "Reverse- and Reengineering"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[control-flow-graph]]", "[[data-flow-analysis]]", "[[rapid-type-analysis]]"]
---

## One-line Summary

Class Hierarchy Analysis resolves a virtual call `x.m(a)` by taking every implementation of `m`
with the right arity in the part of the class hierarchy rooted at the declared type of `x` —
cheaper than full CFA, but blind to the actual run-time type.

## Core Intuition

A virtual call has a receiver whose run-time class decides which method body executes. The exact
answer is a dataflow problem: which objects can `x` point to? CHA answers a cheaper question
using only the type system. If `x` is declared as `A`, the run-time object must be an `A` or a
subclass of `A`; any implementation of `m` outside that subtree is impossible. Everything inside
it remains a candidate, whether or not the program ever creates such an object.

That makes CHA a safe over-approximation with a very simple implementation. It is also
context-insensitive: it does not care where `x` came from, only what its declared type is. Two
variables with the same declared type get the same candidate set, even if one is always a `B` and
the other is always a `C`.

The lecture places CHA between two extremes. The simplest analysis ignores the hierarchy and
takes every method with the right name and arity. CHA adds the declared type. RTA adds the set of
classes actually instantiated, and VTA propagates type information through the program. Each
step is more precise and more expensive.

## Formal Definition / Statement

For a call `x.m(a1,…,ak)` where `x` has declared type `T`, let `Sub(T)` be the set of classes in
the hierarchy subtree rooted at `T`, and let `Impl(C, m, k)` be the implementation of `m` with
arity `k` selected in class `C`. Then

```
CHA(x.m(a1,…,ak)) = { Impl(C, m, k) : C ∈ Sub(T), Impl(C, m, k) exists }.
```

The analysis is a may-analysis: the result is a superset of the methods that can actually run.
It is also flow-insensitive and context-insensitive; the declared type is a static property of
the variable, not of a program point or a call site.

## Key Properties

- **Sound with respect to the type hierarchy.** Any object that can be assigned to `x` has a class
  in `Sub(T)`, so its method implementation is in the candidate set.
- **Independent of allocation.** A class that is never instantiated still contributes its
  implementations, which is why CHA can be imprecise.
- **Cheap and incremental.** The hierarchy and the declared types are enough; no dataflow
  fixpoint is required.
- **Arity is part of the key.** `foo()` and `foo(int)` are different candidates even in the same
  class.
- **The receiver's declared type, not the method's declaring class, roots the subtree.** A call
  through an `A` reference considers `A` and its descendants.
- **It is a call-graph over-approximation.** Every later analysis that uses the call graph must
  tolerate the extra edges.

## Worked Example

The lecture's example is:

```java
class A { public int foo() { … } }
class B extends A {
    public int foo() { … }
    public int foo(int i) { … }
}
main() {
    B p = new B();
    p.foo(1);      // line 11
    p.foo();       // line 12
    A q = p;       // line 13
    q.foo();       // line 14
}
```

For `p.foo()` at line 12, `p` is declared `B`, so CHA looks only in `Sub(B) = {B}` and returns
`{B::foo()}`. For `q.foo()` at line 14, `q` is declared `A`, so CHA looks in `Sub(A) = {A,B}` and
returns `{A::foo(), B::foo()}`. The call `p.foo(1)` is a different arity and resolves to
`B::foo(int)`; the simple name-plus-arity baseline would already separate it, but it would still
include both `foo()` implementations for the other two calls.

The imprecision is visible at line 14: `q` is always the `B` object created at line 10, but CHA
does not use that fact. RTA does, and returns `{B::foo()}` for both calls.

## Common Pitfalls

- **Using the run-time type instead of the declared type.** That is a more precise analysis, not
  CHA; CHA's defining feature is that it only needs the static type.
- **Forgetting that `Sub(T)` includes `T` itself.** The declared class's own implementation is a
  candidate.
- **Ignoring arity.** Two overloads in the same class are not interchangeable.
- **Assuming CHA is unsound because it is imprecise.** Extra candidates are safe for a
  may-analysis; missing a real target would be the soundness bug.
- **Expecting CHA to use `new` information.** That is RTA's contribution, and it is why RTA is
  strictly more precise on the example.

## Connections

- [[rapid-type-analysis]] — the instantiation-based refinement and the VTA contrast.
- [[control-flow-graph]] — the structure a call graph completes with call/return edges.
- [[data-flow-analysis]] — the general framework in which call targets are facts.
- [[reverse-and-reengineering-lecture-8]] — the lecture's A/B example and the
  simple/CHA/RTA/VTA ladder.
- [[points-to-analysis]] — the more expensive analysis that can supply actual receiver types.
- [[tip-language]] — the course's other call-resolution setting, with computed calls.

## Open Questions

- **The lecture gives no cost figure for CHA.** It is described as simpler than full CFA, but no
  complexity bound is stated.
- **Interfaces and abstract classes are not discussed.** The example uses single class
  inheritance; how the subtree rule extends to interfaces is not in the ingested material.
- **Dynamic loading and reflection are out of scope.** The analysis assumes a closed hierarchy,
  which the deck does not state explicitly.