---
title: "Pareto Optimality and Dominance"
tags: [concept, search-based-software-engineering, semester-2, multi-objective, optimisation]
course: "Search-Based Software Engineering"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[evolutionary-algorithm]]", "[[fitness-landscape]]"]
---

## One-line Summary

A solution is Pareto-optimal when nothing else is at least as good in every objective and strictly
better in at least one, so the "best" answer is usually a whole set of trade-offs rather than a
single winner.

## Core Intuition

Every single-objective comparison hides a weighting decision. The deck makes this concrete with two
students averaging 70 and 80: calling one better assumes the two subjects matter equally, which is
right if you are hiring a copywriter and wrong if you are hiring a CS PhD candidate. The average is
a weighted sum with weights 0.5 and 0.5 that nobody agreed to.

Pareto optimality refuses to make that choice. It only says a solution is better when it is better
*without giving anything up* — at least one individual better off, nobody worse off in the original
welfare-economics statement. Everything else is incomparable, and the incomparability is the point,
not an inconvenience to be resolved by a scalarisation.

For optimisation this changes the deliverable. With one objective you sort the population and take
the best; with several you may have a non-dominating pair (or many), so the result of a run is the
set of non-dominated solutions — the Pareto front — and choosing inside it is a decision the
stakeholder makes afterwards.

## Formal Definition / Statement

Assume maximisation of every objective `f_m`, `m = 1 … M` (flip the sign, or reverse the inequality,
for objectives to be minimised).

**Dominance.** `x` dominates `y`, written `x ≺ y`, iff

    f_m(x) ≥ f_m(y) for all m   and   f_m(x) > f_m(y) for at least one m

**Strict Pareto optimality.** `x*` is Pareto-optimal iff no feasible `x` dominates it. The **Pareto
set** is the set of such `x*`; the **Pareto front** is its image `{f(x*) }` in objective space.

**Non-dominating** is the pairwise negation: neither `x ≺ y` nor `y ≺ x`. Identical objective
vectors do **not** dominate each other — the strict inequality in at least one objective is what
makes dominance irreflexive, which is why duplicate points can both sit on a front.

**Mixed directions.** For the next-release problem the lab maximises profit and minimises cost, so
its implementation replaces the two clauses with `f1(x) ≥ f1(y) and f2(x) ≤ f2(y)` plus one strict
inequality. This is dominance after reflecting the cost axis, not a different relation.

## Key Properties

- **A partial order, not a total one.** Dominance is transitive and irreflexive, but two solutions
  with different strengths are simply incomparable, so there is no ranking of the whole population —
  only a layering.
- **Fronts are levels.** Sorting a population repeatedly by "not dominated by anything left" gives
  front 1, then front 2, and so on; every member of front `n` is dominated by at least one member of
  front `n − 1`. This layering is what the phrase "partial order in the population" means in the
  deck.
- **Scale-free.** Pareto optimality depends only on the order of values, so normalising or rescaling
  an objective cannot change which solutions are optimal. Quality *indicators* are a different
  matter and do need normalisation.
- **Unsupported points exist.** A Pareto-optimal point that is not on the lower convex hull of the
  front is optimal for no positive weight vector. In the small next-release instance, `(2, 2)` and
  `(5, 4)` are nondominated yet never win a weighted sum (see [[multi-objective-optimisation]]).
- **A population front is not the true front.** Non-dominance is defined relative to the candidate
  set you have. The lab is explicit that the first front of the NSGA-II population "need not be the
  true, globally Pareto-optimal front: an unseen release may dominate its members".
- **Discreteness.** The front is a set of points; drawing segments between them, as the plots do, is
  a visual convenience — the releases between the points may not exist.

## Worked Example

**The deck's examples carry no printed numbers.** Its Pareto slides are figures (students' two
subject marks, dominated/dominating point clouds); only the 70-vs-80 averages are printed, so the
trade-off structure below is restated qualitatively and the numbers come from the lab.

The lab's dominance demonstrators, coordinates `(profit, cost)`:

| Point | Profit | Cost | Status |
|---|---|---|---|
| x1 | 8 | 6 | dominated by x3 and x4 |
| x2 | 6 | 4 | dominated by x3 and x4 |
| x3 | 8 | 3 | front 1 |
| x4 | 9 | 4 | front 1 |

`dominates(x1, x2)` and `dominates(x2, x1)` are both false — x1 is more profitable, x2 is cheaper.
`x3` beats both (same profit as x1, half the cost; cheaper than x2, more profit), `x4` beats both,
and `x3` vs `x4` is a draw. `fast_non_dominated_sort([x1, x2, x3, x4])` returns `[[2, 3], [0, 1]]`:
front 1 is `{x3, x4}`, front 2 is `{x1, x2}` — indices, not copies.

For the exact three-requirement instance (costs 2, 3, 4; customers A weight 2 wanting `{R1}`, B
weight 6 wanting `{R1, R2}`, C weight 5 wanting `{R3}`) enumeration gives the true front
`(0,0), (2,2), (5,4), (8,5), (13,9)`. Selection `101` scores `(7, 6)` and is dominated by `110` at
`(8, 5)`: more profit for less money, so it never appears on the front.

## Common Pitfalls

- **Calling the population's first front "the Pareto front".** It is the non-dominated subset of
  what the algorithm happened to evaluate. On NRP1 the lab prints a 20-member "Result" list and
  warns the members are non-dominated only within that population.
- **Comparing averages.** Any average, weighted score or "overall score" is a scalarisation with
  hidden weights; the deck's copywriter/PhD question is the exam-ready counterexample.
- **Forgetting the strict inequality.** With `no_worse` alone, a solution dominates its own
  duplicate and every identical release is mutually dominating — fronts then collapse incorrectly.
- **Mixing maximisation and minimisation in one `≤`.** The direction has to be normalised before the
  comparison; the lab's cost objective is negated, not "compared with a smaller-is-better flag"
  scattered through the code.
- **Assuming dominance implies "better in practice".** A dominated release can still be the one a
  customer wants; dominance only rules out a solution nobody could defend.

## Connections

- [[multi-objective-optimisation]] — the two single-objective reductions (weighted sum, ε-constraint)
  that Pareto optimality exists to avoid, and why they cannot reach unsupported points.
- [[nsga-ii]] — turns the partial order into selection pressure: fast non-dominated sort plus
  crowding distance.
- [[generational-distance-and-igd]] — how you score a front once "the best solution" is a set.
- [[evolutionary-algorithm]] — the single-objective machinery whose fitness comparison this replaces.
- [[fitness-landscape]] — a multi-objective problem has one landscape per objective; the front is
  what survives when they disagree.
- [[search-based-software-engineering-lecture-5]] — the teaching unit this page belongs to.

## Open Questions

- The deck defines Pareto optimality for *allocations* and then reuses it for *marks* and for
  optimisation without stating that the objective vector must be fixed across all candidates; if an
  exam asks for a definition, the version above (over a feasible set and a fixed objective vector)
  is the safe one.
- The deck never says how many fronts a population has or how the sort terminates; the lab's
  `while front[i]:` loop with a trailing `del front[-1]` is the operational answer, and the
  `O(MN²)` claim for it is asserted, not derived, in both sources.
- Whether the course expects Pareto optimality to be defined with `≥`/`>` on maximised objectives or
  with the generic "no worse in any, better in at least one" wording is not stated; both appear in
  the material.
