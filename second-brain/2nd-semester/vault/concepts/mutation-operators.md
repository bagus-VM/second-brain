---
title: "Mutation Operators"
tags: [concept, search-based-software-engineering, semester-2, evolutionary-computation]
course: "Search-Based Software Engineering"
source_count: 2
status: current
last_updated: 2026-11-21
prerequisites: ["[[evolutionary-algorithm]]", "[[crossover-operators]]"]
---

## One-line Summary

Mutation delivers a new genotype from one parent by a random change, and its randomness — not any
sense of direction — is what distinguishes it from other unary operators; the right amount of change
depends on the representation and on the stage of the search.

## Core Intuition

Mutation "causes small, random variance", "acts on one genotype and delivers another", and "the
element of randomness is essential and differentiates it from other unary heuristic operators". It is
the exploitative half of the variation pair: where crossover "makes a big jump to an area somewhere
'in between' two (parent) areas", mutation "creates random small diversions, thereby staying near (in
the area of) the parent". It is also the only operator that can introduce an allele the population
does not already contain.

The size of the "small random variance" is a design choice with a stage-dependent answer, stated
precisely by the lab: "Intuitively, large steps help early on, but towards the end of the search a
10-bit flip almost always destroys more than it fixes, so it struggles to home in on the optimum."

## Formal Definition / Statement

**Binary representation.** "Alter each gene independently with a probability Pm"; "Pm is called the
mutation rate"; "Typically between 1/pop_size and 1/chromosome_length." "(use gray coding)" is the
slide's parenthetical, because "mutation can cause variable effect" on a binary-coded integer, where
flipping one bit can move the value a long way.

**Real-valued representation.** For x = (x1, ..., xl) with xi ∈ [LBi, UBi]:

- **Uniform mutation** — "x'i drawn randomly (uniform) from [LBi, UBi]", "analogous to bit-flipping
  (binary) or random resetting (integers)".
- **Non-uniform mutation** — "add random deviate to each variable separately, taken from N(0, σ) ...
  and then curtail to range": x'i = xi + N(0, σ). "Standard deviation σ, mutation step size, controls
  amount of change (2/3 of drawings will lie in range (-σ to +σ))."

**Permutation representation.** "Normal mutation operators lead to inadmissible solutions": if gene i
has value j and it is changed to k, then "k occurred twice and j no longer occurred." "Therefore must
change at least two values", and "the mutation parameter now reflects the probability that some
operator is applied once to the whole string, rather than individually in each position." The four
named operators:

- **Swap mutation** — "pick two alleles at random and swap their positions."
- **Insert mutation** — "pick two allele values at random; move the second to follow the first,
  shifting the rest along to accommodate." "This preserves most of the order and the adjacency
  information."
- **Scramble mutation** — "pick a subset of genes at random; randomly rearrange the alleles in those
  positions."
- **Inversion mutation** — "invert the substring between two alleles." "Preserves most adjacency
  information (only breaks two links) but disruptive of order information."

## Key Properties

- The rate and the step size are different parameters; conflating them makes experiments
  incomparable.
- On a bitstring, "mutation can cause variable effect", which is why Gray coding is recommended for
  integer-valued genes.
- Mutation is the only source of new alleles: a mutation-only EA is possible, a crossover-only EA is
  not.
- For a permutation, the parameter is per-operator, not per-position.

## Worked Example

**The lab's three bitstring operators.** `avg_mutate` flips each bit with probability 1/n, "about one
flip per offspring"; `mutate1` flips one bit with probability `P_mutate = 0.05`; `mutate10` flips ten
bits with probability `P_mutate = 0.05`. On n = 100 with a 5,000-evaluation budget, the lab observes
that "the default operator (each bit flips with probability 1/n) keeps more diversity and reaches the
best fitness, while the 10-bit operator stagnates early."

**Then the warning that stops the result being misread.** "The three operators differ in two ways.
mutate1 and mutate10 only mutate with probability P_mutate = 0.05, so on average they flip only 0.05
and about 0.5 bits per offspring, whereas avg_mutate flips one bit on average and mutates most
offspring. The comparison therefore confounds the mutation rate with the step size. To study step
size alone, we would compare mutate1 and mutate10 with P_mutate = 1, or scale P_mutate so that the
expected number of flips is the same, and repeat the runs."

So the honest reading of the 10-bit result is a statement about step size near the optimum: "a 10-bit
flip almost always destroys more than it fixes." The three-way comparison itself is one run per
operator and is not evidence about rate or step size separately.

## Common Pitfalls

- **Confusing rate with step size.** The lab's own three-way experiment does this on purpose to show
  the trap.
- **Reading one run per operator as a result.** The mutation comparison is explicitly single-run;
  separating finer differences "would need repeated runs".
- **A large step near the optimum.** A 10-bit flip "almost always destroys more than it fixes", so it
  "struggles to home in on the optimum."
- **Bitwise mutation on a permutation.** It produces inadmissible solutions; at least two values must
  change, and swap/insert/scramble/inversion are the admissible alternatives.
- **Ignoring the encoding for integer genes.** Flipping a bit of a binary-coded integer can move it
  far; Gray coding is the slide's mitigation.
- **Assuming insert and swap are interchangeable.** Insert "preserves most of the order and the
  adjacency information" where swap does not.

## Connections

- [[evolutionary-algorithm]] — mutation is step 5 of the general scheme; the ES mutation rate 1/n is
  exactly `avg_mutate`.
- [[crossover-operators]] — the arity-2 variation operator and the other half of the novelty/quality
  trade.
- [[population-topology]] — mutation supplies the diversity that topology and selection then spend.
- [[fitness-landscape]] — "large steps help early, hurt late" is a statement about the neighbourhood
  size relative to the distance to the optimum.
- [[search-based-software-engineering-lecture-4]] — the teaching unit.

## Open Questions

- **The mutation comparison confounds rate and step size**, and the corrected experiment the lab
  proposes (P_mutate = 1, or scaled rates) is not carried out.
- **The (1/pop_size, 1/chromosome_length) range** is given without justification, and the lab's
  default 1/n sits at its upper end.
- **The Gray-coding recommendation is asserted**, not measured; no experiment compares binary with
  Gray coding.
- **The four permutation operators are described but not implemented**, so none has a measured
  result.
