---
title: "Search-Based Software Engineering — Lecture 5 Overview (Multi-Objective Optimisation, Part 1)"
tags: [topic, search-based-software-engineering, semester-2, multi-objective]
course: "Search-Based Software Engineering"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[evolutionary-algorithm]]", "[[pareto-optimality]]"]
---

## One-line Summary

Part 1 of multi-objective optimisation replaces the single fitness value with a Pareto order, shows
why weighted sums and ε-constraints cannot explore the whole trade-off surface, and builds NSGA-II —
rank first, crowding distance second — then spends the lab comparing its fronts with a fixed-weight
GA over 30 runs using IGD and hypervolume.

## Core Map

```
Lecture 5 — Multi-Objective Optimisation, Part 1 (slides + lab)
│
├── Slides: from one fitness to a front
│   ├── Example: Next Release Problem (NRP)
│   │   └── requirements with cost + customer value; minimise cost, maximise value
│   ├── More than one objective — the naive question "what do I do with my GA?"
│   │   └── 5-objective version: test cases, coverage, faults, time, power
│   ├── Two single-objective reductions
│   │   ├── Weighted sum  s(x) = Σ wᵢ fᵢ(x)
│   │   │   ├── + simple; for convex problems finds all solutions
│   │   │   └── − one optimum per weight, no a priori weights, non-convex fronts miss points
│   │   └── ε-constraint: minimise fᵢ s.t. fⱼ ≤ εⱼ     -> [[multi-objective-optimisation]]
│   │       ├── + copes with non-convex spaces
│   │       └── − ε vector picks the region; size grows with M
│   ├── Pareto optimality (Vilfredo Pareto, 1848–1923)
│   │   ├── "one individual better off, nobody worse off"
│   │   ├── dominance: no worse everywhere + strictly better somewhere
│   │   ├── non-dominating pairs; partial order, not a total order
│   │   └── the 70-vs-80 average hides weights 0.5/0.5   -> [[pareto-optimality]]
│   ├── Implications for optimisation
│   │   ├── comparisons (selection!) must use Pareto optimality
│   │   ├── good result = close to the true front + uniformly spread
│   │   └── true front usually unknown
│   ├── NSGA-II (Deb, Pratap, Agarwal, Meyarivan 2002)
│   │   ├── fast non-dominated sort, O(MN²)
│   │   ├── crowding distance (∞ at the boundaries, range-normalised)
│   │   ├── crowded-comparison operator: rank, then distance
│   │   └── elitism: parents ∪ offspring, truncate the split front
│   │       -> [[nsga-ii]]
│   └── Comparing fronts
│       ├── no reference point; reference front by pooling all MOEAs
│       ├── GD: each solution → closest reference point
│       ├── IGD: each reference point → closest solution  (preferred)
│       ├── hypervolume: area dominated, unary, needs a reference point
│       └── normalisation: irrelevant to dominance, decisive for indicators
│           -> [[generational-distance-and-igd]]
│
└── Lab: NRP on a 140-requirement instance, then 30-run comparisons
    ├── representation: 140-bit vector, P_mutate = 1/n, cached objectives
    ├── weighted GA: λ = 0.1 / 4 / 10 → (2712,760) / (1188,230) / (220,37)
    ├── the tiny 3-requirement front, enumerated: (0,0) (2,2) (5,4) (8,5) (13,9)
    ├── fast_non_dominated_sort → fronts; x1..x4 demo
    ├── NSGA-II: pop 20, 2,020 evaluations, 100 generations → 20 releases
    ├── one run: GA (1396,282) dominates 4 of the 20 NSGA-II releases
    ├── 30 runs, common seeds, same budget
    │   ├── profit median 1298.5 (GA) vs 1643.0 (best front member)
    │   ├── cost   median  268.5 (GA) vs 152.0 (cheapest front member)
    │   └── IGD 30/30, A12 1.00; hypervolume 30/30, A12 1.00
    └── budget decision: choose_release(front, B)
            -> [[search-algorithm-evaluation]], [[sbse-paradigm]]
```

## Key Concepts at a Glance

| Page | Core idea |
|------|-----------|
| [[pareto-optimality]] | Dominance, fronts as levels of a partial order, unsupported trade-offs |
| [[multi-objective-optimisation]] | The NRP framing, weighted-sum scalarisation, the ε-constraint method |
| [[nsga-ii]] | Fast non-dominated sort, crowding distance, crowded comparison, elitism |
| [[generational-distance-and-igd]] | GD/IGD with a reference front, normalisation, hypervolume |
| [[evolutionary-algorithm]] | The single-objective scheme being generalised here |
| [[fitness-landscape]] | Why "better" needed a total order in the first place |
| [[search-algorithm-evaluation]] | The 30-run, common-seed, significance procedure the lab reuses |

## Lecture Structure

**Naming note.** The raw files are numbered 6 (`6_MultiObjectiveOptimisation_Part1.pdf`,
`6_MultiObjectiveOptimisation_Jupyter_Part1.pdf`), but this is the **fifth teaching unit** in the
vault's numbering: the previous unit was `5_EvolutionaryAlgorithms_Part2`, ingested as
[[search-based-software-engineering-lecture-4]], which followed `4_EvolutionaryAlgorithms_Part1`.
The file numbers run one ahead of the teaching units, consistently, so this page is lecture 5. The
deck itself carries no date; the lab is dated 2026-11-24 — the second of the schedule's two
multi-objective rows (17.11 and 24.11) — so the unit sits across both.

**Slides (`6_MultiObjectiveOptimisation_Part1.pdf`, Gordon Fraser, 41 pages):**

1. **Next Release Problem** — requirements with costs, customers with values; minimise cost while
   maximising value. The instance itself is a figure; no numbers are printed.
2. **More than one objective** — the same question for a five-goal testing problem (fewest tests,
   most coverage, most faults, least time, least power), which is the case where weights stop being
   defensible.
3. **Weighted sum** — advantages and the four listed disadvantages, with figures of the level lines.
4. **ε-constraint method** — one objective optimised, the rest bounded; advantage (non-convex) and
   two disadvantages (the ε vector picks the region; it grows with `M`).
5. **Pareto optimality** — the welfare-economics definition, the two-students example, the
   copywriter/PhD question that exposes the implicit 0.5/0.5 weighting, and the
   dominating/non-dominating point clouds.
6. **Consequences** — a run returns a set, not a solution; the true front is usually unknown; a good
   result is close *and* uniformly spread; many MOEA variants exist to get both.
7. **NSGA-II** — the Deb et al. (2002) reference, `O(MN²)` non-dominated sorting, crowding distance,
   elitism. The algorithm, the "partial order in the population" slide, both crowding-distance
   figures and the fast-sort figure are images; their text did not survive extraction.
8. **Comparing fronts** — no reference point; empirical evaluation is a meta-comparison of front
   quality; reference fronts built by pooling the algorithms involved.
9. **GD and IGD** — both formulas, lower is better, `GD(V, Λ) = IGD(Λ, V)`.
10. **Weaknesses of GD** and **hypervolume** — the Ishibuchi et al. (2015) counterexample, the unary
    indicator, inclusion–exclusion cost `O(n·2^m)`, and the 2-D sum of rectangles.
11. **Scaling and normalisation** — Pareto optimality is scale-free; indicators are not; the last
    three slides ("Normalisation", "Requirements", "Direct Impact on Runtime") are title-only in the
    text layer, so their content is unrecoverable.

**Lab (`6_MultiObjectiveOptimisation_Jupyter_Part1`, 40 pages, 2026-11-24):**

1. The NRP instance: `parse_nrp` for the cstar interchange format, `nrp1.txt` = 140 requirements,
   97 dependencies (ignored), 100 customers; solution = 140-bit vector.
2. An `L(list)` subclass so objective values can be cached on the individual; `evaluate()` counts one
   evaluation per candidate although it computes both objectives.
3. Weighted GA: `10·profit + (C_total − cost)` and two alternatives; animations of the population in
   objective space; interpretation of weights as the slope `1/λ`.
4. `dominates()`, the x1–x4 demonstration, and `fast_non_dominated_sort`.
5. NSGA-II: crowding distance with an assertion, binary rank tournament, offspring generation, and a
   6-parent/6-offspring survivor-selection walkthrough.
6. Full NSGA-II run: 20 individuals, 2,020 evaluations, 100 generations.
7. Thirty paired runs of GA vs NSGA-II on the same seeds and the same evaluation cap, with
   Mann-Whitney/Holm/A12 on profit, cost, IGD and hypervolume.
8. IGD: exact small front vs a poor approximation, the single-point GD = 0 / IGD > 0 check, and the
   normalisation experiment.
9. Hypervolume: 2-D computation, `front1` vs exact front, and the reference-point sensitivity table.
10. Budget selection: `choose_release(front, budget)`, two budgets on a returned front, and the
    added/removed requirements and gained/lost customers.

## Exam-Relevant Points

1. **A weighted sum returns one point per weight vector**, is guaranteed to find all solutions only
   for convex problems, requires all objectives in the same direction, and has no principled way to
   choose weights. On the small front, `(2,2)` and `(5,4)` are Pareto-optimal but optimal for no
   positive `λ` — the lab's "unsupported trade-offs".
2. **The ε-constraint method optimises one objective and bounds the others**, copes with non-convex
   fronts, and pays with an `ε` vector whose length grows with the number of objectives. The deck
   prints a single `ε` for the whole constraint vector; the correct form is one bound per demoted
   objective.
3. **Pareto dominance** is "no worse in every objective and strictly better in at least one".
   Identical objective vectors do not dominate each other, dominance is a partial order, and it is
   invariant under rescaling — but not under changing which objective you measure.
4. **The output of a MOEA is a set.** Front 1 of the population is non-dominated *within the
   population*; the true front requires enumeration or is unknown, which is why the lab enumerates
   the 3-requirement instance and only approximates NRP1.
5. **NSGA-II is rank first, crowding distance second, with elitism.** Merge parents and offspring,
   fill by whole fronts, truncate the split front by crowding distance, breed with binary rank
   tournament. Sorting costs `O(MN²)`; the deck quotes the bound without deriving it.
6. **Crowding distance** is `d_i = Σ_m (f_m(i+1) − f_m(i−1)) / (f_m^max − f_m^min)` per front, with
   `∞` at both boundaries, the range normalisation mandatory and zero-range objectives skipped.
7. **IGD averages over the reference points, GD over the solutions**; `GD(V,Λ) = IGD(Λ,V)`. A single
   Pareto-optimal release scores `GD = 0` and `IGD > 0`, which is why IGD is the default.
8. **Both distance metrics use `(1/r)·sqrt(Σ d²)`**, not the mean of the distances — that is the
   root-mean-square distance divided by `√r`, so the value depends on the reference front's size and
   the reference must be fixed across comparisons.
9. **Hypervolume is unary** (needs a reference point, not a reference front), measures convergence
   and diversity together, and in 2-D is a sum of rectangles; the naive algorithm is exponential.
   Changing the reference point can reverse the ranking — the lab shows `(8,5)` vs `(5,2)` flipping
   between references `(0,6)` and `(0,12)`.
10. **Normalisation cannot change Pareto dominance but changes every indicator**, so the objective
    with the wider range silently wins if the metrics are computed raw.
11. **The evidence, from the lab:** median profit 1298.5 (GA) vs 1643.0 (best NSGA-II front member),
    median cost 268.5 vs 152.0, IGD better in 30/30 runs (`p = 3e-11`, `A12 = 1.00`), hypervolume
    better in 30/30 — but in a single paired run the GA solution dominates four NSGA-II releases,
    because a front is broad, not uniformly superior.

## Connections

- [[search-based-software-engineering-lecture-4]] — the previous unit; its lab already names the
  multi-objective module-clustering formulation and defers it to here.
- [[pareto-optimality]], [[multi-objective-optimisation]], [[nsga-ii]],
  [[generational-distance-and-igd]] — the four concept pages of this unit.
- [[evolutionary-algorithm]] — tournament selection, crossover, mutation and elitism are reused
  unchanged; only the comparison and the survivor step change.
- [[search-algorithm-evaluation]] — the Mann-Whitney + Holm + A12 procedure, common seeds and 30-run
  design that the lab applies to fronts instead of scalars.
- [[search-based-software-engineering-lecture-0]] — assignment A2 (test suite minimisation) is an
  NSGA-II implementation, so this unit is the direct support for it.
- [[software-module-clustering]] — the multi-objective MCA/ECA formulation deferred from lecture 4,
  which Part 2 presumably picks up.
- [[metaheuristics]] — the general "no guarantee, measure it" stance that makes front quality an
  empirical question.

## Open Questions

- **Part 2 is not in `raw/`.** The notebook ends with "Part 2 introduces constraints and compares
  other multi-objective search algorithms", and the course schedule has a second multi-objective
  date (24.11) — whose material is not present as a separate deck.
- **Three slides are title-only in the text layer** ("Normalisation", "Requirements", "Direct Impact
  on Runtime"), and the NSGA-II algorithm, partial-order, crowding-distance and fast-sort slides are
  figures. Their content was reconstructed from the lab and from Deb et al. (2002), not read off the
  slides.
- **The deck's ε-constraint slide prints a single `ε`** for a vector of constraints, and its own
  disadvantage mentions an "ε vector". Which notation the exam expects is not stated.
- **No worked instance of the NRP is printed on the slides.** The numbers used throughout this page
  come from the lab's 3-requirement and 140-requirement instances, not from the deck.
- **The lab's `total_costs` is never printed**, but the reported weighted scores imply `C_total =
  857`: `3696 = 1396 + 4·(C_total − 282)`. That inference is the only way the hypervolume range
  (612,846–1,095,700) can be checked, and it is not confirmed anywhere in the notebook.
- **The GA and NSGA-II are compared with different work per generation** (one elite, `N` offspring
  and an `O(MN²)` sort). The lab equalises evaluations, not wall-clock, and says so; whether the
  course expects run time in the comparison is not stated.
- **`sbse_support` and `sbse_visuals` are not in `raw/`** — `Evaluations`, `compare`,
  `print_comparison`, `hypervolume_2d`, `crowding_sort` and the plotting helpers are imported but
  their source is only in the external repository.
