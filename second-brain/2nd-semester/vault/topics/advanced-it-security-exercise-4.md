---
title: "Advanced IT Security — Exercise 4: Attack Models and Classical Ciphers"
tags: [topic, advanced-it-security, semester-2, exercise, cryptography]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-11-14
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
- No official solution PDF for exercise 4 was in the supplied files.
- The sheet gives no rule for restoring spaces after transposition; the decryption determines the letter sequence, not the original word boundaries.
