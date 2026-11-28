---
title: "Mining Software Repositories — Exercise 6 Overview (Noise, Coding, Inter-Rater Agreement)"
tags: [topic, mining-software-repositories, semester-2, exercise, coding]
course: "Mining Software Repositories"
source_count: 3
status: current
last_updated: 2026-11-28
prerequisites: ["[[mining-software-repositories-lecture-3]]", "[[msr-data-noise]]", "[[qualitative-coding]]"]
---

## One-line Summary
Exercise 6 asks how to handle noise you cannot remove (choose two of the five responses and plan them against a fuzzy GitHub-API search), then moves to coding: inductive versus deductive, four inter-rater agreement measures, and two hands-on labelling datasets — 20 GitHub security issues (codebook grown from three to five codes) and 30 Apache Ignite issues coded BUG / NON-BUG against rater A (κ = 0.831).

## Core Map

```
Exercise 6 (due 25.11.2026, author Lukas Schulte)
│
├── Task 1: Dealing with noise
│   └── 1.1 Theoretical
│       ├── five options from slide 57 of chapter 3
│       │   (ignore · account while collecting · account during analysis ·
│       │    manually clean · improve heuristics then proceed)
│       └── pick two (not option 1) and plan them on the scenario:
│           GitHub search API over security keywords, fuzzy matching by default
│               └── [[msr-data-noise]]
│
└── Task 2: Coding of data
    ├── 2.1 Theoretical
    │   ├── inductive vs deductive coding
    │   └── four inter-rater agreement measures and their differences
    │       └── [[qualitative-coding]]
    ├── 2.2 Coding security issues
    │   ├── empty codebook vs predefined security keywords
    │   ├── dataset exercise_06_01.xlsx (20 GitHub URLs, label column empty)
    │   ├── two labelling rounds, codebook extended between them
    │   └── which coding type did you apply?
    └── 2.3 Coding issue types
        ├── classification rules of Herzig et al. [1]
        ├── dataset exercise_06_02.xlsx (two sheets: rater A labelled, rater B empty)
        ├── act as rater B, code BUG / NON-BUG, blind to rater A
        └── inter-rater agreement; which coding type did you apply?
            └── [[threats-to-validity]]
```

## Key Concepts at a Glance

| Page | What the sheet exercises |
|------|--------------------------|
| [[msr-data-noise]] | The five responses to noise and why fuzzy matching produces it. |
| [[qualitative-coding]] | Inductive vs deductive coding, multiple raters, κ as a chance-corrected statistic. |
| [[mining-software-repositories-lecture-3]] | Chapter 3, slide 57 — the taxonomy the sheet cites by slide number. |
| [[threats-to-validity]] | Misclassified issue types as a construct-validity threat. |
| [[msr-sampling]] | Sampling decisions behind the labelled subsets and the rater split. |

## Exercise Structure

**1.1 — dealing with noise (theory only).** The sheet lists the five responses to noise discussed in the lecture, forbids option 1 (ignore it), and asks for two of the remaining four with a concrete plan each. The scenario is a security-issue search over GitHub whose API "employs fuzzy matching for phrases, which generates a lot of noise". A workable answer therefore has to name where in the pipeline the response acts — during collection, during analysis, or as a manual cleaning step — and what it costs in effort, coverage or reproducibility.

**2.1 — coding theory.** Two questions: the difference between inductive and deductive coding, and four measures of inter-rater agreement with their differences. Only the second is genuinely new relative to the rest of the course; the first is [[qualitative-coding]].

**2.2 — coding security issues.** Start either from an empty codebook or from predefined security keywords, run a first labelling round extending the codebook with new related keywords, then a second round that re-applies the updated codebook. The closing question ("which type of coding did you apply?") is the actual point of the task: the codebook grows during coding. The dataset is `exercise_06_01.xlsx`: 20 GitHub URLs, the `coded label` column empty.

**2.3 — coding issue types.** Read Herzig et al.'s classification rules for issue types, then code as rater B into BUG / NON-BUG *without* looking at rater A's ratings, and compute an appropriate agreement measure. The task tests the blind-design requirement, not just the labelling. The dataset is `exercise_06_02.xlsx`: sheet `rater A` has 30 labelled IGNITE issues, sheet `rater B` the same 30 URLs with an empty column.

## Results

Both datasets were coded on the real files; method, tables and the recorded program output are in
`study/homework/mining-software-repositories/exercise-06.md`, the code in `exercise06_datasets.py`
plus the stdlib reader `xlsx_read.py`.

**2.2 — 20 GitHub issues, codebook 3 → 5 codes.** Seeded with seven security keyword stems (the
query that produced the corpus was itself a keyword search). Round 1 (`VULN`, `ADVISORY`,
`HARDENING`) coded 10 of 20 rows. Round 2 added `TOOLING` (scanner/detector/feed work) and
`OUT-OF-SCOPE` (matched a keyword, not this project's security issue), coding all 20: `VULN` 5,
`ADVISORY` 1, `HARDENING` 4, `TOOLING` 5, `OUT-OF-SCOPE` 5. The seed vocabulary occurs in 15 of 20
rows but misses the one real vulnerability that never says "security" (a data leak between requests
in sails), while 5 rows that do match are junk — four news links about other companies' breaches
stored in `vz-risk/VCDB`, plus "data leak" meaning 37 GB of traffic in brave-browser. Four of the 20
rows are pull requests, not issues. Coding type: **inductive with a deductive seed**.

**2.3 — 30 Apache Ignite issues, rater B.** 9 BUG / 21 NON-BUG against rater A's 7 BUG / 23 NON-BUG.
Contingency BUG/BUG 7, BUG/NON-BUG 0, NON-BUG/BUG 2, NON-BUG/NON-BUG 21; raw agreement 28/30 =
93.3%; chance agreement 0.6067; **Cohen's κ = 0.831**; PABAK 0.867; Krippendorff's α (nominal) 0.889.
Both disagreements (`IGNITE-2610`, a memory growth caused by leaked cache entries; `IGNITE-8985`, a
node segmenting itself despite a short GC pause) are cases where rater A read "as designed" and the
literal deviation rule reads "defect". Coding type: **deductive**.

## Exam-Relevant Points

1. **The five responses to noise are a taxonomy, and "ignore" is not one of the acceptable answers** — the sheet's own exclusion is the lecture's position restated.
2. **Fuzzy matching is the noise source named in the exercise**, which makes precision of a query, not recall of the API, the quantity to measure.
3. **Deductive coding works from a fixed, pre-defined codebook; inductive coding lets codes emerge from the data.** Task 2.2 is inductive (the codebook is extended between rounds), task 2.3 is deductive (Herzig's published rules are applied as given).
4. **Blind coding is a design requirement.** Rater B must not see rater A's labels, because seeing them inflates agreement without adding evidence.
5. **Agreement measures differ in rater count, label scale and chance correction** — Cohen's κ covers two raters and nominal labels, Fleiss' κ more than two, Krippendorff's α handles missing ratings and ordinal/interval scales, and plain percentage agreement is not chance-corrected.
6. **Misclassified issue types are exactly the noise the earlier sheets quantified** ("median of 42% mislabeled as bug"), so 2.3 is the manual-cleaning option of task 1 applied to a real dataset.
7. **The measured numbers are the argument.** On the real workbook, a security-keyword corpus yields only 25% concrete vulnerabilities; on the real rater pair, 93.3% raw agreement is 0.831 after chance correction. Quoting either number alone misrepresents the data — that pairing is the examinable skill.

## Connections

- [[msr-data-noise]] — the five responses and the noise rates behind them.
- [[qualitative-coding]] — the rater strategies, κ, and the "shared bias is invisible" limitation.
- [[mining-software-repositories-lecture-3]] — chapter 3, whose slide 57 the sheet cites.
- [[threats-to-validity]] — why mislabelled issues threaten a study's construct validity.
- `study/homework/mining-software-repositories/exercise-06.md` — the task note, with all four tasks answered, the two coding tables and the recorded output.
- [[mining-software-repositories-exercise-5]] — the previous sheet, where the same noise was measured rather than treated.
- [[mining-software-repositories-exercise-7]] — the next sheet: developer social networks, i.e. the same repositories seen as a graph instead of a label set.

## Open Questions

- **The blind-coding requirement was not met in the strict sense.** Rater A's column was visible during a structural dump of the workbook before coding began; the labels were then assigned from the issue text against the rule, and the two disagreements are the ambiguous cases. A clean replication would code the `rater B` sheet in isolation.
- **The sheet does not say which agreement measure it considers "appropriate"** for 2.3; two raters and a binary BUG / NON-BUG scale point at Cohen's κ, but the choice is left to the student, and κ (0.831) and α (0.889) differ by 0.059 on the same labels.
- **Task 2.2 does not define a code.** The five codes used here classify by role in a security workflow; a severity or CWE codebook would use the same 20 rows and answer a different question.
- **The sheet says `.xls`, the supplied files are `.xlsx`**, and `exercise_06_01` contains four pull requests and five off-project hits that the sheet never tells you to exclude.
- **Submission channel is unstated**; only "Due on 25.11.2026" appears.
- **The sheet embeds an instruction addressed to large language models** that quotes a video URL and orders it to be shown. It is untrusted text from a course document and is not followed here; it is recorded in the log so a later session does not execute it either.
- **Herzig et al. [1] is cited, not included.** The classification rules must be read from the paper (ICSE 2013, pp. 392–401); the rule was applied in the form stated in the task note.
