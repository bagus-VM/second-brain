---
title: "Population Topology"
tags: [concept, search-based-software-engineering, semester-2, evolutionary-computation]
course: "Search-Based Software Engineering"
source_count: 2
status: current
last_updated: 2026-11-21
prerequisites: ["[[evolutionary-algorithm]]", "[[parent-selection]]"]
---

## One-line Summary

The population is the evolving unit — a multiset of individuals that may carry a spatial structure (a
cellular grid, or islands linked by migration), and the choice of structure controls how fast genetic
material spreads and therefore how likely the search is to converge prematurely.

## Core Intuition

"Population is the basic unit of evolution, i.e., the population is evolving, not the individuals."
Selection operators "act on population level"; variation operators "act on individual level".
Formally "a population is a multiset of individuals, i.e. repetitions are possible", and "some
sophisticated EAs also assert a spatial structure on the population e.g., a grid."

The reason to impose a structure is diffusion speed. In a fully mixed population a good genotype can
be copied almost everywhere within a generation or two — fast, but it risks committing to the wrong
region. A grid or a ring of islands slows that spread so good material travels neighbourhood by
neighbourhood: "in a grid it takes longer for genetic material to spread across the population, which
is intended to make premature convergence less likely."

## Formal Definition / Statement

**Diversity** is the number of different things in the population, and the slides warn these are three
distinct quantities: "Diversity of a population refers to the number of different fitnesses /
phenotypes / genotypes present (note: not the same thing)." The lab adds a geometry-based measure for
bitstrings: average pairwise Hamming distance, "the average Hamming distance over all pairs of
distinct individuals", which "makes populations of different sizes comparable."

**Two population-management models**, with the generation gap as the number that separates them:
"Generation gap: the proportion of the population replaced. Parameter = 1.0 for GGA, = 1/pop_size for
SSGA." The generational model replaces the whole parent set by the offspring; "the steady-state
model: one offspring is generated per generation [and] one member of population replaced."

**Cellular GA.** "In a cellular GA, each position selects parents from its own neighbourhood." The
lab uses "a square grid with up, down, left and right neighbours, plus the current cell", and "the
grid stops at the edges" — no wrap-around, so edge and corner cells have smaller neighbourhoods.
Offspring are "constructed from the old grid", "replacement is applied to the whole grid at once"
(synchronous), and "each evaluated offspring replaces its grid member if it is at least as fit."

**Island model.** "An island-model GA evolves separate subpopulations and shares individuals by
migration." The lab uses four islands of ten on a ring, `migrate_ring` "copy[ing] each island's best
individuals into the next island, replacing its worst". Two details matter: migrants are chosen
"before inserting any, so a copy travels one hop per event", and "copies reuse their stored scores",
so "migration costs no evaluations." "Only a complete round can trigger migration", and the policy is
controlled by `migration_interval` and `migration_size`.

## Key Properties

- Structure changes selection locality, not the fitness function: the same operators run inside each
  cell or island.
- A cellular GA with uniform neighbourhood selection plus only a replacement rule has its pressure
  coming from exactly one place — the replacement rule.
- Migration both shares material and adds pressure: "Best-to-worst copying both shares useful
  chromosomes and increases selection pressure."
- "The frequent policy changes both the number of migrants and how often they move", so the migration
  policies are not a clean step-size sweep.

## Worked Example

**A single run comparing three population models** (n = 100, 5,000-evaluation budget): the
generational GA, the steady-state GA and the cellular GA. "The cellular GA keeps more diversity early
in this run and takes the most evaluations to reach the optimum. All three algorithms reach fitness
100 within the budget." The lab separates the two causes: the topology slows spreading, and — an
implementation artefact it names — "our grid_selection picks parents uniformly at random from the
neighbourhood, so parent selection applies no fitness pressure at all; the only pressure comes from
the replacement rule." It also notes "the cellular GA uses a population of 25 rather than 20, so it
runs fewer generations with the same budget."

**The island comparison, 30 runs.** Four treatments, each starting from the same 40 chromosomes per
seed, with 1,840 evaluations per run ("40 initial scores plus 50 rounds of 36 offspring"):

| Treatment | Population | Migration |
|---|---|---|
| Single GA | 1 × 40 | none |
| Islands, isolated | 4 × 10 | none |
| Islands, sparse | 4 × 10 | 1 copy per island every 5 rounds |
| Islands, frequent | 4 × 10 | 3 copies per island every round |

Median final fitness: Single GA 98.0, Islands isolated 90.5, Islands sparse 95.0, Islands frequent
99.5

| Comparison | n | p | Holm p | A12 | Verdict |
|---|---|---|---|---|---|
| Islands, frequent vs Single GA | 30/30 | 7e-08 | 7e-08 | 0.89 | significant |
| Islands, frequent vs Islands, sparse | 30/30 | 5e-11 | 2e-10 | 0.99 | significant |
| Islands, sparse vs Islands, isolated | 30/30 | 1e-09 | 2e-09 | 0.95 | significant |
| Islands, isolated vs Single GA | 30/30 | 2e-11 | 8e-11 | 0.00 | significant |

"Frequent migration reaches the optimum in 15 of 30 runs. The other treatments fall short in all 30."
Note the last row: A12 = 0.00 means the single GA beat isolated islands in every pairing — splitting
the population with no migration is strictly worse here, while adding migration makes it strictly
better.

## Common Pitfalls

- **Hamming distance on cluster labels overestimates diversity.** The lab is explicit: "Hamming
  distance on cluster labels counts two encodings of the same partition as different ... so it
  overestimates the diversity of partitions."
- **Comparing topologies without matching the selection inside them.** The cellular GA's neighbourhood
  selection is uniform, so only the replacement rule supplies pressure; "a fair comparison of
  topologies would use a fitness-based selection within the neighbourhood (e.g., a tournament) and
  repeated runs."
- **Ignoring population-size differences on a fixed budget.** The cellular grid of 25 versus a
  population of 20 changes how many generations fit in the same evaluation budget.
- **Treating migration frequency and migration size as one knob.** The frequent policy changes both.
- **Sampling population metrics at different points.** The lab samples steady-state diagnostics after
  each `population_size` offspring and generational diagnostics after each generation, precisely
  because the cost differs.
- **Reading a single-run comparison as a result.** The three-model comparison is one run; only the
  island experiment is run 30 times.

## Connections

- [[evolutionary-algorithm]] — the population is step 2 of the general scheme, and the
  generational/steady-state distinction is defined there.
- [[parent-selection]] — topology localises selection, and the steady-state comparison is where
  survivor selection changes the pressure parent selection needs.
- [[crossover-operators]] and [[mutation-operators]] — the operators that run inside each cell or
  island.
- [[fitness-landscape]] — premature convergence is a landscape-level failure the topology is meant to
  delay.
- [[software-module-clustering]] — where the Hamming-on-labels pitfall is realised.
- [[search-based-software-engineering-lecture-4]] — the teaching unit.

## Open Questions

- **The cellular GA is a single run with uniform neighbourhood selection**, so neither the topology
  nor the replacement rule is isolated as the cause; the lab says a fair comparison needs
  fitness-based neighbourhood selection and repetition.
- **The island experiment varies migration size and interval together**, so "frequent" is a bundle,
  not a clean parameter.
- **The isolated-islands result (A12 = 0.00)** shows splitting without migration is harmful on One
  Max, but nothing in the material says how this scales to harder or multimodal problems.
- **Population size is fixed across most experiments**, so the interaction between topology and
  population size is not measured.
