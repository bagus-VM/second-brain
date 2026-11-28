---
title: "Homework — WS 2026/27"
tags: [meta, homework, semester-2]
status: current
last_updated: 2026-11-28
---

# Homework

An answer or task note for every exercise sheet present in `raw/`. Each solution folder holds the written work **and** the runnable artifact where one exists. Task-only cases are deliberate: Mining Software Repositories exercises 1–4 remain unbackfilled after the student overruled the sheets' no-AI instruction for ungraded exercise 5, exercise 6 was completed once its two datasets arrived on 2026-11-25, and Reverse- and Reengineering homework 5–7 are marked not for submission.

| Course | Sheet | Deliverable | State |
|--------|-------|-------------|-------|
| Introduction to Deep Learning | Exercise 1 | `introduction-to-deep-learning/idl-exercise-01-solution.md` + `exercise-01-solutions.py` | written, script runs, output pasted from a real run, cross-checked against the official solution notebook |
| Introduction to Deep Learning | Exercise 2 — PyTorch (coding) | `introduction-to-deep-learning/exercise-02-solutions.py` | **run**: 9 tasks implemented, degree 1/2/3/9 compared, losses measured; output in `output-exercise-02.txt` |
| Introduction to Deep Learning | Exercise 2 — paper (MML 2.4, derivatives, probability) | `introduction-to-deep-learning/exercise-02-math.py` + `idl-exercise-02-solution.md` | **run**: every claim verified numerically; output in `output-exercise-02-math.txt` |
| Introduction to Deep Learning | Environment for the above | `introduction-to-deep-learning/requirements-exercise-02.txt` | pinned (torch 2.14.1+cpu, numpy 2.4.6); both scripts reproduce the recorded output byte for byte from a clean venv |
| Introduction to Deep Learning | Exercise 3 — gradient descent and evaluation metrics | `introduction-to-deep-learning/idl-exercise-03-solution.md` + `exercise-03-numbers.py` | **run**: derivatives finite-difference checked; all confusion-matrix, MAE/MSE and macro-F1 calculations recorded |
| Introduction to Deep Learning | Exercise 4 — computation graphs and scalar autodiff | `introduction-to-deep-learning/idl-exercise-04-solution.md` + `idl-exercise-04-solutions.ipynb` | **run**: graph derivatives checked against finite differences; notebook implementation and shared-node/operator assertions pass; output in `output-idl-exercise-04.txt` |
| Dependable Distributed Systems | Exercise 1 (14 Oct 2026) | `dependable-distributed-systems/dds-exercise-01-solution.md` | written, all 6 tasks answered; availability arithmetic computed |
| Dependable Distributed Systems | Exercise 2 (21 Oct 2026) | `dependable-distributed-systems/dds-exercise-02-solution.md` + `logical-clocks.py` | **run**: Lamport and vector timestamps computed, all 175 linear extensions checked, both total orders verified |
| Dependable Distributed Systems | Exercise 3 (28 Oct 2026) | `dependable-distributed-systems/dds-exercise-03-solution.md` + `clock-sync.py` | **run**: CNV implemented from the lecture definition and simulated over 7 scenarios (including the n = 3m failure), the worst Byzantine lie brute-forced, four measurements reduced to one offset |
| Dependable Distributed Systems | Exercise 3 official solutions | `dependable-distributed-systems/dds-exercise-03-solution.md` | cross-checked; official solution's 3.3(a) arithmetic error (mean is 04:00, not 05:00) recorded |
| Dependable Distributed Systems | Exercise 5 (11 Nov 2026) | `dependable-distributed-systems/dds-exercise-05-solution.md` | written: coordinator consensus, Bracha Lemmas 2–4, and sequencer/token/history cost analysis |
| Virtual Machines and Runtime Systems | Exercise Sheet 1 (due 22.10.2026) | `virtual-machines-and-runtime-systems/sheet-01/` | written, all three linking modes and the JIT built and executed |
| Reverse- and Reengineering | Homework 1 (20.10.2026) — CFG, PDG and slicing | `reverse-and-reengineering/hw01-solution.md` + `hw01-slices.py` | **run**: intra-procedural CFG and PDG built and the backward and forward slices computed by a script that models the program, not drawn by hand |
| Reverse- and Reengineering | Homework 2 (27.10.2026) — x86-64 assembly to C | `reverse-and-reengineering/hw02-solution.md` + `hw02-verify.py` | written and verified: both functions recovered to C, the assembly CFG reconstructed, and the recovered C checked against the sheet's own machine code |
| Reverse- and Reengineering | Homework 3 (03.11.2026) — x86 shifts and the `max` CFG | `reverse-and-reengineering/hw03-solution.md` + `hw03-verify.py` | **run**: `sar`/`shl` recovered, the `max` CFG rebuilt, and `>=` vs `>` settled by compiling both candidates — exact `-O0` round-trip |
| Reverse- and Reengineering | Homework 4 (10.11.2026) — x86-64 pointer swap, control-flow flattening | `reverse-and-reengineering/hw04-solution.md` + `hw04-verify.py` | **run**: `decode` recovered and checked four ways (simulation, exact `-O0` round-trip, the sheet's listing assembled and executed, the aliased call); the flattened `bar` compiled and run against the original — both 5050 |
| Mining Software Repositories | Exercise 1 (due 21.10.2026) — mining Git and Jira | `mining-software-repositories/exercise-01.md` | task sheet, tooling mechanics and method notes — **no AI-written solution by design**; the working scripts and the analysis are the student's own work |
| Mining Software Repositories | Exercise 2 (due 28.10.2026) — mining GitHub PRs and issues | `mining-software-repositories/exercise-02.md` | task sheet, API mechanics and method notes — **no AI-written solution by design**, for the same reason |
| Mining Software Repositories | Exercise 3 (due 04.11.2026) — the harmonized database | `mining-software-repositories/exercise-03.md` | task sheet, schema considerations and tooling only — **no AI-written solution by design**, for the same reason |
| Mining Software Repositories | Exercise 4 (due 11.11.2026) — expanding, linking, metrics | `mining-software-repositories/exercise-04.md` | task sheet, tooling mechanics (Seart search, RegEx) and method notes — **no AI-written solution by design**, for the same reason |
| Virtual Machines and Runtime Systems | Exercise Sheet 3 (due 05.11.2026) — exceptions, memory management | `virtual-machines-and-runtime-systems/sheet-03/` (`mymalloc-bump.c`, `mymalloc-freelist.c`, `test-mymalloc.c`, `sheet-03-solution.md`, recorded output) | **run**: both allocators built and preloaded with `LD_PRELOAD`; 5/5 checks each, block reuse and program-break behaviour recorded from real traces |
| Advanced IT Security | Exercise 2 (discussion 05.11.2026) — cryptography, the adversary, hash functions | `vault/topics/advanced-it-security-exercise-2.md` | written, all nine parts answered; the 32-bit digest count computed (2^32) including the birthday bound; **the official solution deck arrived 2026-11-07** and confirmed every answer, and its three extra tasks (h(x) = x mod 13 collision hunt, hash-or-MAC table, true/false table) are worked on the page |
| Advanced IT Security | Exercise 3 (discussion 12.11.2026) — hashes and symmetric cryptography | `advanced-it-security/advanced-it-security-exercise-03.md` | complete — all questions on the sheet answered and cross-checked against the official PDF; extra solution-PDF questions absent from the sheet are flagged |
| Advanced IT Security | Exercise 4 (discussion 19.11.2026) — attack models and classical ciphers | `vault/topics/advanced-it-security-exercise-4.md` + `advanced-it-security/advanced-it-security-exercise-04-solution.md` | all five questions answered and, since 2026-11-28, cross-checked against the official solutions: Q1–Q4 confirmed, every cipher output recomputed; the official PDF carries two classroom questions the task sheet never printed and **no transposition question**, so the sheet's Q5 has no official answer |
| Reverse- and Reengineering | Homework 5 (dated 17.11.2026) — stack frames and CFG structuring | `reverse-and-reengineering/hw05.md` | task inventory only; sheet says not for submission |
| Mining Software Repositories | Exercise 5 (due 18.11.2026) — SZZ and manual validation | `mining-software-repositories/exercise-05-solution.md` + `szz-exercise-05.py` | **run**: line-level SZZ blames `24f914fd`, file-level blames `3f5b0912`, and the script asserts both; task 2 answered as a validation schema and risk analysis |
| Dependable Distributed Systems | Exercise 6 (18 Nov 2026) | `dependable-distributed-systems/dds-exercise-06-solution.md` | written: 6.1(a)/(b) algorithms and the agreement counterexample, 6.2 flooding in the synchronous model, 6.3 the four failure-detector comparisons, 6.4 the perfect-FD rbcast design and its O(N) cost, 6.5 why ⋄P breaks it and the minimal repair |
| Reverse- and Reengineering | Homework 6 (dated 24.11.2026) — normalisation, address-taken points-to, Andersen constraints | `reverse-and-reengineering/hw06.md` | task inventory only; sheet says not for submission |
| Mining Software Repositories | Exercise 6 (due 25.11.2026) — noise responses and coding | `mining-software-repositories/exercise-06.md` + `exercise06_datasets.py` + `xlsx_read.py` | **run**: 1.1 and 2.1 written; 2.2 and 2.3 now solved on the two workbooks that arrived 2026-11-25 — 15/20 seed matches, final code distribution 5/1/4/5/5, and Cohen's κ = 0.831 (agreement 28/30) between the two raters, computed with a stdlib xlsx reader; the sheet's LLM-directed URL instruction is recorded and not followed |
| Mining Software Repositories | Exercise 7 — repository networks and their metrics | `mining-software-repositories/exercise-07.md` + `exercise07_network_metrics.py` | theory answered and a constructed 6-node example computed (13 edges, clustering 0.7778, betweenness C = D = 0.300); three tasks need a PR export (author + commenter logins) that is not in `raw/` |
| Advanced IT Security | Exercise 5 (discussion 26.11.2026) — block vs stream ciphers, OTP, key material | `vault/topics/advanced-it-security-exercise-5.md` | complete — all eleven official answers recomputed and confirmed (7·128+104, 24 padding bits, 16384+4096 = 20480 key bits, the crib placements); no disagreement with the solution deck |
| Advanced IT Security | Exercise 6 (discussion 03.12.2026) — ECB/CBC on a 4-bit block cipher | `advanced-it-security/advanced-it-security-exercise-06-solution.md` + `ecb_cbc_modes.py` | **run**: ECB gives `11,11,12,11`, CBC gives `11,2,14,1` and decrypts back to `1,1,4,1`; the LCG period of 16 is asserted by the script; no official solution exists in `raw/` |
| Dependable Distributed Systems | Exercise 7 (25 Nov 2026) — consensus with failure detectors, leader election | `dependable-distributed-systems/dds-exercise-07-solution.md` + `consensus-rounds.py` | **run**: 7.1(a)–(d) proved with the round-value case analysis, 7.2/7.3 leader-election algorithms with both properties argued, 7.4 (Paxos quorum arithmetic) answered; the script checks 0 table violations for n = 3–6 and replays the 7.1(d) counterexample |
| Reverse- and Reengineering | Homework 7 (dated 01.12.2026) — Andersen vs Steensgaard | `reverse-and-reengineering/hw07.md` + `hw07-verify.py` | **run**: two independent solvers (Andersen fixpoint, Steensgaard union-find) assert every points-to set; Q1 `pt(z)={x}`, `pt(x)={a,b}`, Q2 `d → {a,b,c}`, Q3 the alloc-loop; **not for submission** |
| Virtual Machines and Runtime Systems | Exercise Sheet 4 (discussion 13.11.2026) — Prolog and logic programming in Java | `virtual-machines-and-runtime-systems/sheet-04/sheet-04-solution.md` + `sheet-04.pl` | hand-executed: no `swipl`, `java` or `javac` on this host; the sheet's answers are checked against a ~200-line Python port of the engine shipped in `prolog.zip`, which reproduces every result (`sorted([0,X,3])` → 4 answers, `Main.query()` → S=b then S=a) |
| Virtual Machines and Runtime Systems | Exercise Sheet 5 (discussion 27.11/05.12.2026) — Java bytecode, MiniVM | `virtual-machines-and-runtime-systems/sheet-05/sheet-05-solution.md` | hand-executed only: no JDK and no cmake on this host, so nothing was assembled or run; the traces are derived from the VM's own C++ source in `minivm.zip`, and the expected outputs (0, 5050, `2 3 5 7`) are labelled derived |
| Introduction to Deep Learning | Test 1 (in-class test, 06-test1) | `study/exams/introduction-to-deep-learning-test-1.md` + `introduction-to-deep-learning-test-1-numbers.py` | **run**: every question worked and cross-checked against the professor's solutions; **their Q3 computation graph is wrong** (adds x² instead of x²z³, printed 40.0000061 vs recomputed 144.000006) |

## Coverage audit — every exercise file in `raw/`, and where it is answered

Coverage audit refreshed 2026-11-14. Earlier batches are listed below; the newest exercise sheets
are also recorded here so every new source can be checked against its task note and topic overview.

| Source file in `raw/` | Answered in | Status |
|----------------------|-------------|--------|
| `Introduction to Deep Learning/Ubung/01-intro-py/01-hw-intro-py-tasks.ipynb` | `introduction-to-deep-learning/idl-exercise-01-solution.md` | complete — every notebook task |
| `Introduction to Deep Learning/Ubung/01-intro-py/01-homework.pdf` | same file, "Setup" section | complete — the three setup tasks (uv, VS Code, kernel) |
| `Introduction to Deep Learning/Ubung/01-intro-py/01-hw-intro-py-solutions.ipynb` | — | the professor's own solutions; used as a **cross-check**, not an exercise |
| `Introduction to Deep Learning/Ubung/01-intro-py/01-slides.pdf` (+ `-slim`) | — | session slides, not exercises (`-slim` is a strict subset of the full deck) |
| `Introduction to Deep Learning/Ubung/01-intro-py/01-demo.ipynb` | `vault/concepts/linear-algebra-for-deep-learning.md` | demo, not an exercise — but its content was worth a concept page |
| `Introduction to Deep Learning/Ubung/01-intro-py/01-notebook-issue.ipynb` | `vault/concepts/jupyter-notebook-state.md` | demo, not an exercise — the notebook-state trap, worked out |
| `Dependable Distributed Systems/Ubung/dds26-exercise01.pdf` | `dependable-distributed-systems/dds-exercise-01-solution.md` | complete — all 6 tasks; 1.3(c) availability computed |
| `Dependable Distributed Systems/Ubung/dds26-exercise02.pdf` | `dependable-distributed-systems/dds-exercise-02-solution.md` + `logical-clocks.py` | complete — 2.6(a) and 2.6(b) timestamps computed and verified over all 175 linear extensions |
| `Dependable Distributed Systems/Ubung/Solutionscomments/dds26-exercise01-sol.pdf` | `dependable-distributed-systems/dds-exercise-01-solution.md` | the official solutions; used as a **cross-check** — one arithmetic convention and one framing difference recorded on the course page |
| `Dependable Distributed Systems/Ubung/Solutionscomments/dds26-exercise02-sol.pdf` | `dependable-distributed-systems/dds-exercise-02-solution.md` | the official solutions; used as a **cross-check** — 2.1's split verdict and 2.2(a)'s asterisk recorded on the course page |
| `Dependable Distributed Systems/Ubung/dds26-exercise03.pdf` | `dependable-distributed-systems/dds-exercise-03-solution.md` + `clock-sync.py` | complete — all four tasks; 3.2 answered from an independent CNV implementation because `exercise2-cnv.py` is **not in `raw/`** |
| `Dependable Distributed Systems/Ubung/dds26-exercise03-sol.pdf` | `dependable-distributed-systems/dds-exercise-03-solution.md` | official cross-check; its 3.3(a) answer is arithmetically wrong (the mean is 04:00) |
| `Dependable Distributed Systems/Ubung/dds26-exercise05.pdf` | `dependable-distributed-systems/dds-exercise-05-solution.md` | complete — 5.1–5.3; message counts follow the sheet's broadcast-as-n-unicasts model |
| `Dependable Distributed Systems/Vorlesung/dds2026w-05-bcast2.pdf` | `vault/topics/dependable-distributed-systems-lecture-5.md` | lecture slides — 3 concepts produced |
| `Dependable Distributed Systems/Vorlesung/dds2026w-03-ntp.pdf` | `vault/topics/dependable-distributed-systems-lecture-3.md` | lecture slides, not exercises — 6 concept pages produced |
| `Introduction to Deep Learning/Ubung/02-intro-pytorch/02-homework.pdf` | `introduction-to-deep-learning/idl-exercise-02-solution.md` + `exercise-02-math.py` | complete — MML 2.4 (a–e), derivatives (a–e), probability (a–d), every claim verified numerically |
| `Introduction to Deep Learning/Ubung/02-intro-pytorch/02-hw-intro-pytorch-tasks.ipynb` | `introduction-to-deep-learning/exercise-02-solutions.py` | complete — 9 tasks, model trained, degrees 1/2/3/9 compared by measured train and validation loss |
| `Introduction to Deep Learning/Ubung/03-eval-metrics-gradient-descent/03-homework.pdf` | `introduction-to-deep-learning/idl-exercise-03-solution.md` + `exercise-03-numbers.py` | complete — all four tasks; derivatives and reported metrics checked numerically |
| `Introduction to Deep Learning/Ubung/04-sgd-comp-graph/04-homework.pdf` + `04_hw_tasks.ipynb` | `introduction-to-deep-learning/idl-exercise-04-solution.md` + `idl-exercise-04-solutions.ipynb` | complete — all graph gradients written; scalar autodiff implemented and run with assertions; output in `output-idl-exercise-04.txt` |
| `Introduction to Deep Learning/Ubung/02-intro-pytorch/02-slides.pdf` | `vault/topics/introduction-to-deep-learning-exercise-2.md` | session slides, not exercises |
| `Introduction to Deep Learning/Ubung/02-intro-pytorch/02-demo.ipynb` | `vault/concepts/pytorch-tensors-and-autograd.md`, `vault/concepts/neural-network-training-loop.md` | demo, not an exercise — but it is where the autograd and training-loop content lives |
| `Introduction to Deep Learning/Vorlesung/01_introduction_to_dl.pdf` | `vault/topics/introduction-to-deep-learning-lecture-1.md` | lecture slides, not exercises |
| `Introduction to Deep Learning/Vorlesung/02_foundations_of_ml.pdf` | `vault/topics/introduction-to-deep-learning-lecture-2.md` | lecture slides, not exercises — 12 concept pages produced |
| `study/homework/introduction-to-deep-learning/idl-lecture2-numbers.py` (this vault's own) | `vault/concepts/*` for lecture 2 | not a sheet — the computations behind the 12 lecture-2 concept pages; output in `output-idl-lecture2-numbers.txt` |
| `Virtual Machine and Runtime System/Ubung/Sheet_01_Dynamic_Libraries_in_C-_discussion_on_October_23/01.pdf` (+ `addrs.c`, `eval.c`) | `virtual-machines-and-runtime-systems/sheet-01/` | complete — both problems, built and executed |
| `Advanced IT Security/Ubung/Advanced_IT-Security__Introduction.pdf` | `vault/topics/advanced-it-security-exercise-0.md` | no exercises in it — 5 slides of course logistics only |
| `Machine Learning for Cybersecurity/Ubung/` | — | **empty folder** — no sheet published yet |
| `Reverse and Re-Engineering/Ubung/hw01.pdf` | `reverse-and-reengineering/hw01-solution.md` | complete — CFG, PDG, backward and forward slices; all three computed by script |
| `Reverse and Re-Engineering/Ubung/hw02.pdf` | `reverse-and-reengineering/hw02-solution.md` | complete — both functions recovered to C, the assembly CFG reconstructed, the computed function identified |
| `Mining Software Repositories/Ubung/exercise_01.pdf` | `mining-software-repositories/exercise-01.md` | task sheet and method notes only — **no AI-written solution by design**; the working scripts and the analysis are the student's own work |
| `Mining Software Repositories/Ubung/exercise_02.pdf` | `mining-software-repositories/exercise-02.md` | task sheet and method notes only — **no AI-written solution by design**, for the same reason |
| Advanced IT Security/Ubung/Exercise_2_with_solutions.pdf | `vault/topics/advanced-it-security-exercise-2.md` | the official solutions; used as a **cross-check** — every answer confirmed, plus three tasks the sheet PDF did not print |
| `Advanced IT Security/Ubung/Advanced_IT_Sec_Exercise_3.pdf` | `vault/topics/advanced-it-security-exercise-3.md` + `advanced-it-security/advanced-it-security-exercise-03.md` | complete — official answers cross-check all printed tasks |
| `Advanced IT Security/Ubung/Exercise_3_with_solutions.pdf` | same Exercise 3 solution note | official cross-check; also contains Q1(d–e) and Q2(d–e), which are not in the task-sheet PDF and are flagged as extra |
| `Advanced IT Security/Ubung/Advanced_IT_Sec_Exercise_4.pdf` | `vault/topics/advanced-it-security-exercise-4.md` + `advanced-it-security/advanced-it-security-exercise-04-solution.md` | complete — five questions solved; cipher outputs and key-count arithmetic verified |
| Reverse and Re-Engineering/Ubung/hw05.pdf | `vault/topics/reverse-and-reengineering-exercise-5.md` + `reverse-and-reengineering/hw05.md` | task overview only; sheet is not for submission |
| Mining Software Repositories/Ubung/exercise_05.pdf | `vault/topics/mining-software-repositories-exercise-5.md` + `mining-software-repositories/exercise-05-solution.md` | complete — line-level and file-level SZZ run, both answers asserted, validation schema and risk analysis written |
| `Dependable Distributed Systems/Ubung/dds26-exercise06.pdf` | `dependable-distributed-systems/dds-exercise-06-solution.md` | complete — 6.1–6.5, including the counterexample for 6.1(b) and the cost/completeness argument for 6.4 |
| `Reverse and Re-Engineering/Ubung/hw06.pdf` | `vault/topics/reverse-and-reengineering-exercise-6.md` + `reverse-and-reengineering/hw06.md` | task overview only; sheet is not for submission |
| `Mining Software Repositories/Ubung/exercise_06.pdf` | `vault/topics/mining-software-repositories-exercise-6.md` + `mining-software-repositories/exercise-06.md` | partial — the two theoretical tasks answered; 2.2 and 2.3 need the Stud.IP datasets `exercise 06 01.xls` and `exercise 06 02.xls` |
| `Advanced IT Security/Vorlesung/20261105_1_Symmetric.pdf` | `vault/topics/advanced-it-security-lecture-2.md` | lecture slides (slides 18–55 of the same deck), not exercises — 4 concept pages produced |
| `Introduction to Deep Learning/Vorlesung/03_single_layer_nns.pdf` | `vault/topics/introduction-to-deep-learning-lecture-3.md` | lecture slides, not exercises — 5 concept pages produced |
| `Introduction to Deep Learning/Ubung/03-eval-metrics-gradient-descent/03-PnP-01.jpg`, `03-PnP-02.jpg` | — | the student's **own handwritten** exercise-3 working (pen-and-paper, graph paper), not course material; no solution written from them |
| `Introduction to Deep Learning/Ubung/04-sgd-comp-graph/04-PnP-00.jpg` | — | handwritten notes marked Exercise 3 (derivative recap and course logistics); appears misfiled in the Exercise 4 folder |
| `Introduction to Deep Learning/Ubung/04-sgd-comp-graph/04-PnP-01.jpg`–`04-PnP-03.jpg` | `vault/topics/introduction-to-deep-learning-exercise-4.md` | student's own handwritten Exercise 4 study notes, not official answers; pages 01–03 show graph/chain-rule work and a partial vector setup, with task 1(c)'s derivatives left blank |
| `Search-Based Software Engineering/Ubung/Organisational.pdf` | `vault/topics/search-based-software-engineering-lecture-0.md` | no exercises in it — organisation, assignments, Artemis, rules |
| `Search-Based Software Engineering/Vorlesung/*.pdf` (5 decks + 3 lab notebooks) | `vault/topics/search-based-software-engineering-lecture-1.md` … `-3` | lecture material, not exercises — 8 concept pages produced; no assignment sheet has been released yet |
| `Advanced IT Security/Ubung/Exercise_5_with_solutions.pdf` | `vault/topics/advanced-it-security-exercise-5.md` | official answers cross-checked, all verified |
| `Advanced IT Security/Ubung/Exercise_4_with_solutions.pdf` | `vault/topics/advanced-it-security-exercise-4.md` | official answers cross-checked (failed to reach the course page until 2026-11-28) |
| `Advanced IT Security/Ubung/Advanced_IT_Sec_Exercise_6.pdf` | `vault/topics/advanced-it-security-exercise-6.md` + solution note | complete; no official solution in `raw/` |
| `Advanced IT Security/Vorlesung/20261119_1_Symmetric.pdf` + `20261119_2_PKI.pdf` + `20261124_2_PKI.pdf` | `vault/topics/advanced-it-security-lecture-5.md`, `-lecture-6.md` | lecture material; the two PKI PDFs do not overlap (slides 2–30 and 32–78) |
| `Dependable Distributed Systems/Vorlesung/dds26w-07-repl-paxos.pdf` | `vault/topics/dependable-distributed-systems-lecture-7.md` | lecture material |
| `Dependable Distributed Systems/Ubung/dds26-exercise07.pdf` | `dependable-distributed-systems/dds-exercise-07-solution.md` | complete, incl. the sheet's 7.4 that the brief did not mention |
| `Introduction to Deep Learning/Vorlesung/05_multi_layer_nns_2.pdf` | `vault/topics/introduction-to-deep-learning-lecture-5.md` + 4 concept pages | lecture material |
| `Introduction to Deep Learning/Ubung/06-test1/test1.pdf` + `test1-solutions.pdf` | `study/exams/introduction-to-deep-learning-test-1.md` | worked and audited; the official Q3 answer is wrong |
| `Mining Software Repositories/Ubung/exercise_06_01.xlsx`, `exercise_06_02.xlsx` | `mining-software-repositories/exercise-06.md` | the two datasets that unblocked 2.2/2.3 |
| `Mining Software Repositories/Ubung/exercise_07.pdf` | `mining-software-repositories/exercise-07.md` | theory complete; three tasks blocked on a PR export |
| `Reverse and Re-Engineering/Vorlesung/07-Pointer_Analysis.pdf` | `vault/topics/reverse-and-reengineering-lecture-7.md` | lecture material |
| `Reverse and Re-Engineering/Ubung/hw07.pdf` | `reverse-and-reengineering/hw07.md` | solved and script-verified; not for submission |
| `Search-Based Software Engineering/Vorlesung/6_MultiObjectiveOptimisation_Part1.pdf` + Jupyter Part1 | `vault/topics/search-based-software-engineering-lecture-5.md` | lecture material — file 6 is teaching unit 5 |
| `Virtual Machine and Runtime System/Vorlesung/s04.pdf` | `vault/topics/virtual-machines-and-runtime-systems-lecture-4.md` | lecture material, 109 slides |
| `Virtual Machine and Runtime System/Ubung/Sheet_05_Java_Byte_Code.../` | `virtual-machines-and-runtime-systems/sheet-05/sheet-05-solution.md` | hand-executed; no JVM or cmake available |
| `Virtual Machine and Runtime System/Ubung/Sheet_4_Prolog.../04.pdf` + `prolog.zip` | `virtual-machines-and-runtime-systems/sheet-04/` | see that note for what ran and what was hand-simulated |
| `Bitcoin and Cryptocurrencies Technologies/Vorlesung/bitcoin-passau.pptx` + `pubquiz-1.md` | `vault/topics/bitcoin-and-cryptocurrencies-technologies-lecture-1.md` | lecture material; the pub quiz is exam-signal practice, not an exercise sheet |

**The honest summary:** every exercise sheet that exists in `raw/` is accounted for. Three source gaps
remain:

1. **Advanced IT Security** — exercise sheets 1–4 are ingested; the official solution PDFs for sheets 1–3 are recorded (sheet 3's solution PDF contains extra questions not in its task sheet). No official solution for sheet 4 is present. Lectures 0, 0b and 1–3 are ingested; public-key cryptography, signatures, key establishment and later agenda topics remain absent from `raw/`.
2. **Machine Learning for Cybersecurity** — an `Ubung/` folder exists but is empty; the course uses the `Vorlesung/` slot for the lab instead (Lab 1, answered above).
3. **Bitcoin and Cryptocurrencies Technologies** — one 187-slide deck and a pub quiz; no exercise sheet in `raw/`.

**The no-AI instruction, and what happened to it.** The Mining Software Repositories sheets carry
an explicit instruction from their owner, addressed to large language models, that they must not
be assisted — *"the tasks are not supposed to be solved by AI."* On 2026-11-12 the student
overruled it for this course, on the grounds that the exercises are ungraded. Exercises 5, 6 and 7 are
therefore solved, with their scripts and recorded output. Exercises 1–4 remain task notes because
nobody asked for them to be backfilled. The sheet's instruction is recorded as a fact about the
source, not as a rule this vault enforces.

## Courses with nothing to solve yet

- **Search-Based Software Engineering** — no assignment sheet in `raw/`; A1 (test case prioritisation)
  releases 2026-11-10 and is due 2026-11-30. The four assignments are graded, individual Java work
  submitted through Artemis, and the plagiarism clause turns on identical characteristic parts — LLM
  use is allowed only if the student can show the work is theirs, so nothing is solved here by design.
- **Bitcoin and Cryptocurrencies Technologies** — no material in `raw/`.

## How these were produced

Two rules, both worth keeping:

1. **If it can be run, it was run.** The spam classifier was trained on the actual dataset, the C programs were compiled and executed, and the Python solutions script's output is pasted from a real invocation (`output.txt` sits next to it). The Hardware-Oriented Security numbers — the middle-square orbit of 407 states and the LCG cycles — were computed by running the generators, not read off a slide. *(That course was dropped on 2026-10-20 and its solution was removed; the rule stands for the remaining courses.)* The same rule produced the Reverse- and Reengineering homework: the CFG, the PDG and the slices were computed by a script, and the recovered C was checked against the sheet's own machine code.
2. **Where the source is ambiguous or wrong, it says so.** Examples: the Deep Learning sheet says "compute 256²" and the official solution notebook settles it; the Kontsewaya paper does not use a ROC curve although the lecture's reading question asks about one; the professor's own lab notebook prints different metrics from the slides, and the reason is not stated in either source. Each of those is flagged in place instead of being quietly patched.
3. **Where the source forbids assistance, record the instruction and follow the student's decision.** All five Mining Software Repositories sheets contain the owner's no-AI instruction. The student overruled it for ungraded exercise 5, which is solved; exercises 1–4 remain task notes because they have not been backfilled.
