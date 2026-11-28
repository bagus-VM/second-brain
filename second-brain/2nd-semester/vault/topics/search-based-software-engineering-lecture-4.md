---
title: "Search-Based Software Engineering — Lecture 4 Overview (Evolutionary Algorithms, Part 2)"
tags: [topic, search-based-software-engineering, semester-2, evolutionary-computation]
course: "Search-Based Software Engineering"
source_count: 2
status: current
last_updated: 2026-11-21
prerequisites: ["[[evolutionary-algorithm]]"]
---

## One-line Summary

Part 2 turns the operators of the first evolutionary-algorithms unit inside out: the slides walk the
components of an EA (representation, evaluation, selection, variation, population, initialisation,
termination) and end on the software-module-clustering case study, while the Jupyter lab replaces each
operator with alternatives and measures them across 10- and 30-run experiments.

## Core Map

```
Lecture 4 — Evolutionary Algorithms Part 2 (slides + lab)
│
├── Slides: components of an EA
│   ├── Representation
│   │   ├── phenotype vs genotype; encoding / decoding; genes, loci, alleles
│   │   └── binary · integer · real-valued (Ackley) · permutation (TSP) · tree
│   ├── Evaluation function
│   ├── Selection
│   │   ├── parent selection · survivor selection
│   │   ├── two competing forces: mutation/recombination ↑ diversity,
│   │   │   selection of parents/survivors ↓ diversity
│   │   ├── representation-independent; usually probabilistic; worst keeps
│   │   │   non-zero probability (aids escape from local optima)
│   │   └── rank selection: f(i) = s - 2i(s-1)/(N-1)
│   ├── Variation
│   │   ├── arity 1 = mutation · arity > 1 = recombination · arity 2 = crossover
│   │   ├── 1-point (Pc ≈ 0.6-0.9) · positional bias · n-point · uniform
│   │   ├── real-valued: discrete · intermediate/arithmetic (single/simple/whole)
│   │   ├── multi-parent: diagonal crossover
│   │   ├── permutation: order-1 · cycle crossover (ordinary → inadmissible)
│   │   ├── crossover vs mutation (both, but roles differ)
│   │   └── mutation: Pm · uniform / non-uniform (σ) · swap/insert/scramble/inversion
│   ├── Population
│   │   ├── multiset; may carry a spatial structure; the unit of evolution
│   │   ├── diversity = different fitnesses / phenotypes / genotypes
│   │   └── generational vs steady-state; generation gap 1.0 vs 1/pop_size
│   ├── Initialisation (random; is smart seeding worth it?)
│   ├── Termination (fitness · generations · diversity · stagnation)
│   └── Case study: Software Module Clustering
│       Mitchell & Mancoridis, Bunch; partition, MDG, Modularisation Quality
│
└── Lab: replacing and measuring operators on One Max and the email MDG
    ├── survivor selection — age- vs fitness-based; elitism; GA vs SS-GA
    ├── parent selection
    │   ├── tournament (size 1/2/5/10) · roulette wheel · rank (bias 1/1.3/1.7/2) · uniform
    │   └── clustering: Tournament 2.291 > Roulette 2.159 ≈ Rank 2.141
    ├── crossover — single-point vs two-point vs uniform vs headless chicken
    │       Uniform 94.5 > Singlepoint 91.0 ≈ Twopoint 91.0 > Chicken 73.0
    ├── mutation — avg (1/n) vs 1-bit vs 10-bit (rate confounded with step size)
    ├── population topology
    │   ├── cellular GA — 5×5 grid, neighbourhood selection, synchronous replacement
    │   └── island model — 4×10 ring:
    │       isolated 90.5 < sparse 95.0 < frequent 99.5 > single GA 98.0
    ├── memetic algorithms
    │   ├── hurdle function (Prügel-Bennett); (1+1)MA; Lamarckian vs Baldwin
    │   ├── hurdles: MA 0.00 10/10, (1+1)MA 0.00 10/10; GA/HC/(1+1)EA all 0/10
    │   ├── size sweeps n = 100/300/500 (hurdles and One Max control)
    │   └── clustering cost of local search: MA (capped) 2.256
    └── evaluation — run_all, 30 runs (10 for hurdles), Mann-Whitney + Holm + A12,
        convergence medians with IQR bands, ECDFs for time-to-target
            -> [[evolutionary-algorithm]], [[parent-selection]], [[crossover-operators]],
               [[mutation-operators]], [[population-topology]], [[memetic-algorithm]],
               [[software-module-clustering]]
```

## Key Concepts at a Glance

| Page | Core idea |
|------|-----------|
| [[parent-selection]] | Parent + survivor selection, four parent-selection operators, the pressure/parameter confound |
| [[crossover-operators]] | 1-point/n-point/uniform, arithmetic and permutation crossover, the headless-chicken control |
| [[mutation-operators]] | Rate vs step size, uniform/non-uniform mutation, swap/insert/scramble/inversion |
| [[population-topology]] | Cellular GA, island models, migration, diversity measures |
| [[memetic-algorithm]] | Global plus local search; the hurdle problem; Lamarckian vs Baldwin |
| [[software-module-clustering]] | MDG, MQ, the Bunch case study, the multi-objective outlook |
| [[evolutionary-algorithm]] | The scheme and the Part 1 material these pages extend |
| [[search-algorithm-evaluation]] | The statistics behind every comparison in the lab |

## Lecture Structure

**Naming note.** The raw file is numbered 5 (`5_EvolutionaryAlgorithms_Part2.pdf`), but this is the
fourth teaching unit ingested: it follows `4_EvolutionaryAlgorithms_Part1`, which is
[[search-based-software-engineering-lecture-3]]. The slides keep Part 1's contents list ("What is
Evolution? / History of Evolutionary Computation / Evolutionary Algorithms") and then move straight
into the EA components.

**Slides (`5_EvolutionaryAlgorithms_Part2.pdf`, Gordon Fraser):**

1. **Components of an EA** — representation (phenotype/genotype, encoding/decoding, genes/loci/
   alleles) with binary, integer, real-valued, permutation and tree examples.
2. **Evaluation function**, then **selection** — parent vs survivor selection; the two competing
   forces; the rank-selection recipe.
3. **Variation** — crossover (1-point, n-point, uniform, arithmetic, multi-parent, permutation
   variants) and mutation (binary, real-valued, permutation variants), plus the crossover-or-mutation
   debate.
4. **Population** — multiset, spatial structure, diversity, generational vs steady-state, generation
   gap.
5. **Initialisation** and **termination**.
6. **Case study: software module clustering** (Mitchell and Mancoridis) — the deck stops at the MQ
   definition.

**Lab (`5_EvolutionaryAlgorithms_Jupyter_Part2`, 55 pages, 2026-11-17):**

1. Survivor selection and elitism; the generational and steady-state GA compared on population
   diagnostics.
2. Parent selection: tournament, roulette wheel, rank and uniform selection, with toy-population
   histograms and a tournament-size sweep.
3. Alternative crossover operators: two-point, uniform and the headless-chicken control, over 30 runs.
4. Mutation operators: average, 1-bit and 10-bit, and the rate/step-size confound.
5. Cellular genetic algorithms on a 5×5 grid.
6. Island models with ring migration, four treatments over 30 runs.
7. Memetic algorithms on the hurdle problem: (1+1)MA, MA, size sweeps, and the clustering cost of
   local search.
8. Software module clustering on the email package MDG: parent selection and the cost of local
   improvement, plus the multi-objective outlook.

## Exam-Relevant Points

1. **Selection has two jobs** — parent selection before reproduction and survivor selection after —
   and both are representation-independent and probabilistic, with the worst individual usually keeping
   a non-zero chance "which aids escape from local optima".
2. **Rank selection's formula** f(i) = s - 2i(s-1)/(N-1), with average fitness 1 so the values are
   expected reproductive opportunities; s = 2 gives the worst string no chance.
3. **Positional bias** is the reason to prefer uniform crossover: 1-point keeps near genes together and
   "can never keep together genes from opposite ends of string."
4. **Ordinary crossover and mutation are inadmissible on permutations**; order-1 and cycle crossover,
   and swap/insert/scramble/inversion, exist to respect order and adjacency.
5. **Mutation rate and step size are different parameters**, and the lab's three-way mutation
   comparison deliberately confounds them.
6. **Population topology trades speed for robustness**: the island experiment runs isolated 90.5 <
   sparse 95.0 < frequent 99.5, with frequent migration beating a single GA, and only frequent
   migration reaching the optimum (15 of 30 runs).
7. **A memetic algorithm combines global and local search**: on the hurdle problem both memetic
   variants reach the optimum in all 10 runs where random search, hill climbing, the (1+1)EA and the GA
   reach it in none.
8. **Local search costs evaluations**: on module clustering the capped MA (2.256) is significantly
   worse than GA/MA (2.291), because a full neighbourhood scan can score 342 one-move neighbours.
9. **Cluster labels are arbitrary**, so single-point crossover mixes label assignments and Hamming
   distance over labels overestimates diversity.

## Connections

- [[search-based-software-engineering-lecture-3]] — Part 1, which this unit extends; it defines the
  general scheme and the evolution-strategy family.
- [[evolutionary-algorithm]] — the concept page this unit's operators are grafted onto.
- [[search-algorithm-evaluation]] — the 30-run, common-seed, Mann-Whitney + Holm + A12 procedure the
  lab reuses (and `run_all` from Lecture 2's lab).
- [[hill-climbing]] — the local half of a memetic algorithm, and the baseline the hurdle problem
  defeats.
- [[sbse-paradigm]] — module clustering as a canonical SBSE application.
- [[search-based-software-engineering-lecture-0]] — assignment A2 uses NSGA-II, and the multi-objective
  module-clustering formulation is a later lecture.

## Open Questions

- **The slides stop after the MQ formula and the case study.** There is no slide-level coverage of the
  lab's measurements, so a student revising from slides alone has the operators but none of the
  evidence.
- **The multi-objective formulation is deferred.** The lab names the MCA/ECA formulations and the
  Two-Archive algorithm but says they "will revisit these ideas when we get to multi-objective search";
  no such deck is in `raw/`.
- **Several lab results are single runs**, and the lab says so: the population-diagnostics plots, the
  tournament/rank-bias sweeps, the mutation comparison and the cellular-vs-generational comparison all
  note that repeated runs would be needed.
- **The setup is not in `raw/`.** The CMake / Jupyter project and the lab's support module
  (`sbse_support`, providing `Evaluations`, `compare`, `print_comparison` and `seed_everything`) are
  not present; only a URL file pointing at a GitHub repository is.
- **The parameter defaults are unprovenanced** — `P_xover` 0.7, `P_mutate` 0.05, `P_localsearch` 0.1,
  rank bias 1.4, tournament size 3/5 and the local-search cap of 20 are chosen without justification.
- **The hurdle size sweep is non-monotonic** (the MA helps at n = 100 and 500 but not 300) and is not
  explained.
