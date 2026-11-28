---
title: "Generational Distance, IGD and Hypervolume"
tags: [concept, search-based-software-engineering, semester-2, multi-objective, evaluation]
course: "Search-Based Software Engineering"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[pareto-optimality]]", "[[multi-objective-optimisation]]"]
---

## One-line Summary

Once a run returns a whole front, quality has to be measured against another front: GD asks how
close each returned solution is to a reference, IGD asks how well each reference point is covered,
and hypervolume measures the area a front dominates.

## Core Intuition

Comparing two MOEAs is not comparing two numbers. There is no reference point to say "this front is
better" — the true Pareto front is usually unknown — so a front has to be scored on two separate
properties the deck lists: closeness to the true front, and diversity along it.

The asymmetry between the two distance metrics is the whole idea. GD walks over the solutions you
produced and looks for a nearby reference point: it answers "is everything I returned actually
good?". IGD walks over the reference points and looks for a nearby solution: it answers "did I find
something everywhere on the real trade-off curve?". A front with one excellent point and nothing else
scores perfectly on GD and badly on IGD, which is why the lab's `single_release` check asserts
`GD == 0` and `IGD > 0` in the same breath.

Hypervolume sidesteps the reference *front* entirely by fixing a reference *point* and measuring the
dominated region. It is the only one of the three that rewards a single good solution and a wide
front with the same number.

## Formal Definition / Statement

Let `V` be the solution set returned by a run and `Λ = {y_1, …, y_r}` a reference front (exact, or a
pooled approximation). Let `d(y, V) = min_{v ∈ V} ||y − v||`, and for GD `d(v, Λ) = min_{y ∈ Λ} ||v − y||`.

**Inverted generational distance** — average distance from each *reference* point to its closest
solution:

    IGD(V, Λ) = (1/r) · ( Σ_{i=1}^{r} d(y_i, V)² )^{1/2}       r = |Λ|

**Generational distance** — the same thing with the arguments swapped, i.e. average distance from
each *solution* to its closest reference point:

    GD(V, Λ) = IGD(Λ, V) = (1/|V|) · ( Σ_{v ∈ V} d(v, Λ)² )^{1/2}

Both are smaller-is-better.

**Hypervolume** (2-D, front sorted by increasing first objective, `p_0 = r_p`):

    H(V, r) = Σ_{i=1}^{m} ( p_i − p_{i−1} ) · ( r_c − c_i )

with `r = (r_p, r_c)` a reference point no better than any point of `V`. Larger is better.

## Key Properties

- **The sum index is the reference set, not the solution set.** In `IGD(V, Λ)` the sum runs over
  `y_i ∈ Λ` and the divisor is `r = |Λ|`; in `GD(V, Λ)` it runs over `v ∈ V` and the divisor is
  `|V|`. Swapping the index while keeping the other divisor produces a number that is neither
  metric and does not go to zero as `V → Λ`. This is the most common misprint in the literature and
  the reason the two formulas above are written out separately instead of as one with `(A, B)`.
- **It is not the mean of the distances.** `(1/r)·(Σ d²)^{1/2}` equals `sqrt(mean d²)/sqrt(r)` —
  the root-mean-square distance divided by `√r` — so the value shrinks as the reference front grows,
  even if the fit is unchanged. The lab flags this as "one historical convention" and insists on
  fixing the convention, the scaling and the reference density across comparisons: two IGD values
  computed against reference fronts of different sizes are not comparable.
- **IGD penalises missing coverage, GD does not.** GD is minimised by one well-placed point; IGD is
  minimised only by a front that covers every reference point, so it is the default choice.
- **GD has a documented pathology.** A dominated point B can sit closer to the reference than a
  dominating point A (Ishibuchi et al. 2015, cited in the deck) — distance to a reference ignores
  dominance entirely.
- **Reference sets are often empirical.** The lab pools all runs, keeps the non-dominated vectors
  and removes duplicates (31 distinct vectors on NRP1) — which biases the reference towards what
  these algorithms happened to find, and makes the reference itself a product of the comparison.
- **Normalisation belongs to the metric, not to dominance.** Without dividing profit and cost by
  fixed bounds, the objective with the wider numeric range dominates the Euclidean distance; with
  normalisation the geometry changes, and the lab warns that it "need not preserve IGD rankings".
- **Hypervolume needs only a reference point**, is unary, and measures convergence and spread
  together — but its naive computation is exponential in the number of points: inclusion–exclusion
  over all subsets costs `O(n · 2^m)` for `m` points and `n` objectives.

## Worked Example

**Small NRP, exact front.** `tiny = (0,0), (2,2), (5,4), (8,5), (13,9)`; a poor approximation
`front1 = (0,1), (4,5), (7,7)`; both axes scaled by the fixed bounds `(13, 9)`:

| Quantity | Value | Check |
|---|---|---|
| `IGD(front1, tiny)` | 0.124 | printed 0.123 987 608 928 469; recomputed from the five coordinates, same to 3 dp |
| `GD(front1, tiny)` | 0.098 | printed 0.097 700 445 581 095 |
| `IGD(tiny, tiny)` | 0 | identical fronts |
| `GD([(8,5)], tiny)` | 0 | the point is on the reference |
| `IGD([(8,5)], tiny)` | 0.239 | one point leaves four reference points uncovered |

The last two rows are the asymmetry in numbers: a single release that *is* Pareto-optimal scores a
perfect GD and a clearly non-zero IGD.

**Normalisation flips the winner.** Reference `(0,0), (1000,100)`; front A misses by 100 on profit,
front B by 40 on cost:

| Front | Other point | Raw GD and IGD | Normalised by `(1000, 200)` |
|---|---|---|---|
| A | (900, 100) | 50 | 0.05 |
| B | (1000, 140) | 20 | 0.10 |

Raw distances favour B; normalised distances favour A, because A's error is 10 % of its range and
B's is 20 %. GD and IGD coincide here because both fronts share the reference's first point; the
values recompute with the `(1/r)·sqrt(Σ d²)` convention as `(1/2)·sqrt(0² + 100²) = 50` for A and
`(1/2)·sqrt(0² + 40²) = 20` for B.

**Hypervolume.** For the exact front against reference `(0, 10)`:
`(2−0)(10−2) + (5−2)(10−4) + (8−5)(10−5) + (13−8)(10−9) = 16 + 18 + 15 + 5 = 54`, and `(0,0)` adds a
zero-width strip. `front1` gives `4·5 + 3·3 = 29`, so the exact front wins as expected.

**The reference point is a choice, not a fact.** `A = (8,5)` and `B = (5,2)` with reference `(0,6)`:
`HV(A) = 8·1 = 8`, `HV(B) = 5·4 = 20` — B wins. With reference `(0,12)`: `HV(A) = 8·7 = 56`,
`HV(B) = 5·10 = 50` — A wins. Same front, reversed ranking.

## Common Pitfalls

- **Mixing the two indices** (summing over `V` in IGD, or dividing by `|V|` while summing over `Λ`).
  Write `GD(V, Λ) = IGD(Λ, V)` and index over the second argument every time.
- **Comparing IGD values computed against different reference sets.** The lab fixes one pooled
  reference and reuses it; otherwise the numbers are not comparable at all.
- **Forgetting to normalise**, then concluding that the algorithm that improved profit by 300 is
  better than the one that reduced cost by 5.
- **Reporting GD alone.** A one-point front gets `GD = 0`; that is not a good front.
- **Using `abs()` to fix objective directions** in hypervolume — the lab warns this can give positive
  area to points outside the reference box. Negate the coordinate and the reference together.
- **Trusting a hypervolume comparison across different reference points.** Ranges, paired counts and
  effect sizes are only meaningful when the reference point is the same.

## Connections

- [[pareto-optimality]] — the front these metrics score, and why "closer" has to be defined against
  something.
- [[nsga-ii]] — the algorithm whose fronts are scored here: 30/30 paired runs better on IGD and on
  hypervolume than a fixed-weight GA.
- [[multi-objective-optimisation]] — the scalarised alternative whose single point is exactly what GD
  can be fooled by.
- [[search-algorithm-evaluation]] — the Mann-Whitney + Holm + A12 procedure wrapped around these
  numbers, and the 30-run design.
- [[evolutionary-algorithm]] — the single-objective setting where a fitness value was enough.
- [[search-based-software-engineering-lecture-5]] — the teaching unit.

## Open Questions

- The lab calls `(1/r)·sqrt(Σ d²)` a "historical convention" but does not say which convention the
  course's exam expects; if a question prints `IGD = (1/r) Σ d_i` (without the root) it is a
  different, also-common definition, and the ingested material does not resolve which one applies.
- The 31-vector empirical reference on NRP1 is built from both algorithms' runs; the deck does not
  discuss how much a stronger algorithm in the pool inflates the reference and penalises the weaker
  one, and the lab only notes the bias qualitatively.
- Hypervolume's `O(n · 2^m)` is the naive bound; the deck says "many better algorithms have been
  proposed" but names none, so the exam-safe claim is only the naive complexity.
