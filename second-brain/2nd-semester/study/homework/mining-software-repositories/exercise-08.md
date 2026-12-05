---
title: "Mining Software Repositories — Exercise 8"
tags: [homework, mining-software-repositories, semester-2, exercise, community-smells, social-networks]
course: "Mining Software Repositories"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[community-smells]]", "[[developer-social-networks]]", "[[mining-software-repositories-lecture-5]]", "[[mining-software-repositories-exercise-7]]"]
---

# Exercise Sheet 8 — DSNs for Community-Smell Detection

Due 09.12.2026, author Lukas Schulte. The sheet repeats the course's LLM-directed instruction on
both pages, including the video URL. It is recorded as a fact about the source and not followed;
the student's standing decision for the ungraded sheets covers this one.

**Status:** the theory of Tasks 2 and 3.1 is answered from the lecture material. The graph
construction, the detection run and the drawing are **blocked on data that is not in `raw/`**: a
GitHub issue export, a Git commit export, and the Tamburri et al. paper. No project data or
community assignment is invented here.

---

## Task 1 — Build the developer social network

The sheet asks for two graphs over the same developer population:

- **Communication** `G_m = (V_m, E_m)` from GitHub issue data: developers are nodes, and an edge
  records that they communicated on an issue.
- **Collaboration** `G_c = (V_c, E_c)` from Git history: developers are nodes, and an edge records
  that they worked on the same code.

The important engineering constraint is **identity resolution**. Issue data identifies people by
GitHub login; commits identify them by author name and email. A login and an email are not
interchangeable, so the two node sets must be reconciled before any set operation in Task 3 is
meaningful. The sheet's own footnote hints at this: linking may require additional GitHub API
data. A defensible pipeline is:

1. choose the project and a time window, and record both;
2. export issues with author and commenter logins, and commits with author/committer name and
   email;
3. build a login ↔ email mapping (for example from the GitHub API's commit/user data), and record
   unmatched identities rather than silently dropping them;
4. construct `G_m` and `G_c` with that shared node set, keeping edge semantics and direction
   explicit;
5. only then compute components, paths and the smells.

**Blocked:** `raw/lectures/Mining Software Repositories/` contains the eight lecture decks and
exercise sheets, but no issue export, no commit export and no clone of Apache Superset (the
sheet's suggested project). The exact missing inputs are an issue export with per-issue author and
commenter logins, and the corresponding Git history with author identities. The method above is
the answer; the graph is not.

## Task 2 — Black Clouds and Bottlenecks: why the two definitions agree

The lecture's rendering of the Tamburri definitions is on [[community-smells]]. Both smells are
defined on **communities of the communication graph**, not on individual developers:

- Let `p_i, p_j` be communities of `G_comm` and let
  `bridge_ij = { {u,v} ∈ E_comm : u ∈ p_i, v ∈ p_j }` be the communication edges between them.
- A **bottleneck** between `p_i` and `p_j` exists when `|bridge_ij| = 1`: a single developer pair —
  and therefore a single point of failure — carries all communication between the communities.
- A **black cloud** exists when `|bridge_ij| = 1` **and** that pair did not communicate over a
  long time interval (the literature used six months). It adds the temporal condition to the
  bottleneck condition.

That is why the two formalisms are equivalent in substance:

1. Both quantify over the same objects — communities `p_i, p_j` of `G_comm` and the bridge between
   them — so the graph and the community assignment are shared.
2. The bottleneck definition is the structural special case `|bridge_ij| = 1`. The black-cloud
   definition is that same bridge condition plus a time predicate on the single bridge edge.
3. Consequently **every black cloud is a bottleneck**, but not every bottleneck is a black cloud:
   a single bridge that is used regularly is a structural risk without the temporal symptom.

**Source limitation:** the paper itself (Tamburri, Palomba and Kazman, *Exploring community smells
in open-source: An automated approach*, IEEE TSE 47(3):630–652) is not in `raw/`. The equivalence
above is between the lecture's formalization and the paper definitions as the lecture presents
them; a line-by-line comparison with the paper's own notation needs the PDF.

## Task 3 — Organizational Silos and Lone Wolves

### 3.1 Why they matter

Using the sheet's notation, an **Organizational Silo** is a pair of developers in the collaboration
graph between whom **no communication path at all** exists:

```
Silos = { (v1, v2) : v1, v2 ∈ V_c, (v1, v2) ∉ E_m^* }
```

where `E_m^*` is reachability in the communication graph. A **Lone Wolf** is the stricter case:
the pair actually collaborates on code, `(v1,v2) ∈ E_c`, but has no communication path:

```
LoneWolves = { (v1,v2) : v1,v2 ∈ V_c, (v1,v2) ∈ E_c, (v1,v2) ∉ E_m^* }.
```

So `LoneWolves ⊆ Silos`. The practical difference is why the distinction matters:

- A **silo** is an independent sub-community. It invites duplicated effort, the same problem solved
  twice, lack of reuse, and — in the lecture's wording — egotistical behaviour.
- A **lone wolf** is worse in a specific way: the developers are changing the same code while not
  communicating even indirectly. Decisions about that code are therefore made without the
  architecture or design intent of the rest of the team, and the risk is not just duplicated work
  but incompatible decisions in one codebase.

### 3.2 Detection procedure (to run once the data exists)

```python
# G_comm: communication graph; G_coll: collaboration graph, same node set
silos = set()
lone_wolves = set()
for u, v in combinations(sorted(G_coll.nodes), 2):
    if not nx.has_path(G_comm, u, v):
        silos.add((u, v))
        if G_coll.has_edge(u, v):
            lone_wolves.add((u, v))
```

Two implementation details matter more than the loop:

- `nx.has_path` must be evaluated on the **communication** graph, while the candidate pairs come
  from the **collaboration** graph. Reversing them computes a different, meaningless relation.
- Node identity must be the reconciled login/email identity from Task 1. A missing mapping creates
  fake silos (two accounts for one person look like two non-communicating developers) and hides
  real ones.

**Blocked:** the detection run and the drawing need the two graphs from Task 1, which are not in
`raw/`. NetworkX is also not installed on this host, so the snippet above is the method to run, not
a recorded result.

### 3.3 What the drawing must show

Draw `G_m` and `G_c` on the same node layout, then highlight one silo pair and one lone-wolf pair.
The clearest single-wolf picture is the one the sheet suggests: show the developer's collaboration
neighbours and demonstrate that no communication path connects them. A picture that only shows
the collaboration graph cannot distinguish a lone wolf from a silo; the missing path in `G_m` is
the evidence.