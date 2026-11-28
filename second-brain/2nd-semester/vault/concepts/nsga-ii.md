---
title: "NSGA-II and Crowding Distance"
tags: [concept, search-based-software-engineering, semester-2, multi-objective, algorithms]
course: "Search-Based Software Engineering"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[pareto-optimality]]", "[[multi-objective-optimisation]]", "[[evolutionary-algorithm]]"]
---

## One-line Summary

NSGA-II runs an ordinary GA whose selection is decided first by which Pareto front a solution sits
in and then, inside a tied front, by how far it sits from its neighbours — so the population is
pushed towards the front and spread along it at the same time.

## Core Intuition

A single-objective GA can sort its population and keep the best. With several objectives there is no
sort order, only layers: front 1 is everything nobody dominates, front 2 everything dominated only
by front 1, and so on. That layering alone gives convergence — surviving in a low-numbered front is
the survival pressure.

It gives nothing for diversity. If front 1 has more members than the population can hold, discarding
arbitrary members clusters the survivors wherever the search first found them. Crowding distance is
the tie-breaker: a solution that sits far from its neighbours on the front is rare, and therefore
worth keeping, which is how the deck justifies it ("a solution that is farther away from the others
is rarer and, therefore, more valuable").

The result is the two-part selection the deck describes as "rank, then crowding", plus elitism: the
parent and offspring populations are merged, so the best front of the previous generation can never
be lost.

## Formal Definition / Statement

**One generation** (reconstructed from the lab, because the deck's algorithm slide is an image whose
text did not survive extraction):

1. Combine parents and offspring, `R_t = P_t ∪ Q_t` (size `2N`).
2. Sort `R_t` into fronts `F_1, F_2, …`.
3. Add fronts to `P_{t+1}` in order while the whole front fits.
4. For the first front that does not fit, sort it by crowding distance and take the best `n`
   remaining places.
5. Breed `Q_{t+1}` from `P_{t+1}` by binary tournament selection, crossover and mutation.

**Fast non-dominated sort.** For each solution count `n_p` = number of solutions dominating it, and
record `S_p` = set of solutions it dominates. All `p` with `n_p = 0` form front 1; decrement `n_q`
for every `q` in their `S_p`, and whatever reaches zero forms the next front. Cost `O(MN²)` in `M`
objectives and population size `N` — the number the deck quotes.

**Crowding distance.** For each objective `m`, sort the front by `f_m`; give the two extreme
solutions `d = ∞`; otherwise

    d_i = Σ_{m=1}^{M}  ( f_m(i+1) − f_m(i−1) ) / ( f_m^max − f_m^min )

where `i+1` and `i−1` are the neighbours in that objective's sort order. The range normalisation is
not cosmetic: without it the objective with the larger numeric range (profit on NRP) dominates the
sum. If a front has the same value for every member in one objective, the range is zero and that
objective is skipped rather than dividing by zero.

**Crowded-comparison operator.** In tournament selection, `a` beats `b` if `rank(a) < rank(b)`;
only on equal rank does the larger crowding distance win. Rank always outranks distance — a
well-spread solution in front 2 loses to a crowded one in front 1.

## Key Properties

- **Elitist.** Because parents and offspring compete in one merged pool, front 1 of generation `t`
  survives into `t+1` unless front 1 alone exceeds `N`.
- **No weights anywhere.** The preference is expressed only at the end, by picking a point off the
  returned front (see the budget section of the lab).
- **Boundary points are always kept** (`d = ∞`), which is what preserves the extremes of the front —
  the cheapest and the most profitable release in the NRP results.
- **The returned set is non-dominated only within the final population**, not globally; the lab
  states this and shows a GA solution that dominates four members of an NSGA-II front.
- **Crowding distance is a local density proxy**, not a diversity guarantee: it is computed per
  front, and it says nothing about gaps between fronts or between distant clusters.
- **Cost is per generation**, `O(MN²)` for the sort plus `O(MN log N)` for the crowding sorts, so one
  "generation" of NSGA-II is much more expensive than one generation of a plain GA — which is why
  the lab fixes the *evaluation* budget (2,020) rather than the generation count.

## Worked Example

**Crowding distance, computed.** Front `(2,1), (4,2), (5,4), (8,6), (9,9)` labelled C1…C5, focus C3
= `(5,4)`:

- Profit sort: C1, C2, C3, C4, C5 — range `9 − 2 = 7`, neighbours of C3 are C2 `(4)` and C4 `(8)`,
  contribution `4/7`.
- Cost sort: C1, C2, C3, C4, C5 — range `9 − 1 = 8`, neighbours are C2 `(2)` and C4 `(6)`,
  contribution `4/8`.

`d(C3) = 4/7 + 4/8 = 15/14 ≈ 1.071`, which is exactly the lab's assertion
(`abs(distance - (4/7 + 4/8)) < 1e-12`). C1 and C5 get `∞` in both objectives.

**Survivor selection, computed.** Six parents plus six offspring:

| Point | Profit | Cost | Front |
|---|---|---|---|
| s1 | 2 | 1 | 1 |
| s4 | 9 | 6 | 1 |
| s3 | 7 | 3 | 1 |
| s2 | 4 | 2 | 1 |
| s5 | 2 | 3 | 2 |
| s8 | 8 | 8 | 2 |

Fronts are `[4, 4, 4]`. All four of front 1 enter; front 2 has four members and two places, so the
two `∞`-distance boundary points `s5` (cheapest) and `s8` (most expensive, most profitable) are taken
and `s6 = (4,4)`, `s7 = (6,5)` are discarded despite being closer to the middle of the front.
Survivors: `s1, s2, s3, s4, s5, s8`.

**On the real instance.** Population 20, budget 2,020 evaluations, 100 generations, one run: 20
non-dominated releases from `(436, 157)` to `(1563, 406)`. The cheapest and the most profitable
members are different releases, which is the whole point of returning a set.

## Common Pitfalls

- **Truncating a front by fitness instead of crowding.** Taking the highest-profit or cheapest
  members collapses the front towards one corner; only the crowding sort preserves spread.
- **Forgetting the range normalisation** in `d_i`, so the wide-range objective decides everything.
- **Changing the objectives' scale between runs.** Crowding distances are scale-dependent, so a
  re-normalisation mid-experiment changes which solutions survive — the lab fixes the bounds
  (`total_profit`, `total_costs`) once.
- **Treating rank and distance as one score.** They are lexicographic: a distance cannot compensate
  for a worse front, which is why an infinite distance does not save a front-2 solution.
- **Sorting the front in place and expecting the original order back.** Both the lab's function and
  the `sbse_support` version reorder the list they are given.
- **Comparing MOEAs by generation count.** One NSGA-II generation evaluates `N` offspring but does
  `O(MN²)` work; equality of evaluations is the fair comparison, which is why the lab caps both
  algorithms at 2,020 candidate evaluations including initialisation.

## Connections

- [[pareto-optimality]] — the dominance relation and front layering this algorithm operationalises.
- [[multi-objective-optimisation]] — the framing, and the weighted-sum alternative NSGA-II avoids.
- [[generational-distance-and-igd]] — how the resulting front is scored; NSGA-II beats the
  fixed-weight GA on IGD in 30/30 paired runs in the lab.
- [[evolutionary-algorithm]] — tournament selection, crossover and mutation are unchanged from the
  single-objective GA; only the comparison is new.
- [[parent-selection]] — the binary tournament whose comparator this page replaces.
- [[search-based-software-engineering-lecture-0]] — assignment A2 is an NSGA-II implementation.
- [[search-based-software-engineering-lecture-5]] — the teaching unit.

## Open Questions

- The deck's "Partial Order in Population" and "Algorithm" slides are figures with no extractable
  text; the step list above comes from the lab and from the Deb et al. (2002) structure, so the
  deck's exact wording of the seven steps is not recoverable from `raw/`.
- The deck quotes `O(MN²)` for the sort but gives no derivation, and neither source discusses the
  `O(MN log N)` crowding step or the total per-generation cost.
- The lab's `get_initial_population` assigns ranks and distances before the first tournament but
  never re-sorts after breeding until the merge; whether that is a deliberate simplification or an
  implementation detail is not stated.
- Whether the course expects the "crowded-comparison operator" by name on the exam is not stated in
  the ingested material, although the lab uses the term.
