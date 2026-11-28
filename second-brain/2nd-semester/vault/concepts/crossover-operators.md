---
title: "Crossover and Recombination Operators"
tags: [concept, search-based-software-engineering, semester-2, evolutionary-computation]
course: "Search-Based Software Engineering"
source_count: 2
status: current
last_updated: 2026-11-21
prerequisites: ["[[evolutionary-algorithm]]", "[[parent-selection]]"]
---

## One-line Summary

Recombination merges the genetic material of two (or more) parents into offspring; the operator and
its rate are design choices tied to the representation, and the lab measures whether the benefit
comes from combining parents or is just a large random jump.

## Core Intuition

Variation operators "generate new candidate solutions" and are "divided into two types according to
their arity": "Arity 1: mutation operators; Arity >1: recombination operators; Arity = 2 typically
called crossover". Recombination "merges information from parents into offspring", but the slides are
careful about the expectation: "Choice of what information to merge is stochastic", "Most offspring
may be worse, or the same as the parents", and "Hope is that some are better by combining elements of
genotypes that lead to good traits." The metaphor is a breeder's: the "principle has been used for
millennia by breeders of plants and livestock."

That hope is testable, and the lab tests it directly with the headless-chicken control: replace one
parent with a random individual. If the search still works, crossover is "actually just ... a kind of
macro-mutation"; if it stops working, "it is the actual combination of parent genetic material that
leads to an improvement."

## Formal Definition / Statement

**1-point crossover** chooses a random point, splits both parents there and exchanges the tails.
`Pc` is "typically in range (0.6, 0.9)".

**Positional bias.** "Performance with 1-point crossover depends on the order that variables occur in
the representation": it is "more likely to keep together genes that are near each other" and "can
never keep together genes from opposite ends of string". **n-point** (choose n random points, "glue
parts, alternating between parents") is a "generalisation of 1-point (still some positional bias)".
**Uniform crossover** removes the bias: "Flip a coin for each gene of the first child", "Make an
inverse copy of the gene for the second child", "Inheritance is independent of position."

**Real-valued representations.**

- Discrete — "each allele value in offspring z comes from one of its parents (x,y) with equal
  probability: zi = xi or yi", using n-point or uniform.
- Intermediate — "creating children 'between' parents (hence a.k.a. arithmetic recombination)":
  zi = α xi + (1 - α) yi with 0 ≤ α ≤ 1, where α is constant ("uniform arithmetical crossover"),
  variable ("e.g. depend on the age of the population"), or "picked at random every time".
- The three named operators: **single arithmetic crossover** (pick one gene k and mix it), **simple
  arithmetic crossover** (pick a random gene k and mix from there to the end), **whole arithmetic
  crossover** ("Most commonly used", mixing the whole vector).

**Multi-parent crossover.** "Diagonal crossover for n parents: choose n-1 crossover points (same in
each parent), compose n children from the segments of the parents in along a 'diagonal', wrapping
around." "This operator generalises 1-point crossover."

**Permutation representation.** "Normal crossover operators will often lead to inadmissible
solutions" — the deck's example is 12345 × 54321 producing 12321 and 54345, where values repeat and
disappear. Specialised operators "focus on combining order or adjacency information from the two
parents": **order-1 crossover** copies an arbitrary part of the first parent, then fills the rest in
the order of the second parent, "wrapping around at the end"; **cycle crossover** builds allele
cycles from the two parents and copies alternate cycles.

**Crossover versus mutation.** The decade-long debate resolves to "it depends on the problem, but in
general, it is good to have both": "mutation-only-EA is possible, xover-only-EA would not work."
"Crossover is explorative, it makes a big jump to an area somewhere 'in between' two (parent) areas"
and "only crossover can combine information from two parents"; "mutation is exploitative ... only
mutation can introduce new information (alleles)."

## Key Properties

- `Pc` is a separate parameter: crossover is applied with a probability, otherwise the parents are
  copied unchanged.
- Uniform crossover removes positional bias; 1-point and n-point keep it, which is useful only if the
  representation's variable order is known and meaningful.
- Most offspring are no better than their parents; recombination is a population-level bet, not a
  per-offspring guarantee.
- Only mutation introduces alleles the population does not already contain, which is why a
  crossover-only EA cannot work.

## Worked Example

**The operators on two extreme parents.** With parent1 = ten 0s and parent2 = ten 1s, single-point
crossover "will always be either a sequence of 0 followed by a sequence of 1, or vice versa";
two-point crossover shows "some variation"; uniform crossover produces "offspring consisting of more
variation in 1s and 0s, but these will always be chosen from parents and not random."

**The 30-run One Max comparison** (n = 100, 1,000-evaluation budget, tournament size 2, single-point
mutation, elitism):

Median final fitness over 30 runs: Singlepoint 91.0, Uniform 94.5, Twopoint 91.0, Chicken 73.0

| Comparison | n | p | Holm p | A12 | Verdict |
|---|---|---|---|---|---|
| Uniform vs Singlepoint | 30/30 | 1e-08 | 3e-08 | 0.93 | significant |
| Twopoint vs Singlepoint | 30/30 | 0.3981 | 0.3981 | 0.56 | not significant |
| Singlepoint vs Chicken | 30/30 | 3e-11 | 1e-10 | 1.00 | significant |
| Uniform vs Chicken | 30/30 | 3e-11 | 1e-10 | 1.00 | significant |

The lab's reading: "uniform crossover reaches a significantly higher final fitness than single-point
crossover, with a large effect size, whereas two-point crossover shows no significant difference from
single-point crossover. The headless chicken variant is worse than both single-point and uniform
crossover in every pair of runs (A12 = 1). Replacing one parent by a random individual destroys the
benefit, so on one max it is the actual combination of parental genetic material, not just the
macro-mutation effect of crossover, that helps the search." The ECDFs add that uniform crossover
"reaches 90 in all 30 runs", while the headless chicken variant "falls short of both targets in every
run."

## Common Pitfalls

- **Reading the headless-chicken result as "crossover always helps".** On One Max the benefit is real;
  on the clustering problem it is not so simple (below).
- **Crossover on arbitrary cluster labels.** "Cluster labels are arbitrary, so single-point crossover
  mixes label assignments rather than clusters."
- **Assuming two-point beats one-point.** The lab measures no significant difference between them.
- **Forgetting `Pc` is applied.** Crossover happens only with probability `Pc`; otherwise the offspring
  are the parents copied.
- **Ignoring positional bias.** 1-point "can never keep together genes from opposite ends of string";
  if the problem's structure is positional, that bias is either a bug or a feature, and usually the
  former.
- **Ordinary crossover on a permutation.** It produces inadmissible solutions; order-1 or cycle
  crossover is required.

## Connections

- [[evolutionary-algorithm]] — recombination is step 4 of the general scheme.
- [[parent-selection]] — which individuals get to be the two parents.
- [[mutation-operators]] — the other, arity-1 variation operator; the "crossover or mutation" trade is
  this page plus that one.
- [[software-module-clustering]] — where the label-arbitrariness pitfall is realised.
- [[search-algorithm-evaluation]] — the 30-run test procedure behind the table.
- [[search-based-software-engineering-lecture-4]] — the teaching unit.

## Open Questions

- **The headless-chicken test is a control, not a proof** — it shows crossover needs parental material
  on One Max, but the lab says the influence of crossover "is part of active research, and also
  depends on the problem we are trying to solve."
- **No guidance on choosing `Pc`** beyond the slide's (0.6, 0.9) range; the lab keeps it at 0.7
  throughout.
- **Two-point's extra cut points do not help here, and why is not established** — the test cannot
  separate them from single-point.
- **Order-1 and cycle crossover are described but never implemented or measured**, so the permutation
  operators carry no numbers.
- **Uniform crossover wins on One Max**, but whether that transfers to problems where positional
  structure matters is untested.
