---
title: "Parent and Survivor Selection"
tags: [concept, search-based-software-engineering, semester-2, evolutionary-computation]
course: "Search-Based Software Engineering"
source_count: 2
status: current
last_updated: 2026-11-21
prerequisites: ["[[evolutionary-algorithm]]", "[[fitness-landscape]]"]
---

## One-line Summary

Selection decides which individuals reproduce (parent selection) and which survive into the next
generation (survivor selection); it is representation-independent, usually probabilistic, and is the
evolutionary algorithm's only mechanism for turning stored fitness into reproductive opportunity.

## Core Intuition

An evolutionary algorithm runs on two opposing pressures, and the slides draw them as one picture.
Genetic operators — "mutation" and "recombination" — "increase population diversity", while selection
— "of parents" and "of survivors" — decreases it. The labels under the columns are "push towards
novelty" and "push towards quality".

Parent selection is that pressure applied before reproduction: it "identifies individuals to become
parents" — "selection from current generation to take part in mating". Survivor selection applies it
afterwards: "selection from parents + offspring to go into next generation". Both "push the population
towards higher fitness", and both are "representation-independent" — they read stored scores, never
genotypes.

The design constraint is bias without guarantee. Selection is "usually probabilistic": "high quality
solutions more likely to be selected than low quality, but not guaranteed", and "even the worst
individual in the current population usually has a non-zero probability of being selected". The slides
attach a reason — "this stochastic nature can aid escape from local optima" — so even a weak selection
operator does exploration work, by keeping the population from committing to the best genotype.

## Formal Definition / Statement

**The two roles.** Parent selection chooses who takes part in mating; survivor selection chooses from
parents plus offspring who goes on. The lab implements survivor selection two ways: "In age-based
selection one usually produces as many offspring as there are parents, and then replaces the parents
with the offspring. In fitness-based selection, we rank the parents and the offspring, and take the
best of all." A generational GA uses the first, a steady-state GA the second; "Elitism is a special
case, where the best individuals of the population always survive, while other means are used for the
rest of the population."

**Rank selection**, from the slides, is two numbers and one formula: "The best individual (i=0) is
given a fitness s, between 1 and 2"; "The worst individual (i=N-1) is given 2 - s"; intermediate
individuals by interpolation,

f(i) = s - 2i(s - 1)/(N - 1)

"Since this prescription automatically gives an average fitness of 1, the fitness values translate
directly as the expected number of reproductive opportunities." With "s ... set to 2, the worst string
gets no chance of reproduction." The lab implements the same expression as a rank weight and runs
roulette selection over the weights: `weight = rank_bias - (2 * i * (rank_bias - 1)) / (N - 1)`, with
`rank_bias` in [1,2].

**The four operators the lab implements.**

- **Tournament selection** — the size is the only parameter and the only knob for pressure.
  `random.sample` draws without replacement by default; `replacement=True` uses `random.choices`. It
  "returns an (individual, score) pair and compares the stored scores, so selection uses no additional
  fitness evaluations."
- **Roulette-wheel / fitness-proportionate** — sample uniformly in [0, sum of fitness] and walk the
  population accumulating fitness until the running sum exceeds the sample. It "requires non-negative
  fitness values; if all individuals have fitness 0, our implementation falls back to a uniform
  choice."
- **Rank selection** — roulette over the rank weights above, so "the probability is calculated based
  on the rank in the population sorted by fitness, rather than the actual fitness value."
- **Uniform selection** — every individual equally likely. "Although this removes selection pressure,
  this is usually compensated with a strong fitness-based survivor selection mechanism."

## Key Properties

**Pressure rises with the parameter.** On the toy population {5,4,3,2,1,0} the best individual takes a
5/15 share; skewed to {5,1,1,1,1,0} the best individual alone has "a probability of 56%" (sum 9).
Rank selection with bias 2 gives "the worst individual ... a 0% chance"; bias 1 makes "all
individuals ... the same probability"; the lab picks `rank_bias = 1.4` as "a reasonable default". The
tournament analogue of bias 1 is size 1, i.e. random parents.

**Without replacement protects the worst individual.** "Even with small tournament size the worst
individual was not chosen in any of these cases. The reason is that we are using tournament selection
without replacement." With replacement, "there is a chance that the worst individual gets selected."

**Selection costs no evaluations.** Every operator here reads the scores already stored in the
`(individual, score)` pairs.

## Worked Example

**A tournament-size sweep on One Max** (single runs, n = 100, elite size 1, 1,000 evaluations; sizes 1,
2, 5, 10). "Too little selective pressure (tournament size 1, i.e. random parent selection) leaves the
population diverse but makes very slow progress, while the larger tournaments lose diversity quickly
and improve fastest." Two cautions follow: "Very large tournaments might be too eager on harder
problems, but premature convergence is not much of a problem on one max. These are single runs; the
effect of size 1 is large enough to be visible, but finer differences (e.g., between sizes 5 and 10)
would need repeated runs."

**The clustering comparison, 30 runs.** On Python's email module dependency graph — generational GA
with elitism, population 20, tournament size 5, rank bias 1.4, `P_xover` 0.7, 5,000 evaluations:

| Statistic | Value |
|---|---|
| Median MQ over 30 runs | Tournament 2.291, Roulette 2.159, Rank 2.141 |
| Tournament vs Roulette | 30/30, p 2e-07, Holm 3e-07, A12 0.89 — significant |
| Tournament vs Rank | 30/30, p 8e-08, Holm 2e-07, A12 0.90 — significant |
| Roulette vs Rank | 30/30, p 1.0000, Holm 1.0000, A12 0.50 — not significant |

The interpretation matters more than the ranking. "Since MQ values for competing clusterings span a
fairly narrow range, fitness-proportionate (roulette wheel) selection struggles to tell good
clusterings from mediocre ones; its selective pressure is much weaker here than on one max. Rank
selection does not depend on the fitness values themselves, but with a rank bias of 1.4 its pressure is
also low." And the honest caveat: "this comparison confounds the operator with its parameter: a
tournament of size 5 exerts much more pressure than a rank bias of 1.4, so the result says more about
selective pressure than about tournaments as such."

**Parent and survivor selection are not independent.** Running tournament size 6 and 2 against both
the generational and the steady-state GA: "Steady-state survivor selection continuously removes poor
individuals, so it can drive rapid convergence even with weak parent selection. For the generational
GA, parent selection supplies more of the pressure."

## Common Pitfalls

- **Comparing selection operators across different parameter settings.** Tournament size 5 versus rank
  bias 1.4 measures pressure, not the operators.
- **Charging selection for fitness evaluations.** Tournament and rank selection read stored scores; a
  tournament that re-evaluates its candidates is broken.
- **Assuming roulette works on any fitness.** It needs non-negative values and is dominated by one
  high-fitness outlier — the 5-of-9 example selects that individual 56% of the time.
- **Reading a single run as a result.** The tournament-size sweep is one run per size; only the size-1
  effect is large enough to see.
- **Using uniform selection alone.** It removes pressure entirely and only makes sense with a strong
  fitness-based survivor selection to compensate.
- **Treating a failed test as equivalence.** Roulette and rank selection are "not significantly
  different"; the A12 interval includes 0.5, which is absence of evidence, not evidence of equality.

## Connections

- [[evolutionary-algorithm]] — the general scheme; selection is step 3 (parents) and step 6 (survivors)
  of the seven decisions.
- [[fitness-landscape]] — why even weak selection helps: its randomness is an escape route from local
  optima.
- [[crossover-operators]] and [[mutation-operators]] — the variation side of the same two-force picture,
  whose job is to add the diversity that selection removes.
- [[population-topology]] — survivor selection is what a cellular or island model applies locally.
- [[search-algorithm-evaluation]] — every p-value and A12 on this page comes from that procedure (30
  runs, common seeds, Mann-Whitney, Holm).
- [[search-based-software-engineering-lecture-4]] — where the slides and lab present this.

## Open Questions

- **Pressure is never quantified.** The lab varies tournament size and rank bias but gives no absolute
  calibration of either, and the clustering comparison is the only place the two are set against each
  other.
- **The slides' s and the lab's rank_bias are the same parameter under two names**, and the slides
  state s ∈ [1,2] without saying how to choose it.
- **The claim that worst-individual selection "can aid escape from local optima"** is asserted, and no
  experiment in the material isolates that effect.
- **The clustering MQ range is narrow, but the lab does not say how narrow**; the weakening of roulette
  selection is described, not measured directly.
