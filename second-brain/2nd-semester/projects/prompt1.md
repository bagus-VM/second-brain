Work directly in the currently open Java/Maven repository. Implement the complete “Test Case Prioritisation” assignment described below, following the repository’s actual structure and APIs.

First inspect the repository before editing:
- Check git status and preserve all existing user changes. Do not overwrite or revert unrelated modified or untracked files.
- Read the relevant source, tests, Javadocs, pom.xml, and any project instructions. Trace the existing search interfaces, fitness/stopping-condition conventions, random-number utilities, and test layout.
- Identify the exact files and call paths this task affects. Do not invent classes, methods, dependencies, or expected behavior when the repository can answer the question.
- If a requirement conflicts with existing code or is genuinely ambiguous after inspection, state the conflict and make the smallest defensible choice. Ask only if you cannot proceed safely.

Then implement and verify the assignment. Treat its specification and repository Javadocs as the source of truth. The required work is:

1. TestOrder encoding and validity:
   - Represent an ordering as a permutation of test indices 0 through n-1.
   - Reject wrong length, out-of-range values, duplicates, and any other invalid encoding required by the existing API.
   - Handle boundary cases consistently with the surrounding code.

2. TestOrderGenerator:
   - Generate a uniformly shuffled valid ordering using the project’s Randomness class.
   - Do not instantiate java.util.Random; the application’s -s seed option must remain effective.

3. Utils.degreesOfFreedom:
   - Implement the number of positions that can be chosen freely before permutation constraints force the rest. Confirm the intended formula against the existing encoding and Javadocs, including small n.

4. ShiftToBeginningMutation:
   - Choose a test case other than the first and move it to index 0 while preserving the relative order of the others.
   - Keep the result valid. Check behavior for the smallest supported order.

5. OrderCrossover:
   - Implement the specified order crossover: copy an inclusive segment from parent one, then fill remaining positions in parent-two order, skipping already copied elements.
   - Return one valid child and respect the existing API’s parent/child conventions. Handle small permutations and segment-boundary cases.

6. APLC fitness:
   - Use the supplied coverage matrix and count only lines covered by at least one test.
   - Convert zero-based positions to the one-based first-cover position in the APLC formula.
   - Ensure the result is in [0, 1] for valid inputs, and implement the existing maximize/minimize conversions correctly.
   - Follow the repository’s established behavior for empty or malformed inputs; do not silently invent a policy if Javadocs specify one.

7. TournamentSelection:
   - Select one individual by tournament selection without replacement within a tournament.
   - Respect the existing population, tournament-size, and fitness APIs. Check edge cases such as tournament size equal to population size and ties.

8. MaxFitnessEvaluations:
   - Stop at the configured maximum evaluation count.
   - Reset the count in notifySearchStarted and count evaluations according to the existing stopping-condition lifecycle. Verify exact boundary behavior.

9. Search algorithms:
   - RandomSearch samples valid candidates from TestOrderGenerator.
   - RandomWalk starts from one generated candidate, mutates every step, always moves to the mutant, and returns the best candidate seen.
   - SimpleGeneticAlgorithm preserves the configured best individuals unchanged (elitism), fills remaining slots using tournament selection, applies crossover at the configured probability, mutates each resulting child or selected parent as specified, and returns the best individual seen.
   - SimulatedAnnealing mutates one current candidate, always accepts equal or better candidates, probabilistically accepts worse candidates according to temperature, cools geometrically after the configured number of accepted mutations, and returns the best candidate seen. Stop on the fitness-evaluation budget and implement the specified early stop if the existing API supports it.
   - For simulated annealing, use a consistent minimization energy such as 1 - APLC, so the worsening-move probability is exp(-deltaEnergy / temperature). Follow the assignment’s temperature-calibration recommendation where compatible with the project APIs and evaluation budget. Do not let calibration silently exceed the configured maximum evaluation count.
   - Preserve seeded reproducibility through Randomness.

Testing and quality:
- Use a test-first workflow where practical: add focused tests for behaviors and edge cases, run them, implement the smallest change, then rerun.
- Add or update tests using the project’s existing framework and naming convention; test classes must end in Test and live in the appropriate test directory.
- Cover valid/invalid permutations, generator validity, degrees of freedom, mutation, crossover, APLC including zero-based positions and uncovered lines, selection without replacement, stopping-condition reset/boundary, seeded behavior where supported, and each algorithm’s termination/best-so-far behavior.
- Do not game coverage or mutation metrics with meaningless tests. Run the project’s relevant Maven tests and build. Run mutation analysis if the environment and time budget allow; report honestly if it was not run or did not finish.
- Run the application’s documented smoke-test command if available. Do not claim commands passed unless you actually ran them and saw the result.
- Add the required LLM disclosure: annotate AI-generated code in the repository’s expected style and create the required prompt-answer record under the project’s LLM directory as a .txt or .md file. Preserve the actual prompt and a truthful summary of the generated answer; do not fabricate prior messages or claim human authorship.
- Apply a humanizer pass only to generated prose such as comments or documentation, removing generic, padded wording while preserving technical meaning and the required AI disclosure. Do not alter code or prose to conceal AI involvement or evade academic rules.

Work to completion, not just a plan or patch. Keep the diff scoped to this assignment. Before finishing, inspect the final diff and rerun the relevant tests/build after the last edits.