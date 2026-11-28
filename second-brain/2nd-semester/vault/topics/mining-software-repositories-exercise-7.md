---
title: "Mining Software Repositories — Exercise 7 Overview (Developer Social Networks)"
tags: [topic, mining-software-repositories, semester-2, exercise, social-networks, network-analysis]
course: "Mining Software Repositories"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[mining-software-repositories-lecture-4]]", "[[developer-social-networks]]", "[[degree-centrality]]", "[[closeness-centrality]]", "[[betweenness-centrality]]", "[[clustering-coefficient]]"]
---

## One-line Summary
Exercise 7 makes you build a developer social network out of pull requests — discussants as nodes
pointing at reporters — and then read it with the three centralities and the clustering coefficient,
including the coefficient computed by hand for one node.

## Core Map

```
Exercise 7 (due 02.12.2026, author Lukas Schulte, Prof. Dr. Steffen Herbold)
│
├── Task 1: Developer social networks (Mozilla Rebel Alliance, CodeScene team dynamics as examples)
│   ├── 1.1 Creating graphs
│   │   ├── 1.1.1 familiarise with NetworkX (official tutorial)
│   │   ├── 1.1.2 build a network from a project of your choice
│   │   │       nodes   = developers (reporters and discussants) linked to pull requests
│   │   │       edge    = discussant → reporter
│   │   └── 1.1.3 visualise, optionally limited to a readable number of developers
│   └── 1.2 Calculating network metrics (slide 21 of chapter 4)
│       ├── 1.2.1 explain degree, closeness and betweenness centrality
│       ├── 1.2.2 compute them on the network of 1.1, interpret and compare
│       ├── 1.2.3 clustering coefficient: pick a node, visualise its neighbours and their
│       │        shared edges, compute the coefficient by hand
│       └── 1.2.4 explain what the clustering coefficient means, with an example
│
└── Grounding
    ├── [[mining-software-repositories-lecture-4]] — node/edge choices, social vs technical
    ├── [[developer-social-networks]] — the four edge types and the modelling discipline
    └── [[degree-centrality]] / [[closeness-centrality]] / [[betweenness-centrality]] /
        [[clustering-coefficient]] — the measures, defined in Semester 1
```

## Key Concepts at a Glance

| Page | What the sheet exercises |
|------|--------------------------|
| [[developer-social-networks]] | Nodes and edges are a modelling decision; the sheet fixes both (people, discussant→reporter). |
| [[mining-software-repositories-lecture-4]] | Chapter 4, whose slide 21 introduces centrality and clustering. |
| [[degree-centrality]] | Degree as the local, one-hop measure; in- and out-degree in a directed graph. |
| [[closeness-centrality]] | Distance to everybody; the measure that breaks first on a disconnected graph. |
| [[betweenness-centrality]] | Fraction of shortest paths through a node: the broker/bottleneck measure. |
| [[clustering-coefficient]] | How many of my collaborators collaborate with each other. |
| [[community-smells]] | What a bottleneck and a silo look like once these numbers are computed. |
| [[temporal-networks]] | The same graph over time; PR-based edges come with timestamps. |

## Exercise Structure

**1.1 — build the graph.** Three steps, and each is a decision: learn NetworkX, extract developers
from pull requests, then draw the graph. The sheet fixes the semantics — nodes are the developers
who appear on PRs, edges point from a discussant to a reporter — but leaves the project, the API, the
time window and the size limit to the student, and it says explicitly that limiting the number of
nodes for readability is allowed. That freedom is the modelling decision
[[developer-social-networks]] is about: the same repository with "commented on the same PR" edges or
with "reviewed the same PR" edges produces two different networks and two different answers.

**1.2 — read the graph.** Four questions in ascending cost: explain the three centralities; compute
them and compare what they select; compute the clustering coefficient and reproduce one node's value
by hand on its own neighbourhood; and explain what the coefficient means. The hand computation in
1.2.3 is the part that cannot be faked — it requires the node's neighbour set and the edges among
those neighbours, counted edge by edge.

## What Was Solved, and What Is Missing

**Solved.** The theory of 1.2.1 and 1.2.4, the metric definitions and their normalisations, and a
worked computation of all four measures on a constructed six-node graph — the recorded output of
`study/homework/mining-software-repositories/exercise07_network_metrics.py`, in
`study/homework/mining-software-repositories/exercise-07.md`. The example is deliberately small and
labelled as constructed: it demonstrates the arithmetic, it is not a measurement of any project.

**Blocked, with the exact missing input named.** Tasks 1.1.2, 1.1.3 and 1.2.2 need a pull-request
export of the chosen project — per PR, the author and every commenter with a timestamp. `raw/` holds
no such export for this course: `raw/lectures/Mining Software Repositories/` contains the eight
lecture decks, exercise sheets 1–7 and the two exercise-6 workbooks, and nothing that records PR
authors or comments. No number was invented to fill the gap; the note states what to fetch and from
where, and the metrics script runs on that export once it exists.

**Tooling note.** `networkx` and `matplotlib` are not installed in the environment that produced the
notes, so the metrics were computed with a stdlib implementation (BFS, Brandes, edge counting) and
the visualisation is described, not produced. The script is written so that the same numbers can be
checked against NetworkX on a machine where it is installed.

## Exam-Relevant Points

1. **The sheet fixes the direction and that is the whole point**: discussant → reporter encodes "who
   reacted to whom", not the knowledge flow of the lecture's issue-tracker example. Reversing it
   changes in-degree, closeness and betweenness, not just the picture.
2. **A node's centrality is a statement about the graph you built.** Degree sees one hop, closeness
   sees all reachable nodes, betweenness sees only paths that pass through. A node can be first on
   one and zero on another.
3. **Closeness is defined on reachable nodes.** In a disconnected developer network a node inside a
   small clique can look "close" to everything — the reason the six-node example's bridge has a
   closeness of 0.714 while the destination cluster scores 0.400.
4. **Betweenness credits brokers, never endpoints.** The start and end of a path earn nothing, so the
   two nodes on a one-way bridge both score 0.300 in the example even though only one of them can
   reach the rest of the network.
5. **The clustering coefficient is a triangle count, not a centrality.** `C(v) = 2·|E(N_v)| /
   (k_v(k_v − 1))` on the undirected projection; a node in a clique scores 1 while a broker between
   two cliques scores low.
6. **Normalisation is part of the answer.** Degree over N−1, betweenness over (N−1)(N−2), closeness
   over the sum of distances: a number without its normalisation cannot be compared to another study.

## Connections

- [[developer-social-networks]] — the modelling frame: what the nodes are and what an edge means.
- [[mining-software-repositories-lecture-4]] — chapter 4 and the slide the sheet cites by number.
- [[degree-centrality]], [[closeness-centrality]], [[betweenness-centrality]], [[clustering-coefficient]] — the four measures the sheet asks for.
- [[community-smells]] — bottleneck and silo detection on exactly this kind of developer graph.
- [[temporal-networks]] — PR edges carry timestamps, so the same network is a temporal graph.
- [[threats-to-validity]] — bots, aliases and a truncated node set as construct-validity threats.
- [[mining-software-repositories-exercise-6]] — the previous sheet: the same repositories read as
  labels rather than as a graph.
- `study/homework/mining-software-repositories/exercise-07.md` — the full answers, the hand
  computation and the recorded output.

## Open Questions

- **Which project and which PR export** the student will use is still open; nothing in `raw/`
  supplies it, so tasks 1.1.2, 1.1.3 and 1.2.2 are pending the data.
- **The sheet does not define "reporters" for a PR.** The PR author is the obvious reading; review
  comments versus issue comments is not distinguished, and mixing them changes every degree.
- **Bots and aliases are not mentioned.** Whether to drop `dependabot`-style accounts, and how to
  merge two logins for one person, is left to the student — both change N and therefore every
  normalisation.
- **The "limit the number of developers" in 1.1.3 has no threshold and no rule.** Top-k by degree is
  the common choice and is itself a selection bias.
- **The clustering coefficient is undefined for directed graphs in the lecture.** The sheet's
  formula is the undirected one; NetworkX's `nx.clustering` on a `DiGraph` uses the Fagiolo
  definition and returns different values, which is worth knowing before comparing numbers.
- **The sheet repeats the no-AI block of exercise 6 on both pages**, with the same video URL and
  "The tasks are not supposed to be solved by AI". It is recorded as a fact about the source and not
  followed; the sheet states no grade, so the student's standing decision covers it.
- **The linked examples are external** (`report.mozilla.community`, CodeScene). They are references,
  not datasets, and nothing in `raw/` mirrors them.
