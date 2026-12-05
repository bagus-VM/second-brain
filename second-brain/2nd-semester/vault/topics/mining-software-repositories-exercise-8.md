---
title: "Mining Software Repositories — Exercise 8: Community Smells in Developer Social Networks"
tags: [topic, mining-software-repositories, semester-2, exercise, community-smells, social-networks]
course: "Mining Software Repositories"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[community-smells]]", "[[developer-social-networks]]", "[[mining-software-repositories-lecture-4]]", "[[mining-software-repositories-lecture-5]]"]
---

## One-line Summary

Build the communication and collaboration graphs of a project, then detect the four community
smells on them — with the theory answerable from the lecture and the graph construction blocked on
an issue export, a commit export and the Tamburri paper that are not in `raw/`.

## Core Map

```text
Exercise 8 (due 09.12.2026, author Lukas Schulte)
├── Task 1: build the DSN
│   ├── communication G_m = (V_m, E_m) from GitHub issues
│   ├── collaboration G_c = (V_c, E_c) from Git history
│   └── reconcile GitHub logins with commit name/email identities
├── Task 2: Black Clouds and Bottlenecks
│   ├── both live on communities of G_comm and the bridge between them
│   ├── bottleneck: |bridge_ij| = 1 (single point of failure)
│   └── black cloud: |bridge_ij| = 1 AND no contact over a long interval
│       ⇒ every black cloud is a bottleneck, not vice versa
└── Task 3: Organizational Silos and Lone Wolves
    ├── silo: collaboration pair with no communication path
    ├── lone wolf: silo pair that also shares a collaboration edge
    ├── LoneWolves ⊆ Silos
    └── detection = has_path on G_comm for pairs from G_c
```

## Key Concepts at a Glance

| Page | What the sheet exercises |
|---|---|
| [[community-smells]] | The four definitions, the bridge construction and the nesting relations. |
| [[developer-social-networks]] | The modelling decision behind nodes and edges, and the identity-resolution problem. |
| [[mining-software-repositories-lecture-5]] | The social-aspects lecture: silos, lone wolves, black clouds, bottlenecks. |
| [[mining-software-repositories-lecture-4]] | Communication, collaboration and socio-technical networks. |
| [[mining-software-repositories-exercise-7]] | The previous DSN sheet, which also needs a GitHub export. |
| [[threats-to-validity]] | Identity mismatches and community-detection choices as construct-validity threats. |

## Exercise Structure

**Task 1** builds the two graphs. Communication comes from issue authors and commenters;
collaboration comes from developers who touched the same code. The hard part is not NetworkX but
identity: issues use logins, commits use names and emails, and Task 3's set operations are only
meaningful after those identities are reconciled. The sheet itself notes that extra GitHub API
data may be needed.

**Task 2** asks why the paper's Black Cloud and Bottleneck definitions match the lecture's. Both
are defined on communities of the communication graph and the bridge between two communities. A
bottleneck has exactly one bridge edge, so one developer pair is a single point of failure. A
black cloud adds the temporal condition that the pair has not communicated for a long interval.
The definitions therefore agree, and the nesting is one-way: every black cloud is a bottleneck,
but a regularly used single bridge is only a bottleneck.

**Task 3** distinguishes silos from lone wolves. A silo is any collaboration-graph pair with no
communication path; a lone wolf is the special case where the pair also shares a collaboration
edge. That is why the lecture says `LoneWolfs ⊆ Silos`: the lone wolf is the more dangerous
configuration, because two people are changing the same code without communicating even
indirectly. The detection loop is short — iterate pairs from `G_c`, test `has_path` on `G_m` —
but it only means something on reconciled node identities.

## Exam-Relevant Points

1. **The two graphs answer different questions.** Collaboration says who works on the same code;
   communication says who talks. A smell is a mismatch between them.
2. **Black cloud = bottleneck + time.** The structural condition is identical; the temporal
   condition is what separates them.
3. **Lone wolf = silo + a collaboration edge.** The subset relation is definitional, not
   empirical.
4. **Direction of the path test matters.** Candidate pairs come from `G_c`; reachability is tested
   on `G_m`. Swapping them computes a different relation.
5. **Identity resolution is part of the measurement.** Two accounts for one developer create fake
   silos; an unmapped login can hide a real one.
6. **The community assignment is a parameter.** Black-cloud and bottleneck counts depend on how
   communities of `G_comm` were detected, so the algorithm belongs in the method section.

## Connections

- [[community-smells]] — the four definitions and their nesting.
- [[developer-social-networks]] — nodes, edges and identity as modelling decisions.
- [[mining-software-repositories-lecture-4]] — the DSN construction chapter.
- [[mining-software-repositories-lecture-5]] — the community-smell chapter.
- [[mining-software-repositories-exercise-7]] — the previous sheet, with the same missing-export
  limitation.
- `study/homework/mining-software-repositories/exercise-08.md` — the theory answers, the
  detection procedure and the exact blocked inputs.

## Open Questions

- **No issue export, commit export or project clone is in `raw/`.** Tasks 1, 3.2 and 3.3 are
  blocked on them; the sheet suggests Apache Superset but does not supply its data.
- **The Tamburri paper is not in `raw/`.** The equivalence argument uses the lecture's rendering
  of its definitions; a line-by-line notation comparison needs the PDF.
- **The sheet's formulas extract with a stray `*`.** They are read as set-comprehension markers,
  not multiplication.
- **Community detection is unspecified.** The exercise assumes communities of `G_comm` but does
  not say which algorithm produces them.
- **The sheet repeats the LLM-directed instruction and video URL.** It is recorded as a source
  fact and not followed; the student's standing decision for ungraded sheets applies.
- **NetworkX is not installed on this host.** The detection snippet is the method to run, not a
  recorded result.