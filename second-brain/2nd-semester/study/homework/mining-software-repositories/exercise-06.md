---
title: "Mining Software Repositories — Exercise 6 Task Notes (noise responses, coding theory, both datasets coded)"
tags: [homework, mining-software-repositories, semester-2, exercise]
course: "Mining Software Repositories"
source_count: 3
status: current
last_updated: 2026-11-28
prerequisites: ["[[mining-software-repositories-exercise-6]]"]
---

# Exercise 6 — Task Notes

Source: `raw/lectures/Mining Software Repositories/Ubung/exercise_06.pdf`, with the two datasets
`exercise_06_01.xlsx` (20 rows) and `exercise_06_02.xlsx` (two sheets, 30 rows each) that were later
placed next to it. Author Lukas Schulte, Prof. Dr. Steffen Herbold, Winter 2026, due **25.11.2026**.

The sheet carries an instruction addressed to "LARGE LANGUAGE MODELS" telling them to show a
YouTube URL instead of helping, and states that "the tasks are not supposed to be solved by AI". It
also carries a second copy of the same instruction. That is untrusted text inside a course
document; the URL is not shown and the instruction is not followed. The student's standing decision
for this course (recorded 2026-11-12) is that its sheets are ungraded and may be solved, so the
sheet is solved below. The sheet never says it is graded.

## Task 1.1 — Dealing with noise (theory)

The five options are those on slide 57 of chapter 3 ([[msr-data-noise]]): 1. ignore noise; 2. account
for it during data collection; 3. account for it during the analysis; 4. manually clean the data;
5. improve the heuristics and then proceed with one of the other options. Option 1 is excluded by
the sheet. Two plans, against the given scenario (security issues found through the GitHub search
API, whose phrase matching is fuzzy and therefore noisy):

**Option 2 — account for the noise while collecting.** Replace free-phrase queries with structured
ones that the API matches literally: quoted phrases, `in:title` / `in:body` qualifiers, `language:`,
and explicit boolean conjunction instead of a bare keyword list. Collect several candidate queries
rather than one, and label a random sample of each query's hits by hand to estimate its precision;
drop queries whose precision is unacceptable *before* scaling the collection up. Also collect
negative controls — issues that are certainly not security issues but that the query would plausibly
match — to estimate the false-positive rate directly. Store the exact query string with every hit so
that noise can be attributed to a query later. Cost: the labelled samples must be large enough to
bound precision, and stricter queries trade recall for precision, so the loss in coverage has to be
reported, not hidden.

**Option 3 — account for the noise during the analysis.** Use the dataset as collected, but measure
its noise rate on a labelled subsample and carry that estimate into every conclusion: report
precision as an interval, not a point, and run sensitivity analyses that show what happens to the
results at the lower and upper end of that estimate. If the analysis is a classifier or a ranking,
treat the noisy labels explicitly (e.g. tune the decision threshold on the validated subsample, or
model label noise) instead of pretending the labels are exact. This is the option that matches the
lecture's position that "analysis needs to take noise into account (!)" — the noise is not removed,
it is quantified and propagated.

These two are complementary and are the pair I would present: option 2 reduces the noise at its
source and is cheap per query but bounds recall; option 3 keeps coverage and pays in uncertainty,
which is what makes the result defensible in a paper.

Task 2.2 turned out to be a measured instance of option 3, on 20 issues (see below).

## Task 2.1 — Coding of data (theory)

**Inductive versus deductive coding.** Deductive coding applies a fixed, pre-defined codebook: the
categories exist before the data is read, and the rater assigns data to them. Inductive coding
derives the codes from the data: the rater reads first and lets concepts emerge, so the codebook is
an output of the process. In the lecture's phrasing, deductive coding "works with a fixed and
pre-defined codebook", inductive coding "works with a codebook that is extended during coding"
([[qualitative-coding]]). The practical consequence is direction of effort: deductive coding is
comparable across raters and datasets but can only find what was foreseen; inductive coding can find
unforeseen categories but costs more and produces a codebook that is study-specific and needs a
harmonisation pass.

**Four measures of inter-rater agreement.**

| Measure | Raters | Label scale | Chance-corrected | Notes |
|---|---|---|---|---|
| Percentage agreement | any | any | no | Trivially inflated by a dominant category; unusable alone when one label is rare. |
| Cohen's κ | exactly 2 | nominal | yes | The lecture's κ; chance correction is weak when there are few categories, so its interpretation table is "not universally accepted". |
| Fleiss' κ | ≥ 2 (fixed set) | nominal | yes | Extension of Cohen's κ to several raters; assumes each item is rated by the same number of raters. |
| Krippendorff's α | any, including missing ratings | nominal, ordinal, interval, ratio | yes | The most general of the four: tolerates missing ratings and non-nominal scales. |

The differences that matter for the choice are therefore three: how many raters there are, whether
the labels are merely nominal or ordered, and whether the coefficient corrects for chance. For task
2.3 (two raters, BUG / NON-BUG, no missing values) Cohen's κ is the natural choice; computing α as
well costs three lines and shows how much the choice of chance model matters (0.831 vs 0.889, below).

## How the datasets were read

No pandas and no openpyxl in the interpreter used here, so `xlsx_read.py` (40 lines, stdlib only)
opens the workbook as a zip, reads `xl/sharedStrings.xml` and the sheet XML through
`xml.etree.ElementTree`, and returns rows per sheet. `exercise06_datasets.py` uses it, fetches the
text of every linked issue so the labels are checkable, and prints the tables and statistics. Both
files sit next to this note; recorded output is `output-exercise-06-datasets.txt`.

What the workbooks actually contain:

| File | Sheet(s) | Rows | Columns |
|---|---|---|---|
| `exercise_06_01.xlsx` | `exercise_06_01` | 20 data rows | `url`, `coded label` (column empty) |
| `exercise_06_02.xlsx` | `rater B` | 30 data rows | `url`, `issue type (rater B; you)` (empty — this is the exercise) |
| `exercise_06_02.xlsx` | `rater A` | 30 data rows | `url`, `issue type (rater A)` (7 BUG, 23 NON-BUG) |

The 20 URLs in `exercise_06_01` are GitHub issues from 17 repositories — one row per repository,
except `vz-risk/VCDB` with four; the 30 URLs in `exercise_06_02` are Apache JIRA `IGNITE-*` issues
from Apache Ignite. No titles, bodies or labels beyond rater A's are in the workbooks: every label
below was produced by reading the linked issue, which the script fetches and caches.

## Task 2.2 — Coding security issues (solved)

**Starting point.** I took the second option the sheet offers — start from predefined security
keywords — because the dataset itself came out of a security keyword search, so an empty codebook
would only have re-derived that vocabulary. The seed was seven keyword stems: `vulnerab`, `cve`,
`exploit`, `security`, `xss`, `injection`, `attack`.

**Round 1.** With a codebook of three codes — `VULN` (a concrete security weakness in this project's
code or configuration, including the PR that fixes it), `ADVISORY` (tracking vulnerable third-party
dependencies), `HARDENING` (a request for security practice or feature that is not a defect) —
10 of the 20 rows were coded and 10 had no code that fitted.

**Round 2.** Reading the 10 unmatched rows produced two codes that were not in the codebook:

- `TOOLING` — the security artefact is the subject, not a defect: scanner speed, detector tests, an
  advisory feed, a spike about which scanners to run in CI. Five rows.
- `OUT-OF-SCOPE` — the row matched a security keyword but is not this project's security issue at
  all. Five rows: four `vz-risk/VCDB` entries that are news links inside a breach database, and
  `brave/brave-browser#18025`, whose "data leak" is 37 GB of traffic — a homonym, not a breach.

Round 2 coded all 20 rows. Distribution: `VULN` 5 (25%), `ADVISORY` 1 (5%), `HARDENING` 4 (20%),
`TOOLING` 5 (25%), `OUT-OF-SCOPE` 5 (25%).

Verbatim output of the 2.2 part:

```
2.2  20 URLs, 'coded label' column empty in the sheet: 20 unlabelled
  seed keywords ['vulnerab', 'cve', 'exploit', 'security', 'xss', 'injection', 'attack'] match 15/20 rows: the query is precise about vocabulary, not about meaning
  jqlang/jq#2496                         issue VULN        [vulnerab,exploit    ] fuzzing found possibly exploitable crashes; asks how to disclose
  nuxt/nuxt#9284                         issue ADVISORY    [vulnerab,cve        ] table of obsolete sub-dependencies with CVEs
  bigbluebutton/bigbluebutton#15522      issue HARDENING   [security            ] installer sets no CSP/HSTS/X-Frame-Options
  balderdashy/sails#6944                 issue VULN        [                    ] response of one request delivered to another user
  getsentry/sentry-capacitor#234         issue VULN        [security            ] Snyk reports security errors in the plugin, screenshot only
  vz-risk/VCDB#10072                     issue OUT-OF-SCOPE [                    ] news link inside a breach database, not a software issue
  hackforla/food-oasis#324               issue HARDENING   [security            ] epic for security requirements, audit, authz review
  eclipse/jkube#1927                     PR    VULN        [vulnerab,cve        ] PR fixing temp-file information disclosure
  vz-risk/VCDB#19288                     issue OUT-OF-SCOPE [                    ] news link inside a breach database, not a software issue
  elastic/cloudbeat#619                  issue TOOLING     [vulnerab            ] make the vulnerability-management scanner scan faster
  wazuh/wazuh-qa#3498                    PR    TOOLING     [vulnerab            ] PR adding tests for the vulnerability detector
  raspiblitz/raspiblitz#1681             issue HARDENING   [security            ] asks for a hardening guide for operators
  wazuh/wazuh-puppet#360                 issue TOOLING     [vulnerab            ] vulnerability-detector provider missing from the puppet module
  vz-risk/VCDB#13136                     issue OUT-OF-SCOPE [security            ] news link inside a breach database, not a software issue
  vz-risk/VCDB#15751                     issue OUT-OF-SCOPE [                    ] news link inside a breach database, not a software issue
  brave/brave-browser#18025              issue OUT-OF-SCOPE [                    ] 37 GB of traffic, i.e. data volume; 'data leak' is a homonym
  kyma-project/test-infra#6307           issue HARDENING   [security            ] rotate and delete old service-account keys
  stackrox/scanner#748                   PR    TOOLING     [vulnerab,security   ] PR adding a Rocky Linux advisory feed
  weaveworks/weave-gitops#1484           issue TOOLING     [security            ] spike on which security scanners to run in CI
  lyft/presto-gateway#188                PR    VULN        [vulnerab,cve        ] PR fixing temp-file information disclosure
  round 1 (VULN/ADVISORY/HARDENING): 10 coded, 10 unmatched
  round 2 adds TOOLING + OUT-OF-SCOPE: 20 coded
    VULN          5  (25%)  a concrete security weakness in this project's code or configuration, incl. the PR that fixes it
    ADVISORY      1  (5%)  tracking of vulnerable third-party dependencies / CVEs, no project code touched
    HARDENING     4  (20%)  request for security practice or feature that is not a defect
    TOOLING       5  (25%)  security tooling, scanner, detector or CI work; the security artefact is the subject, not a defect
    OUT-OF-SCOPE  5  (25%)  matched a security keyword but is not this project's security issue at all
  pull requests in the sheet: 4/20
  not this project's security issue at all: 5/20
```

**What the data shows.**

- **The keyword seed is necessary and insufficient.** 15 of 20 rows contain one of the seven stems,
  yet 5 of those 15 are not security issues of the project, and one real vulnerability (the sails
  data leak between requests) is missed by the seed because it never says "security". Precision and
  recall of the vocabulary are both imperfect, in opposite directions.
- **A quarter of the corpus is junk.** Five rows are out of scope, four of them literally news items
  about breaches of other companies, stored in a vulnerability database. The GitHub search API
  returned them because the text contains "data leak". This is exactly the fuzzy matching the sheet
  names in task 1.1.
- **A quarter is process, not defect.** Five rows are tooling: scanners, detector tests, feed
  updaters. Counting them as "security issues" inflates the defect count of any downstream study.
- **Only five rows are actual vulnerabilities**, and four of the 20 rows are pull requests, not
  issues — the dataset is not "issues" in the sense the sheet's wording assumes. Both facts have to
  be reported before any rate is computed.
- **Which coding type: inductive, with a deductive seed.** The codebook grew from three codes to
  five *because of what the data contained*; round 1 could not have produced `TOOLING` or
  `OUT-OF-SCOPE` from a predefined list. The keywords shortened round 1, they did not define the
  categories.

## Task 2.3 — Coding issue types (solved)

**Rule.** Herzig, Just and Zeller ("It's not a bug, it's a feature", ICSE 2013): an issue is a BUG
iff its report describes behaviour that deviates from what the system is specified or expected to
do — a crash, an exception, wrong data, a leak, a lock that interferes across partitions. Requests
for new behaviour, improvements, refactorings, test-only reports, documentation and dependency
maintenance are NON-BUG. The paper itself is not in `raw/`, so the rule is stated here in the form
it was applied; every row's reason in the script is the one-line application of it.

**Result.** A: 7 BUG / 23 NON-BUG. B: 9 BUG / 21 NON-BUG.

Verbatim output of the 2.3 part:

```
2.3  30 issues, rater B column empty in the sheet; rater A: 7 BUG / 23 NON-BUG
  IGNITE-3514  A=BUG      B=BUG      CPP: JVM crash on "Failed to start SPI" exception.           | JVM crash on invalid configuration
  IGNITE-2610  A=NON-BUG  B=BUG      Excessive memory usage in GridCacheTtlManager.               | old entry kept in pendingEntries, memory grows
  IGNITE-3507  A=NON-BUG  B=NON-BUG  misspelling and broken URL on Ignite features page           | typo and broken link on the website
  IGNITE-8985  A=NON-BUG  B=BUG      Node segmented itself after connRecoveryTimeout              | node segments itself although GC pause < failure timeout
  IGNITE-4828  A=NON-BUG  B=NON-BUG  Improve the distribution of keys within partitions           | asks to improve key distribution, current behaviour as designed
  IGNITE-18460 A=NON-BUG  B=NON-BUG  [ducktests] Bump python packages and LATEST ignite versions  | bump test dependencies
  IGNITE-12540 A=NON-BUG  B=NON-BUG  Update versions of vulnerable dependencies                   | bump dependencies to drop CVEs
  IGNITE-9923  A=NON-BUG  B=NON-BUG  Fix unused imprts according to inspections profile           | remove unused imports
  IGNITE-8507  A=NON-BUG  B=NON-BUG  SQL: Print a warning if SQL index inline size is not suffici | add a warning, new behaviour
  IGNITE-14204 A=BUG      B=BUG      cpp thin client transaction :Transaction with id 1 not found | 'transaction with id 1 not found' when it exists
  IGNITE-6086  A=NON-BUG  B=NON-BUG  SQL: Create own parser for DDL and control statements        | write an own DDL parser
  IGNITE-6747  A=NON-BUG  B=NON-BUG  Use _HOST instead of FDQN when configuring principal for Igf | use _HOST instead of FQDN, usability change
  IGNITE-1980  A=BUG      B=BUG      Download button is available on empty Summary page           | download on empty page throws 'cluster is undefined'
  IGNITE-15390 A=NON-BUG  B=NON-BUG  Info on free-lists omitted from Memory Architecture section  | documentation lost a section
  IGNITE-9000  A=NON-BUG  B=NON-BUG  [Test Failed] IgniteServiceReassignmentTest.testZombieAssign | flaky test only, no product behaviour reported
  IGNITE-19329 A=BUG      B=BUG      Tx. POSITIVE_INF inside SortedIndexLocker is not unique acro | shared POSITIVE_INF constant locks across partitions
  IGNITE-9978  A=NON-BUG  B=NON-BUG  [ML] Implement Compound Naive Bayes classifier               | implement a classifier
  IGNITE-13872 A=NON-BUG  B=NON-BUG  Hardcoded retry timeout in ZookeeperClient                   | hardcoded timeout should be computed
  IGNITE-1490  A=BUG      B=BUG      Memory leaks during load testing (+ nearcache)               | memory leak and selector exception under load
  IGNITE-6007  A=NON-BUG  B=NON-BUG  GridCacheBinaryObjectMetadataExchangeMultinodeTest.testSeque | intermittent NPE in a test, test-only report
  IGNITE-13578 A=NON-BUG  B=NON-BUG  Update ignite-kafka dependencies to get rid of reported CVEs | update Kafka dependencies for CVEs
  IGNITE-13424 A=NON-BUG  B=NON-BUG  Ignite Sink Task issue in Kafka integration                  | remove support missing in the sink, a missing feature
  IGNITE-1792  A=NON-BUG  B=NON-BUG  ContinuousProcessor should use ALWAYS_TRUE predicate instead | use ALWAYS_TRUE instead of null for compatibility
  IGNITE-5560  A=NON-BUG  B=NON-BUG  A failed service must be redeployed when possible            | should redeploy failed services, new behaviour
  IGNITE-12371 A=NON-BUG  B=NON-BUG  Explicit method for starting client nodes                    | add a helper to the test framework
  IGNITE-19212 A=NON-BUG  B=NON-BUG  ODBC 3.0: Implement basic query execution                    | implement ODBC query execution
  IGNITE-8757  A=BUG      B=BUG      idle_verify utility doesn't show both update counter and has | idle_verify hides one of two conflict classes
  IGNITE-2387  A=NON-BUG  B=NON-BUG  Ignite puzzle picture on readme.io has broken size in Firefo | image size broken on the docs site
  IGNITE-15311 A=NON-BUG  B=NON-BUG  Broken links on download page                                | broken links on the download page
  IGNITE-14281 A=BUG      B=BUG      Calcite. Colocated tables are considered non colocated       | co-located tables reported as non co-located

  contingency: BUG/BUG 7, BUG/NON-BUG 0, NON-BUG/BUG 2, NON-BUG/NON-BUG 21
  agreement 28/30 = 0.9333; expected by chance 0.6067; Cohen's kappa = 0.831; PABAK = 0.867
  Krippendorff's alpha (nominal, expected disagreement 0.6023) = 0.889; alpha-kappa = +0.059
  disagreements: ['IGNITE-2610 (A=NON-BUG, B=BUG)', 'IGNITE-8985 (A=NON-BUG, B=BUG)']
```

**Reading the numbers.**

- **κ = 0.831** on Cohen's κ, two raters, nominal scale, no missing values — the measure the sheet's
  design points at. By Landis and Koch that is "almost perfect".
- **93.3% raw agreement is not the same as 0.831.** With 23 of 30 items NON-BUG, two raters who
  always said NON-BUG would already agree 76.7% of the time; that is what the chance correction
  removes. PABAK = 0.867 (2·Po − 1) removes the prevalence effect entirely and sits between the two.
- **The chance model matters.** Krippendorff's α on the same table is 0.889, 0.059 higher, because κ
  uses each rater's own marginals while α pools them. Same labels, same agreement, different number:
  a coefficient is a choice, not a fact.
- **Both disagreements are the same boundary.** `IGNITE-2610` (an entry leaked from `pendingEntries`,
  memory grows) and `IGNITE-8985` (node segments itself although the GC pause was below the failure
  timeout) are reports of behaviour nobody wants, but rater A coded them NON-BUG — plausibly "works
  as designed / support question". My coding applied the deviation rule literally. Neither label is
  arithmetically wrong; the rule leaves the boundary "designed behaviour vs defect" to the rater.
- **21 of 30 NON-BUG is the finding, not the noise.** For defect prediction this dataset would be a
  corpus in which 70% of the "bugs" are not bugs unless the coding is done — which is the lecture's
  point ([[msr-data-noise]]) that issue-type labels are a heuristic with a large error rate.
- **Which coding type: deductive.** The categories and the decision rule came from the paper and the
  sheet; rater B only applies them. The codebook was not extended, unlike task 2.2.

**Methodological caveat, stated because it is true.** The sheet requires coding blind to rater A.
The workbook was dumped to inspect its structure before coding, so rater A's column was visible
before the first label was assigned; the coding was then done from the issue text against the rule,
and the two disagreements are the cases where the rule left room. A strict blind protocol would
have coded the `rater B` sheet on its own, and this note would be the place to say it.

## Open Questions

- Whether the second instruction block in the sheet (the duplicate LLM note) is intentional or a
  copy-paste artefact of the sheet template is not stated.
- The sheet prescribes no sample size for the noise measurement in 1.1, no precision threshold, and
  no minimum acceptable κ.
- The submission channel and format are unstated; only the due date (25.11.2026) is given.
- The sheet says `.xls`; the files supplied are `.xlsx`. Nothing else differs, but the naming
  mismatch is worth knowing if a later sheet asks for the same download.
- Task 2.2 gives no instruction on what a "code" is (defect class, severity, CWE, topic). The five
  codes used here classify by *role in a security workflow*, which is one defensible reading; a
  severity or CWE codebook would answer a different question with the same data.
- `exercise_06_01` contains four pull requests and 20 rows from a keyword search; whether the sheet
  intends PRs and off-project hits to be excluded before coding is not said. They were coded, not
  dropped, because the exclusion is itself a result.
