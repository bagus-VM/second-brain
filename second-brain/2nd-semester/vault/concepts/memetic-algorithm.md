---
title: "Memetic Algorithms"
tags: [concept, search-based-software-engineering, semester-2, evolutionary-computation]
course: "Search-Based Software Engineering"
source_count: 2
status: current
last_updated: 2026-11-21
prerequisites: ["[[evolutionary-algorithm]]", "[[hill-climbing]]"]
---

## One-line Summary

A memetic algorithm combines global (evolutionary) search with local search: the global search jumps
out of local optima and the local search fine-tunes inside them, and the lab measures this on both a
deliberately deceptive hurdle landscape and the module-clustering problem.

## Core Intuition

The starting observation is about guarantees: "Since an improvement to a solution does not give us
any guarantees that we are in fact moving towards the optimum, evolutionary algorithms allow
non-local moves. However, evolution may take longer to fine-tune solutions, while local search does
exactly this very efficiently." The term "is commonly used to denote the combination of global and
local search"; it "sometimes also refers to the use of instance-specific knowledge in search
operators, but we will focus on the combination of global and local search in this notebook."

The metaphor is Lamarckian. Local improvement "actually reflects Lamarckian evolution theory, as
individuals can change their own genotype." The alternative is the Baldwin effect: "The genotype is
not improved by the local search, but the fitness is evaluated on an improved genotype," and "the
preference of the locally improvable individuals leads to this establishing in the genotype
eventually through evolution." The lab implements the Lamarckian version, with the justification that
"when implementing algorithms we are not bound by biological realities."

## Formal Definition / Statement

**The hurdle function**, from Prügel-Bennett (2004), "When a genetic algorithm outperforms
hill-climbing", Theoretical Computer Science 320(1):

f(x) = -⌈z(x)/w⌉ - rem(z(x), w)/w

where "z(x) is the number of zeros in the bitstring x; w ∈ {2, 3, ..., n} is the hurdle width;
rem(z(x), w) is the remainder of z(x) divided by w, and ⌈·⌉ is the ceiling function." The optimal
value is 0, at z(x) = 0 (all ones). The landscape requires that "the search not only needs to jump
over all hurdles, but it also needs to jump higher than the preceding hurdles", which defeats both
hill climbing and the (1+1)EA.

**The (1+1)MA** is the smallest complete memetic algorithm: mutate the current point, evaluate the
mutant, run a first-ascent local improvement from the mutant, and "accept if at least as good". The
local improvement shares the caller's evaluation budget: "Local improvement receives the same
evaluator as its caller, along with the starting candidate's already evaluated score. Thus it never
creates a separate budget or scores the starting point twice."

**Population-based MAs add two parameters.** "Applying local improvement on all offspring is
intuitively very computationally expensive", so "the local improvement is therefore usually only done
probabilistically", with `P_localsearch`. And "an upper bound on the number of fitness evaluations per
local search (our local_search_budget) can prevent the local search from wasting the search budget";
"the optional cap counts neighbour evaluations only; the outer evaluation budget always takes
precedence."

## Key Properties

- Global search supplies movement between basins; local search supplies the fine-grained climb.
  Neither alone clears the hurdles.
- The local search is bounded by the same evaluation budget as everything else — it competes with
  offspring for evaluations, it does not get extra.
- Neighbourhood size is the cost driver: "if we use a large n in a bitstring representation, then the
  neighbourhood becomes large, and the exploration done by the local search becomes expensive."
- Local search on every offspring is avoided by design, not by oversight.

## Worked Example

**The hurdle problem, 10 runs with 50,000 evaluations each:**

| Algorithm | Median | Optimum found |
|---|---|---|
| Random | -2.00 | 0/10 |
| Hillclimbing | -2.00 | 0/10 |
| (1+1)EA | -2.00 | 0/10 |
| (1+1)MA | 0.00 | 10/10 |
| GA | -1.00 | 0/10 |
| MA | 0.00 | 10/10 |

"MA vs GA" is 10/10 with p 4e-05 and A12 1.00, "(1+1)MA vs (1+1)EA" is 10/10 with p 2e-05 and
A12 1.00, and "(1+1)MA vs Hillclimbing" is 10/10 with p 4e-05 and A12 1.00 — all significant — and
only the memetic variants clear every hurdle. The lab's one-line explanation: "Local improvement
helps a run make progress after it has jumped a hurdle."

**The size sweep on hurdles** (30 runs per size and algorithm, 2,000-evaluation budget):

| n | Standard GA median | MA median | p | A12 | Verdict |
|---|---|---|---|---|---|
| 100 | -2.0 | -1.0 | 3e-09 | 0.12 | significant |
| 300 | -6.0 | -6.0 | 0.9660 | 0.50 | not significant |
| 500 | -11.0 | -11.0 | 0.0054 | 0.69 | significant |

The same experiment on One Max is a control: "both algorithms reach the optimum in every run within
2,000 evaluations, so all final-fitness comparisons are ties (A12 = 0.5)", and only time-to-optimum
separates them. The budget point the lab draws: "if we use a large n ... the neighbourhood becomes
large, and the exploration done by the local search becomes expensive. An upper bound on the number
of fitness evaluations per local search ... can prevent the local search from wasting the search
budget in those cases where it does not actually contribute."

**The clustering cost experiment** (30 runs, 5,000 evaluations each):

Median MQ over 30 runs: GA 2.291, MA 2.291, MA (capped) 2.256

| Comparison | n | p | Holm p | A12 | Verdict |
|---|---|---|---|---|---|
| GA vs MA | 30/30 | 0.4624 | 0.4624 | 0.56 | not significant |
| GA vs MA (capped) | 30/30 | 0.0006 | 0.0019 | 0.76 | significant |
| MA (capped) vs MA | 30/30 | 0.0038 | 0.0076 | 0.28 | significant |

The explanation: "A full neighbourhood scan can score 342 one-module moves. That uses evaluations the
GA can spend trying new offspring. The cap also favours moves of the first modules because the
neighbourhood is scanned in module order. This example shows why the cost of local search matters
even when each accepted move improves fitness."

## Common Pitfalls

- **Applying local search to every offspring by default.** It is expensive and usually applied with a
  probability, `P_localsearch`.
- **Giving local search its own budget.** It shares the caller's evaluator; the budget must count
  neighbour evaluations.
- **Assuming local search always helps.** On One Max it is a tie on final fitness, and it only helps
  once the neighbourhood is small enough relative to the budget.
- **Ignoring scan order under a cap.** The clustering cap "favours moves of the first modules because
  the neighbourhood is scanned in module order."
- **Reading the 300-bit tie as equivalence.** p = 0.9660, A12 = 0.50 is absence of evidence, not
  evidence of no effect.
- **Confusing Lamarckian and Baldwin.** The lab changes the genotype (Lamarckian); Baldwin leaves the
  genotype alone and evaluates an improved phenotype.

## Connections

- [[evolutionary-algorithm]] — the global half; the MA is a GA plus a local operator.
- [[hill-climbing]] — the local half, here as a first-ascent climber started from a mutated offspring.
- [[fitness-landscape]] — the hurdle landscape is a purpose-built deceitful landscape with many local
  optima.
- [[software-module-clustering]] — the second experiment, where local-search cost is the whole story.
- [[search-algorithm-evaluation]] — the 10-run and 30-run test procedures behind the tables.
- [[search-based-software-engineering-lecture-4]] — the teaching unit.

## Open Questions

- **The hurdle size sweep is non-monotonic** — the MA helps at n = 100 and 500 but not at 300, and the
  material offers no explanation.
- **`P_localsearch = 0.1` is set without justification**, like the other lab parameters.
- **The local-search budget is only tried at one value (20)** in the clustering experiment.
- **The Baldwin variant is described but not implemented**, so it has no numbers.
- **The neighbourhood scan order is noted as a bias under the cap but not controlled for.**
