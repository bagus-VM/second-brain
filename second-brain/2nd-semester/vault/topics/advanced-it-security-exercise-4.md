---
title: "Advanced IT Security — Exercise 4: Attack Models and Classical Ciphers"
tags: [topic, advanced-it-security, semester-2, exercise, cryptography]
course: "Advanced IT Security"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[advanced-it-security-lecture-3]]", "[[cryptographic-security-games]]", "[[classical-cipher-cryptanalysis]]"]
---

## One-line Summary

Exercise 4 tests how an attacker's access changes the security question, then makes substitution, Vigenère and transposition ciphers concrete with key counts and hand calculations.

## Core Map

```
Advanced IT Security — Exercise Sheet 4 (discussion 19.11.2026)
├── Q1: attacker capabilities
│   ├── ciphertext-only → known plaintext → chosen plaintext
│   ├── adaptive chosen plaintext; chosen ciphertext
│   └── classify five attacker scenarios
├── Q2: substitution ciphers
│   ├── 26! monoalphabetic keys
│   ├── frequency leakage; homophonic substitution
│   └── two substitutions compose to one substitution
├── Q3: Caesar cipher — shift 7
├── Q4: Vigenère — encrypt with KEY, decrypt with SUN
└── Q5: width-4 columnar transposition
```

## Key Concepts at a Glance

| Page | What the sheet tests |
|---|---|
| [[cryptographic-security-games]] | Security claims depend on what an attacker can observe or query; stronger oracle access changes the game. |
| [[classical-cipher-cryptanalysis]] | Large key counts do not remove statistical structure; substitution and transposition preserve different things. |
| [[one-time-pad]] | A safe contrast to short, reused classical-cipher keys; the exercise-3 official solutions show why key reuse leaks relationships. |
| [[advanced-it-security-lecture-3]] | The lecture context for symmetric ciphers, security games and classical cipher examples. |

## Exercise Structure

**Question 1 — attack models.** The first part distinguishes ciphertext-only, known-plaintext, chosen-plaintext and adaptive chosen-plaintext attacks, then chosen-ciphertext access. The scenario classification is: only intercepted ciphertexts → ciphertext-only; one known plaintext/ciphertext pair → known-plaintext; submitting messages to an encryption service → chosen-plaintext; choosing each next message after seeing earlier results → adaptive chosen-plaintext; submitting ciphertexts to a decryption service → chosen-ciphertext. These are capability descriptions, not just names to memorise.

**Question 2 — substitution.** A monoalphabetic substitution has `26! = 403,291,461,126,605,635,584,000,000` possible keys, but it preserves repeated-letter patterns and permutes letter frequencies rather than destroying them. Homophonic substitution assigns several ciphertext symbols to frequent plaintext letters to flatten the visible frequency distribution; enough known plaintext/ciphertext can expose the mapping. Applying two monoalphabetic keys in sequence still gives one monoalphabetic key: `π₂(π₁(p)) = (π₂ ∘ π₁)(p)`.

**Questions 3–5 — worked cipher checks.** Caesar decryption shifts the intercepted text back by 7 and yields **“MEET ME AFTER THE LECTURE.”** Under the sheet's `c = (p + k) mod 26` convention, the key is `k = 7`; there are 26 possible shifts including the identity, hence 25 nontrivial shifts. Vigenère with key `KEY` encrypts `NETWORK SECURITY` as **`XIRGSPU WCMYPSXW`**; decrypting `HLBLYPL NUW ERQ` with `SUN` gives **`PROTECT THE KEY`**. For the width-4 transposition, the plaintext letters form the rows `MEET / ATTH / ELIB / RARY`; reading down columns gives **`MAERETLAETIRTHBY`**. Decryption recovers `MEETATTHELIBRARY`; the original spaces are not encoded and must be inferred.

The complete answers and arithmetic checks are in [[advanced-it-security-exercise-04-solution]].

## Official solution cross-check (added 2026-11-28)

Source: `raw/lectures/Advanced IT Security/Ubung/Exercise_4_with_solutions.pdf`. It carries the same sheet number, discussion date and supervisor as `Advanced_IT_Sec_Exercise_4.pdf`, with official answers inline. Every ciphertext, plaintext, shift and the `26!` value below was recomputed independently during this cross-check; no official number is wrong.

| Sheet question | Official answer | Vault verdict |
|---|---|---|
| 1(a) attack models | Ciphertext-only observes ciphertexts; known-plaintext knows plaintext/ciphertext pairs; chosen-plaintext chooses plaintexts through an encryption oracle; adaptive chosen-plaintext lets later plaintexts depend on earlier oracle answers | Agrees, including the adaptive definition |
| 1(b) chosen-ciphertext vs chosen-plaintext | CCA submits chosen ciphertexts to a decryption oracle; CPA submits chosen plaintexts to an encryption oracle | Agrees |
| 1(c) classify five scenarios | ciphertext-only; known-plaintext; chosen-plaintext; adaptive chosen-plaintext; chosen-ciphertext, in the sheet's order | Agrees, same five labels in the same order |
| 1(d) why evaluate stronger attackers | Real attackers may know message formats, plaintext fragments, or have encryption/decryption service access; a secure design must not assume those never arise | Agrees in substance; "message formats / plaintext fragments" is an official example the vault did not list |
| 2(a) key count | `26! = 403,291,461,126,605,635,584,000,000` | Agrees, same exact integer |
| 2(b) insecurity despite key space | A plaintext letter always maps to the same ciphertext letter, so letter and letter-pair frequencies survive; frequency analysis avoids the `26!` search | Agrees |
| 2(c) homophonic substitution | Several symbols per frequent letter flatten observed frequencies; known plaintext reveals parts of the mapping | Agrees; official says "parts of the mapping", the vault says enough pairs expose it — same claim |
| 2(d) double encryption | No: the composition of two fixed permutations is another fixed permutation, so equal letters still encrypt equally | Agrees |
| 3(a) Caesar decryption | `MEET ME AFTER THE LECTURE`, `k = 7`, derived from `T (19)` encrypting `M (12)`: `(19 − 12) mod 26 = 7` | Agrees on plaintext and key; the vault records the shift-back check but not the `(19 − 12) mod 26` derivation |
| 3(b) shift count | 26 shifts `k = 0, …, 25`; 25 nontrivial | Agrees |
| 3(c) why insecure | Tiny key space, so every shift can be tried; letter patterns and frequencies stay recognizable | Agrees |
| 4(a) Vigenère with `KEY` | `XIRGSPU WCMYPSXW` | Agrees |
| 4(b) decrypt with `SUN` | `PROTECT THE KEY` | Agrees |
| 4(c) known key length | Positions one key length apart share a Caesar shift; split into groups and apply frequency analysis per group | Agrees |
| 5 columnar transposition (task sheet) | **Absent from the official PDF. No official answer exists for this question.** | Vault grid `MEET / ATTH / ELIB / RARY`, ciphertext `MAERETLAETIRTHBY` and decryption `MEETATTHELIBRARY` recomputed and correct, but unchecked against an official source |
| 5 Caesar classroom (official PDF only) | `ESP PILX DELCED LE YTYP` → `THE EXAM STARTS AT NINE`, `k = 11`; 26 shifts including the identity; testing all by hand is feasible | Extra question, not printed on the task sheet; no vault answer because it was never asked |
| 6 Vigenère classroom (official PDF only) | `SECURE CHANNEL` with `LOCK` → `DSEECS ERLBPOW`; `FRJET CA OCQ` with `MAP` → `TRUST NO ONE`; a short repeated keyword is not an OTP because its shifts are periodic | Extra question, not printed on the task sheet; no vault answer for the same reason |

**The two PDFs are different versions of sheet 4.** The task sheet's Q5 is columnar transposition; the official solution's Q5 and Q6 are Caesar and Vigenère classroom exercises and it contains no transposition question at all. It therefore confirms Q1–Q4, leaves the sheet's only transposition task without an official answer, and adds two questions the sheet never printed — the same pattern as [[advanced-it-security-exercise-3]], whose official PDF also carried extra sub-questions.

No official answer contradicts the vault. The one official caveat worth keeping: attack categories describe the attacker's information and oracle access, not whether the attack will succeed (stated in the official 1(c) afterthought).

## Exam-Relevant Points

- Name the attack by the strongest capability in the scenario. An adaptive attacker chooses later queries from earlier answers.
- A huge key space is not a security proof: preserved language structure can make a cipher easy to break.
- Substitution changes symbols; transposition changes positions. Their frequency consequences differ.
- A known Vigenère period separates the ciphertext into Caesar-like streams, one per key position.
- The Caesar shift count includes the identity key unless the question explicitly asks only for nontrivial shifts.

## Connections

- [[cryptographic-security-games]] — the security-game vocabulary behind the attack-model question.
- [[classical-cipher-cryptanalysis]] — frequency analysis, key-period reasoning and the substitution/transposition distinction.
- [[advanced-it-security-exercise-3]] — the previous sheet's hash and symmetric-encryption questions; its official solution PDF includes additional tasks not printed in that sheet.
- [[advanced-it-security]] — course rules: exercise hand-in is optional, but exercise material is examinable.
- `study/homework/advanced-it-security/advanced-it-security-exercise-04-solution.md` — full worked answers.

## Open Questions

- The sheet prints the discussion date as 19 November 2026; it gives no submission deadline or submission channel.
- The official `Exercise_4_with_solutions.pdf` is now present. It answers Q1–Q4 consistently with this page, but its Q5–Q6 are Caesar/Vigenère classroom questions the task sheet did not print, and it does not answer the sheet's transposition Q5. Whether the transposition question was assigned in the same week is not stated.
- The sheet gives no rule for restoring spaces after transposition; the decryption determines the letter sequence, not the original word boundaries.
