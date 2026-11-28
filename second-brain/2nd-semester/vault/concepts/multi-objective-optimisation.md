---
title: "Multi-Objective Optimisation and Scalarisation"
tags: [concept, search-based-software-engineering, semester-2, multi-objective, optimisation]
course: "Search-Based Software Engineering"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[pareto-optimality]]", "[[evolutionary-algorithm]]", "[[metaheuristics]]"]
---

## One-line Summary

When a problem has several objectives you either squash them into one number with weights or turn
all but one into constraints, and both tricks lose part of the trade-off surface — which is why the
results become a front of solutions instead of a single best one.

## Core Intuition

The next-release problem is the running example: a set of requirements each with a cost, each
providing value to some customers, and the engineer must decide which ones go into the next
iteration. Minimise cost, maximise value — two objectives that pull in opposite directions, and the
cheapest release is the empty one.

The naive answer is to keep the single-objective GA and fold the objectives into one fitness. That
works, costs nothing to implement, and is wrong in a specific way: it answers a question nobody
asked. A weight vector is a preference, and the search returns *one* point — the point that
maximises that preference. The requirement engineer still has to decide the budget, so the decision
has only been moved, not supported.

Multi-objective optimisation instead treats the whole trade-off curve as the answer. Then two things
have to be true of a result to be called good: it must be close to the true front (convergence) and
spread over it (diversity), and the deck states both — "as uniformly distributed as possible", "as
close to the true Pareto-front as possible". Everything else in this unit, NSGA-II included, is
machinery for those two goals at once.

## Formal Definition / Statement

**Problem.** Minimise (or maximise) `F(x) = (f_1(x), …, f_M(x))` over a feasible set `X`, `M ≥ 2`.

**Weighted-sum scalarisation.** With weights `w_m ≥ 0`, usually `Σ_m w_m = 1`:

    s(x) = Σ_{m=1}^{M} w_m · f_m(x)

and the search maximises (or minimises) `s`. Objectives pointing in opposite directions must first
be brought to a common direction — the lab subtracts cost from the total cost of all requirements,
`s(x) = 10·f_1(x) + (C_total − f_2(x))`, which is `profit − 0.1·cost` plus a constant.

**ε-constraint method.** Pick one objective to optimise and demote the rest to bounds:

    minimise  f_i(x)
    subject to  f_j(x) ≤ ε_j   for all j ≠ i

The deck prints the constraint set as a single vector inequality with one `ε`
(`[f1(x), …, fi-1(x), fi+1(x), fM(x)] ≤ Ɛ`). That is notation compression in the slide, not a
single shared bound: the deck's own disadvantage — "the higher the dimension, the more input the
human needs to provide (Ɛ vector size increases)" — only makes sense if each demoted objective has
its own `ε_j`. Reconstructed form above.

**Implication for the search.** Selection, elitism and every comparison inside the algorithm must be
based on Pareto dominance, and the run returns a set of non-dominated solutions. Many MOEA variants
differ only in how they balance convergence (getting close) against diversity (staying spread).

## Key Properties

- **Weighted sum is convex-only.** For convex problems it is guaranteed to find all solutions; on a
  non-convex front it can only reach points on the lower convex hull. The small next-release front
  contains `(2,2)` and `(5,4)`, which no positive weight vector can select — so even an exact solver
  plus a complete weight sweep misses legitimate releases.
- **Weighted sum yields one optimum per weight vector**, so a full picture needs a sweep, and the
  deck notes there is "no a priori method to determine weights effectively".
- **Weights carry units.** On the lab's axes a score `profit − λ·cost` has level lines of slope
  `1/λ`; a one-unit cost increase must buy at least `λ` profit units to break even. Equal numeric
  weights therefore need not mean equal importance — profit is measured in customer weight, cost in
  implementation effort.
- **ε-constraint handles non-convexity** and needs no weights, but the `ε` vector decides which part
  of the front you get, and its length grows with `M`.
- **The result is a set.** Any comparison "is A better than B" only has an answer inside a front
  (incomparable) or across fronts (dominated); there is no total order.
- **Normalisation is optional for optimality, mandatory for indicators.** Pareto optimality is
  independent of scale; the metrics in [[generational-distance-and-igd]] are not.

## Worked Example

**The deck prints no numbers for the next-release problem.** Its slides are the problem statement
and figures of trade-off plots, so the structure is restated and the numbers are taken from the lab
(and marked as such).

*Structure.* A solution is a binary vector of length `n` (one bit per requirement). Profit is the
sum of the weights of customers whose requested requirements are all selected — a customer's weight
counts only when the set is complete, and a requirement shared by two customers is paid for once.
Cost is the sum of the selected requirements' costs, dependencies ignored in Part 1. Search space
`2^n`; the deck's motivation slide ("minimise test cases, maximise coverage, detect faults, minimise
execution time, least power") shows the same shape with five objectives.

*The lab's three-requirement instance* (costs R1 = 2, R2 = 3, R3 = 4; A weight 2 wants `{R1}`, B
weight 6 wants `{R1, R2}`, C weight 5 wants `{R3}`):

| Bits | Selected | Customers | Profit | Cost |
|---|---|---|---|---|
| 100 | R1 | A | 2 | 2 |
| 101 | R1, R3 | A, C | 7 | 6 |
| 110 | R1, R2 | A, B | 8 | 5 |
| 111 | R1, R2, R3 | A, B, C | 13 | 9 |

`110` dominates `101`: +1 profit for −1 cost. On the resulting true front
`(0,0), (2,2), (5,4), (8,5), (13,9)`, the weighted score `profit − λ·cost` (recomputed for the whole
positive range) makes only three points reachable:

| λ range | Weighted optimum | Comment |
|---|---|---|
| `0 < λ < 1.25` | (13, 9) | profit dominates, the most expensive release wins |
| `1.25 < λ < 1.6` | (8, 5) | the middle compromise |
| `λ > 1.6` | (0, 0) | even the best release no longer pays for itself |

The breakpoints come from equal scores: `13 − 9λ = 8 − 5λ` gives `λ = 1.25`, and `8 − 5λ = 0` gives
`λ = 1.6`. `(2, 2)` would need `λ < 1` to beat doing nothing and `λ > 2` to beat `(8, 5)`;
`(5, 4)` would need `λ > 1.6` and `λ < 1.25`. Neither can happen, so two of the five Pareto-optimal
releases are invisible to every weighted sum — the lab's "unsupported trade-offs".

The lab's full-instance GA (140 requirements, 2,020 evaluations, tournament size 3, population 20)
returns `(2712, 760)` for `λ = 0.1`, `(1188, 230)` for `λ = 4` and `(220, 37)` for `λ = 10` — the
same algorithm, three different "answers", because the weight was the real decision.

## Common Pitfalls

- **Weighted sum on a non-convex front** and then claiming the front was explored. The deck lists
  non-convex problems as the disadvantage for exactly this reason.
- **Comparing raw objectives with different ranges** when setting weights, so the objective with the
  larger numbers silently dominates — the lab normalises before computing distances for the same
  reason.
- **Mixing max and min without converting.** Adding a cost to a profit gives a meaningless score
  unless one direction is flipped.
- **Reading one weighted run as "the" optimum.** It is the optimum for those weights only; the deck
  says explicitly that it "yields a single global optimum w.r.t. weights".
- **Expecting constrained solutions from the ε-constraint method without checking feasibility** —
  if `ε` is tighter than the best achievable value, the subproblem is infeasible, not "hard".
- **Forgetting that a MOEA's output needs a decision afterwards.** The lab spends a whole section
  (`choose_release(front, budget)`) picking a release from the front under a budget; the search does
  not make that call.

## Connections

- [[pareto-optimality]] — the ordering that replaces the scalar fitness, and the reason a run
  returns a set.
- [[nsga-ii]] — the algorithm this unit uses to produce a well-spread front without weights.
- [[generational-distance-and-igd]] — how two fronts (or two MOEAs) are compared empirically.
- [[evolutionary-algorithm]] — the single-objective scheme whose fitness function is being replaced.
- [[sbse-paradigm]] — the next-release problem is a requirements-engineering instance of the general
  SBSE framing.
- [[search-algorithm-evaluation]] — the run-count, seed and significance machinery the lab reuses
  when it compares GA and NSGA-II over 30 runs.
- [[search-based-software-engineering-lecture-5]] — the teaching unit.

## Open Questions

- The deck's ε-constraint slide prints a single `ε` for a vector of constraints and never shows a
  worked instance; how the course expects the constraints to be handled in an exam answer (one `ε`
  per objective, or a single budget) is not stated in the ingested material.
- The lab keeps `C_total` (the cost of implementing everything) as the constant that turns
  minimisation into maximisation. What happens when a solution's cost exceeds `C_total` — impossible
  here, but not argued — is left implicit.
- The lab's λ values (0.1, 4, 10) are chosen to illustrate extremes and an intermediate case; no
  procedure for choosing weights on a real project is given, and the deck says none exists a priori.
