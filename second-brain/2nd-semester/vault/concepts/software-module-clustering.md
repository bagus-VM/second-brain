---
title: "Software Module Clustering"
tags: [concept, search-based-software-engineering, semester-2, evolutionary-computation]
course: "Search-Based Software Engineering"
source_count: 2
status: current
last_updated: 2026-11-21
prerequisites: ["[[sbse-paradigm]]", "[[search-based-software-engineering-lecture-3]]"]
---

## One-line Summary

Software module clustering recovers a system's decomposition by partitioning its module dependency
graph so that cohesive nodes share a cluster and independent nodes are separated, scored by
Modularisation Quality (MQ) — the classical local-search SBSE example, adapted here to an
evolutionary algorithm.

## Core Intuition

The case study is Mitchell and Mancoridis (2006) on the Bunch tool, "a classical SBSE example of
local search" that the lecture asks "can we adapt it to use an EA?" The aim: "find a good partitioning
of the software structure", where a partition is "a decomposition of a set of elements into mutually
disjoint clusters" and "a good partition is a partition where highly interdependent nodes are grouped
in the same clusters, [and] independent nodes are assigned to separate clusters."

Why recover the decomposition at all, when a developer may already know it? "Grouping gives some
semantic information": "we find out which components are strongly related to each other" and "which
components are not so strongly connected", giving "an idea of the logical subsystem structure of the
entire system". The cases where that knowledge is missing are the motivation: "Documentation may not
exist", "there are constant changes in who uses and develops a system", and "automatic clustering
gives a roadmap of the software's structure" that "helps understanding [of] legacy systems" and lets
you "compare documented structure with the inherent structure of the system."

## Formal Definition / Statement

**Module dependency graph (MDG).** "Well designed software systems are organised into cohesive
clusters that are loosely interconnected." The MDG's "nodes are modules/classes/files/packages/
functions" and its "edges are relations between these (calls/inheritance/instantiation)."

**Modularisation Quality (MQ).** "As MQ is large, Quality of modularisation is better." MQ is "sum of
MF (Modularisation Factor)" over the clusters, where "intra-edges i: edges that start and end within
the same cluster" and "inter-edges j: edges which start and end in different clusters". The slide
figure labels one example with i = 2, 1, 3 and j = 2, 3, 1 per cluster.

Note on provenance: the deck shows the Modularisation Factor as an image, and the text extraction
loses the expression, so the factor below is the lab's implementation rather than a slide
transcription. The lab computes MQ as "the sum, over clusters, of intra-cluster edges divided by
intra-cluster edges plus half the inter-cluster edges":

for each cluster with i > 0: mq += i / (i + 0.5 * e)

**Representation.** The lab uses "the same list-of-cluster-ids representation as before": a solution
is `[random.randint(0, n-1) for _ in range(n)]`, one cluster id per module. A module's cluster is a
single value, and because ids are arbitrary there is no ordering among clusters.

**Variation operators.** "Crossover can be reused unchanged (singlepoint_crossover works on any
list)"; mutation "again needs to respect the representation: we move a single, randomly chosen module
to a different, randomly chosen cluster" — never a no-op.

## Key Properties

- MQ rewards cohesion (intra-edges) and penalises coupling (inter-edges) in one number: the objective
  is a single scalar, so the trade-off between the two is collapsed by hand.
- The search space is huge — partitions of n modules — but the representation makes any list of ids a
  valid partition, so there are no infeasible solutions and no repair operator is needed.
- The fitness range is narrow for competing clusterings, which weakens value-based selection.
- Cluster ids are arbitrary, so two encodings can denote the same partition; that is a representation
  quirk, not a property of the problem.

## Worked Example

**Parent selection on Python's email package MDG, 30 runs** (generational GA with elitism, population
20, tournament size 5, rank bias 1.4, `P_xover` 0.7, 5,000 evaluations):

Median MQ over 30 runs: Tournament 2.291, Roulette 2.159, Rank 2.141

| Comparison | n | p | Holm p | A12 | Verdict |
|---|---|---|---|---|---|
| Tournament vs Roulette | 30/30 | 2e-07 | 3e-07 | 0.89 | significant |
| Tournament vs Rank | 30/30 | 8e-08 | 2e-07 | 0.90 | significant |
| Roulette vs Rank | 30/30 | 1.0000 | 1.0000 | 0.50 | not significant |

The caveats are as important as the numbers: "Since MQ values for competing clusterings span a fairly
narrow range, fitness-proportionate (roulette wheel) selection struggles to tell good clusterings
from mediocre ones; its selective pressure is much weaker here than on one max"; the comparison
"confounds the operator with its parameter"; "cluster labels are arbitrary, so single-point crossover
mixes label assignments rather than clusters"; and "Hamming distance on cluster labels counts two
encodings of the same partition as different ... so it overestimates the diversity of partitions."

**The memetic experiment on the same MDG** (30 runs, 5,000 evaluations) returns GA 2.291, MA 2.291,
MA (capped, 20 neighbour evaluations) 2.256, with the cap scoring significantly worse — a full
neighbourhood scan can score 342 one-module moves, and that is the budget the local search spends.

## Common Pitfalls

- **Reading cluster ids as ordered or meaningful.** They are arbitrary, which is why single-point
  crossover mixes label assignments rather than clusters, and why Hamming distance over labels
  overestimates diversity.
- **Assuming roulette selection behaves as on One Max.** MQ's narrow range makes value-proportional
  pressure weak.
- **Judging the operators rather than the pressure.** Tournament size 5 versus rank bias 1.4 confounds
  operator with parameter.
- **Using ordinary permutation or bitwise operators.** Mutation here must move a module to a different
  cluster (a real move), not flip a label to the same value.
- **Forgetting the cost of local search.** Every neighbour scored is an evaluation the GA cannot spend
  on new offspring.
- **Treating MQ as the only objective.** It bundles cohesion and coupling by hand; the multi-objective
  formulation below argues they should be separate.

## Connections

- [[sbse-paradigm]] — module clustering is one of the paradigm's canonical applications.
- [[search-based-software-engineering-lecture-3]] — Part 1 presents the MDG, the representation and the
  MQ definition this page reuses.
- [[evolutionary-algorithm]] — the search this page's operators are plugged into.
- [[memetic-algorithm]] — the cost-of-local-search experiment runs on this problem.
- [[parent-selection]] — the selection comparison above.
- [[reverse-and-reengineering]] — recovering a system's structure automates the reengineering concern.
- [[search-based-software-engineering-lecture-4]] — the teaching unit.

## Open Questions

- **The Modularisation Factor expression is not recoverable from the extracted slides** — the formula
  on this page is the lab's implementation, labelled as reconstructed.
- **MQ's optimum for the email MDG is unknown**, so the lab uses "MQ targets 2.0 and 2.3 as fixed
  quality thresholds for this MDG, not as estimates of the unknown optimum."
- **The multi-objective formulations are deferred.** Praditwong, Harman and Yao (2011) treat module
  clustering as "a genuinely multi-objective problem", proposing "the Maximising Cluster Approach
  (MCA) and the Equal-size Cluster Approach (ECA), each with five objectives: for example, the sum of
  intra-cluster edges, the sum of inter-cluster edges, the number of clusters and MQ itself", with "a
  balanced cluster size ... one of the objectives rather than a constraint" in ECA, searched by "the
  Two-Archive multi-objective evolutionary algorithm". The lab says this "will revisit these ideas
  when we get to multi-objective search."
- **Cluster-id arbitrariness is described but not repaired**, so no canonical relabelling is applied
  before measuring diversity.
