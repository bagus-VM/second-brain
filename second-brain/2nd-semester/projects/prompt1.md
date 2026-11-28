work directly in the currently open java/maven repository. implement the complete “test case prioritisation” assignment described below, following the repository’s actual structure and apis.

first inspect the repository before editing:
- check git status and preserve all existing user changes. do not overwrite or revert unrelated modified or untracked files.
- read the relevant source, tests, javadocs, pom.xml, and any project instructions. trace the existing search interfaces, fitness/stopping-condition conventions, random-number utilities, and test layout.
- identify the exact files and call paths this task affects. do not invent classes, methods, dependencies, or expected behavior when the repository can answer the question.
- if a requirement conflicts with existing code or is genuinely ambiguous after inspection, state the conflict and make the smallest defensible choice. ask only if you cannot proceed safely.

then implement and verify the assignment. treat its specification and repository javadocs as the source of truth. the required work is:

1. testorder encoding and validity:
   - represent an ordering as a permutation of test indices 0 through n-1.
   - reject wrong length, out-of-range values, duplicates, and any other invalid encoding required by the existing api.
   - handle boundary cases consistently with the surrounding code.

2. testordergenerator:
   - generate a uniformly shuffled valid ordering using the project’s randomness class.
   - do not instantiate java.util.random; the application’s -s seed option must remain effective.

3. utils.degreesoffreedom:
   - implement the number of positions that can be chosen freely before permutation constraints force the rest. confirm the intended formula against the existing encoding and javadocs, including small n.

4. shifttobeginningmutation:
   - choose a test case other than the first and move it to index 0 while preserving the relative order of the others.
   - keep the result valid. check behavior for the smallest supported order.

5. ordercrossover:
   - implement the specified order crossover: copy an inclusive segment from parent one, then fill remaining positions in parent-two order, skipping already copied elements.
   - return one valid child and respect the existing api’s parent/child conventions. handle small permutations and segment-boundary cases.

6. aplc fitness:
   - use the supplied coverage matrix and count only lines covered by at least one test.
   - convert zero-based positions to the one-based first-cover position in the aplc formula.
   - ensure the result is in [0, 1] for valid inputs, and implement the existing maximize/minimize conversions correctly.
   - follow the repository’s established behavior for empty or malformed inputs; do not silently invent a policy if javadocs specify one.

7. tournamentselection:
   - select one individual by tournament selection without replacement within a tournament.
   - respect the existing population, tournament-size, and fitness apis. check edge cases such as tournament size equal to population size and ties.

8. maxfitnessevaluations:
   - stop at the configured maximum evaluation count.
   - reset the count in notifysearchstarted and count evaluations according to the existing stopping-condition lifecycle. verify exact boundary behavior.

9. search algorithms:
   - randomsearch samples valid candidates from testordergenerator.
   - randomwalk starts from one generated candidate, mutates every step, always moves to the mutant, and returns the best candidate seen.
   - simplegeneticalgorithm preserves the configured best individuals unchanged (elitism), fills remaining slots using tournament selection, applies crossover at the configured probability, mutates each resulting child or selected parent as specified, and returns the best individual seen.
   - simulatedannealing mutates one current candidate, always accepts equal or better candidates, probabilistically accepts worse candidates according to temperature, cools geometrically after the configured number of accepted mutations, and returns the best candidate seen. stop on the fitness-evaluation budget and implement the specified early stop if the existing api supports it.
   - for simulated annealing, use a consistent minimization energy such as 1 - aplc, so the worsening-move probability is exp(-deltaenergy / temperature). follow the assignment’s temperature-calibration recommendation where compatible with the project apis and evaluation budget. do not let calibration silently exceed the configured maximum evaluation count.
   - preserve seeded reproducibility through randomness.

testing and quality:
- use a test-first workflow where practical: add focused tests for behaviors and edge cases, run them, implement the smallest change, then rerun.
- add or update tests using the project’s existing framework and naming convention; test classes must end in test and live in the appropriate test directory.
- cover valid/invalid permutations, generator validity, degrees of freedom, mutation, crossover, aplc including zero-based positions and uncovered lines, selection without replacement, stopping-condition reset/boundary, seeded behavior where supported, and each algorithm’s termination/best-so-far behavior.
- do not game coverage or mutation metrics with meaningless tests. run the project’s relevant maven tests and build. run mutation analysis if the environment and time budget allow; report honestly if it was not run or did not finish.
- run the application’s documented smoke-test command if available. do not claim commands passed unless you actually ran them and saw the result.
- add the required llm disclosure: annotate ai-generated code in the repository’s expected style and create the required prompt-answer record under the project’s llm directory as a .txt or .md file. preserve the actual prompt and a truthful summary of the generated answer; do not fabricate prior messages or claim human authorship.
- apply a humanizer pass only to generated prose such as comments or documentation, removing generic, padded wording while preserving technical meaning and the required ai disclosure. do not alter code or prose to conceal ai involvement or evade academic rules.

work to completion, not just a plan or patch. keep the diff scoped to this assignment. before finishing, inspect the final diff and rerun the relevant tests/build after the last edits.
