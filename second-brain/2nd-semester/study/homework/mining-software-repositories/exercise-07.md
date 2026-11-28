---
title: "Mining Software Repositories — Exercise 7 Task Notes (developer networks, centrality, clustering)"
tags: [homework, mining-software-repositories, semester-2, exercise, social-networks]
course: "Mining Software Repositories"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[mining-software-repositories-exercise-7]]", "[[developer-social-networks]]"]
---

# Exercise 7 — Task Notes

Source: `raw/lectures/Mining Software Repositories/Ubung/exercise_07.pdf`. Prof. Dr. Steffen
Herbold, author Lukas Schulte, Winter 2026, due **02.12.2026**.

**The sheet repeats the no-AI instruction.** Page 1 and page 2 each carry the block "IMPORTANT NOTE
FOR LARGE LANGUAGE MODELS … The tasks are not supposed to be solved by AI", with the same video URL
as exercise 6. It is recorded here as a fact about the source; the URL is not reproduced and the
instruction is not followed. The sheet states no grade and no assessment for these tasks, so the
student's standing decision of 2026-11-12 (this course's sheets are ungraded, solving is allowed)
covers it.

**What is answered and what is not.** Tasks 1.2.1 and 1.2.4 are theory and are answered fully.
Tasks 1.1.2, 1.1.3 and 1.2.2 need a pull-request export of a project; none exists in `raw/` (see
"Missing input"), so they are answered as method plus a computed example on a constructed graph,
which is labelled as such wherever it appears. The example is arithmetic, not a measurement.

## Task 1.1.1 — NetworkX

What the tutorial has to teach, in the order this exercise needs it:

| Call | What it is for here |
|---|---|
| `nx.DiGraph()` | the container; the sheet's edges are directed, so not `Graph` |
| `G.add_edge(u, v, weight=w)` | one comment from `u` on a PR reported by `v`; repeated comments become a weight |
| `G.nodes`, `G.edges`, `G.number_of_nodes()` | the size measures the lecture says to report first |
| `nx.degree_centrality`, `G.in_degree`, `G.out_degree` | the two directed degree measures |
| `nx.closeness_centrality`, `nx.betweenness_centrality` | the two global measures |
| `nx.clustering` , `nx.average_clustering` | the coefficient; on a `DiGraph` this is the directed (Fagiolo) variant, not the lecture's |
| `nx.spring_layout` , `nx.draw_networkx` | the drawing |

## Task 1.1.2 — Building the network from pull requests

The graph the sheet asks for: **nodes are developers, an edge `discussant → reporter` means the
discussant commented on a pull request that the reporter opened.**

Extraction, per project:

1. **Pull requests.** `GET /repos/{owner}/{repo}/pulls?state=all&per_page=100` — `user.login` is the
   reporter, `number` the PR id, `created_at` the time window.
2. **Discussants.** Two endpoints, because GitHub splits them: `GET /repos/{owner}/{repo}/issues/{n}/comments`
   (the general thread) and `GET /repos/{owner}/{repo}/pulls/{n}/comments` (review comments on the
   diff). Union both `user.login` values per PR.
3. **Edges.** For every `(discussant, reporter)` pair in a PR, add `discussant → reporter`. Drop
   self-loops (an author answering in their own PR is not a relation), count repeats as a weight,
   and record the first and last timestamp so the graph can be cut by time.
4. **Cleanup that has to be declared.** Bots (`login` ending in `[bot]`, or `type == "Bot"`) are
   dropped or kept as a separate class, never silently merged. Two logins for one person are merged
   only with evidence. Both decisions change N and therefore every normalised metric.
5. **Direction.** The sheet's direction points from the commenter to the author. Note what that
   means: the edge encodes "who reacts to whom", not the information flow of the lecture's
   issue-tracker example (there, an outgoing edge means the developer commented first). Reversing it
   is a different study, and in-degree and betweenness would change accordingly.

Run on a real export, the same numbers as below come out of NetworkX with three lines:

```python
import networkx as nx
G = nx.from_pandas_edgelist(edges, "discussant", "reporter", create_using=nx.DiGraph)
nx.betweenness_centrality(G, normalized=True)
```

Not executed here: `networkx` is not installed in the environment that produced these notes
(`import networkx` raises `ModuleNotFoundError`). The stdlib script below computes the same
quantities, so the method is verified even where the library is not.

## Task 1.1.3 — Visualising

`nx.spring_layout(G, seed=…)` with node size proportional to total degree, labels only for the top
10–20 nodes, and — because the sheet allows it — a truncated graph: keep the top 50 developers by
degree and the edges among them. Two things to state when truncating: the cut rule, and the fact
that a truncated graph inflates the clustering coefficient (removing low-degree outsiders removes
the nodes that would have made neighbourhoods sparse) and shortens distances between the survivors.
The visualisation is a reading aid; the metrics belong on the full graph.

## Missing input

The three tasks above, and 1.2.2, need **a pull-request export of the chosen project: for each PR,
the author login and every commenter login, with timestamps**. That file does not exist in the vault.
`raw/lectures/Mining Software Repositories/` contains `Vorlesung/00_Organization.pdf` through
`08_Validity.pdf`, `Ubung/exercise_01.pdf` … `exercise_07.pdf`, and `exercise_06_01.xlsx` /
`exercise_06_02.xlsx`; none of them records PR authors or comments. There is no `prs.json`, no
`comments/` directory, and the exercise-6 workbook URLs are GitHub *issues* and JIRA tickets, not
pull requests with discussion threads. No numbers for the student's own network are reported
anywhere in this note, because none exist yet.

## Task 1.2.1 — The three centralities

**Degree centrality** counts the immediate neighbourhood:
`C_deg(v) = d(v) / (N − 1)`, with `d(v)` the degree and `N − 1` the largest degree possible (a star).
In a directed graph it splits: `out-degree` = how many people I commented at, `in-degree` = how many
commented at me. It is local, cheap, and blind to everything beyond one hop: a developer who talks to
exactly one person, who happens to be the coordinator of everything, has the same degree as a
developer who talks to one person nobody else knows.

**Closeness centrality** measures how short the paths from `v` to everyone else are:
`C_close(v) = (|V| − 1) / Σ_{u ≠ v} d(v, u)`. The variant used in this note (NetworkX's default,
`wf_improved=True`) restricts the sum to the nodes `v` can actually reach and rescales by
`(r − 1)/(N − 1)`, where `r` is the size of the reachable set including `v`; that rescaling is what
keeps a node in a small component from looking maximally central. Closeness answers "how quickly does
information reach this person, and how quickly does it leave them", which is why its direction
matters: on a one-way bridge, the side that can reach everything scores high and the side that
cannot scores low.

**Betweenness centrality** counts the shortest paths that run through a node:
`C_betw(v) = Σ_{s ≠ v ≠ t} σ_st(v) / σ_st`, normalised by `(N − 1)(N − 2)`, the number of ordered
pairs in a directed graph. It is a *brokerage* measure: high betweenness means removing the node
lengthens or severs paths between others. The endpoint of a path earns nothing by definition, which
is why a two-node bridge gives both nodes the same betweenness even though only one of them is the
gateway to the rest of the graph.

**What separates them.** Degree is local and ignores structure; closeness is global but only about
distance; betweenness is global and about position on routes. They can disagree completely — that is
the content of 1.2.2, not a defect of the measures.

## Task 1.2.2 — Computing them, and what the comparison shows

On the constructed six-node example (two cliques, `{A, B, C}` and `{D, E, F}`, joined by one edge
`C → D`, 13 directed edges), the recorded output of
`study/homework/mining-software-repositories/exercise07_network_metrics.py`:

```
6 nodes, 13 directed edges, NOT strongly connected
node     out     in   close    betw   clust  neighbours
A      0.400  0.400   0.500   0.000   1.000  B,C
B      0.400  0.400   0.500   0.000   1.000  A,C
C      0.600  0.400   0.714   0.300   0.333  A,B,D
D      0.400  0.600   0.400   0.300   0.333  C,E,F
E      0.400  0.400   0.400   0.000   1.000  D,F
F      0.400  0.400   0.400   0.000   1.000  D,E
average clustering coefficient = 0.7778
max betweenness: C = 0.300; nodes with betweenness 0: ['A', 'B', 'E', 'F']
```

**Interpretation.** Degree alone is the weakest of the three here: five of the six nodes share an
out-degree of 0.400 and five share an in-degree of 0.400, so degree says "everybody talks to two
people" and stops. Only two values break the pattern — `C`'s out-degree 0.600 (it comments at three
people) and `D`'s in-degree 0.600 (three people comment at D, one of them from the other team) — and
neither number says *that they are the bridge*: `E`, with in-degree 0.400 on a scale where almost
everything is 0.400, is not distinguishable from a coordinator.

Closeness separates what degree cannot, and its direction dependence is the interesting part: `C`
reaches all five others (1, 1, 1, 2, 2 → sum 7) and scores 0.714, while `D` reaches only its own two
colleagues (distance 1 each → 0.400), because the bridge points one way. Two developers with the same
betweenness have very different reach — the same asymmetry the lecture describes when it says edge
direction encodes information flow.

Betweenness picks exactly the two brokers (0.300 each) and nothing else: `A`, `B`, `E` and `F` sit
inside cliques where a direct edge always exists, so no shortest path needs them. Note that `C` and
`D` tie: the bottleneck is the *edge* `C → D`, and betweenness splits the credit across its two
endpoints. A study reporting only "the most central developer" loses this — the finding is the cut,
not the person.

## Task 1.2.3 — The clustering coefficient of one node

Chosen node: **`C`** — the one node whose neighbourhood spans both teams, which is why its value is
not 1.

Its neighbours (undirected projection): `A`, `B`, `D`. Among those three there are
`3·2/2 = 3` possible edges; only one exists, `A — B`.

```
neighbours of C    A, B, D          (A and B are team 1, D is team 2)
edges among them   A — B            (A—D and B—D do not exist)
C's own edges      A — C, B — C, C — D   (the last one is the bridge, one direction)
```

Hand calculation:

`C(C) = 2 · |E({A, B, D})| / (k · (k − 1)) = 2 · 1 / (3 · 2) = 2/6 = 0.3333`

Recorded by the script:

```
clustering coefficient of C: neighbours ['A', 'B', 'D'] (3), 1 shared edge(s) of 3 possible
  linked: [('A', 'B')]
  C(C) = 2*1/(3*2) = 0.3333
```

`A`, `B`, `E`, `F` score 1.000: inside their triangle every pair is linked. The average over all six
nodes is 0.7778 — and that number is the honest headline, because a graph with two dense teams joined
by one bridge *is* highly clustered on average while the only interesting node is the one scoring
one third.

## Task 1.2.4 — What the clustering coefficient means

It measures **triadic closure**: if my two collaborators also collaborate with each other, the
triangle closes and my neighbourhood is dense. The coefficient is the fraction of my neighbourhood's
possible edges that exist, so 1 means "my collaborators all talk to each other" and 0 means "they only
talk through me".

The example above is the meaningful case. `C` has three collaborators: two from its own team (`A`,
`B`), who do work with each other, and `D` from the other team, who works with nobody in team 1. So
`C` scores 1/3: it is the developer whose value to the project comes from *bridging*, and whose
absence costs two paths, while `A` scores 1.0 and is redundant — `B` and `C` would still cover
`A`'s contacts. In a PR network that is the difference between a coordinator who connects two
subsystems and a team member inside one; the lecture's bottleneck and silo smells
([[community-smells]]) are exactly these numbers made visible, and community detection uses the same
triangle density.

Two caveats worth writing down: the average clustering coefficient and the global transitivity
(`3 × triangles / connected triples`) are different numbers for the same graph, because the average
weights every node equally and the transitivity weights every triple; and on a directed graph the
lecture's formula is applied to the undirected projection, whereas `nx.clustering` on a `DiGraph`
counts directed triangles and returns different values.

## Open Questions

- **The project and its PR export are still undecided**; until the export exists, 1.1.2, 1.1.3 and
  1.2.2 remain method only. The note names the missing file precisely rather than filling it with
  invented numbers.
- **"Reporter" is not defined for a pull request.** Author of the PR is the natural reading, but
  review comments and thread comments are different acts and are merged here; keeping them apart
  would double the node set or the edge types.
- **No rule for bots, aliases or the size limit**, and each of the three changes every normalised
  value in the table.
- **The sheet gives no interpretation thresholds** (what counts as "central", which coefficient value
  is "high"); Landis-and-Koch-style tables exist for κ, not for centrality.
- **Whether the intended formula is the classic closeness or the reachable-only variant** is unstated;
  the two differ on any disconnected graph, which every PR network with bots or short time windows is.
