---
title: "Advanced IT Security — Exercise 5: Block vs Stream Ciphers, OTP and Classical Ciphers"
tags: [topic, advanced-it-security, semester-2, exercise, cryptography]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[block-cipher]]", "[[one-time-pad]]", "[[classical-cipher-cryptanalysis]]"]
---

## One-line Summary

Eleven questions that pin down the difference between block and stream ciphers, the arithmetic of one-time pads (block counts, key lengths, keystream reuse) and crib analysis, with the official solutions in the same PDF — every printed number rechecked here and all of them holding.

## Cross-Check Verdict

The source is `Exercise_5_with_solutions.pdf` (discussion 26.11.2026, supervisor Emiliia Gelóczi) and it contains the official answers inline. Every numeric answer was recomputed independently:

| Check | Official | Recomputed | Verdict |
|---|---|---|---|
| Q1b blocks in 1000 bits | 7 blocks, 104 bits remain, 24 pad bits | `1000 = 7·128 + 104`; `128 − 104 = 24` | agree |
| Q2c OTP key material | 16384 + 4096 = 20480 bits = 2560 bytes | same | agree |
| Q4 key / second message | `K = 10110110`, `m2 = 11000101` | same | agree |
| Q4c `c1 ⊕ c2` | `10011111` | `10011111` | agree |
| Q5a ciphertext | `MAERETLAETIRTHBY` | same | agree |
| Q6 possible crib starts | 3, 5, 7, 8 of 8 | same | agree |
| Q8 ciphertext | `10101111` | same | agree |
| Q9 key / `m2` / equality | `01011001`, `00110111`, `c1⊕c2 = m1⊕m2 = 11010101` | same | agree |
| Q10a ciphertext | `SHRLEEEENSTXDEFXTCIX` | same | agree |
| Q11 possible crib starts | 1, 4, 6, 7, 9, 10 of 10 | same | agree |
| Q3 and Q7 substitution validity | single fixed mapping implied | both decrypt cleanly under one bijection, no conflicts | agree |

No answer in the official solution is wrong. Two places need a caveat rather than a correction: Q1b's padding count is a *block-alignment* count and the solution says so itself (real schemes may add a whole extra block), and Q3a's "T, L, Z" is the right frequency ranking for this ciphertext but the solution correctly calls frequency only a heuristic.

## Core Map

```
Exercise Sheet 5 (discussion 26.11.2026) — with official solutions
├── Q1 block vs stream: definition, 1000-bit block count, keystream dependence, integrity
├── Q2 OTP theory: conditions for unconditional secrecy, equations, key-bit arithmetic
├── Q3 monoalphabetic substitution: frequency + word patterns → plaintext
├── Q4 reused 8-bit pad: recover K, decrypt m2, show c1⊕c2 = m1⊕m2
├── Q5 columnar transposition, width 4 (MEET AT THE LIBRARY)
├── Q6 Enigma crib, no-self-encryption, 8 alignments
├── Q7 substitution, classroom variant (A NETWORK ADMINISTRATOR…)
├── Q8 OTP XOR by hand (8 bits)
├── Q9 reused pad, classroom variant
├── Q10 transposition, width 5 (SEND THE SECRET FILE)
└── Q11 Enigma crib, classroom variant (SECRET, 10 alignments)
```

## Question 1 — Block and Stream Ciphers

**a) Fundamental difference.** A block cipher transforms fixed-size plaintext blocks under a key; a stream cipher encrypts small units (bits or bytes) with a generated keystream, usually combined by XOR. Consequence: a block cipher is a key-indexed permutation on a fixed domain (hence the padding question below and hence modes of operation), a stream cipher is a keystream generator with a data XOR.

**b) 1000 bits into 128-bit blocks.** `1000 = 7 · 128 + 104` (computed), so 7 full blocks and 104 leftover bits; complete-block alignment needs `128 − 104 = 24` padding bits (computed). Caveat worth keeping: this is block *alignment*. PKCS#7-style padding adds 1–128 bits such that a full extra block appears when the message is already aligned, and bit-oriented schemes (ISO/IEC 9797-1 padding method 2) append a single `1` bit and then zeros — the count then depends on the convention, which is exactly the solution's own qualification.

**c) Keystream dependence and reuse.** Security rests on the keystream being unpredictable from prior observations. If the same keystream `s` encrypts two messages, `c1 = m1 ⊕ s` and `c2 = m2 ⊕ s` give `c1 ⊕ c2 = m1 ⊕ m2`: the key cancels, and the attacker holds the XOR of two plaintexts. With one plaintext known, the other falls out; with an English pair, crib-dragging usually suffices.

**d) Integrity from a block cipher?** No. Encryption addresses confidentiality. Detecting forgery needs an authenticated-encryption construction (GCM, CCM, SIV) or a separate MAC. This is the same point as exercise 4's "confidentiality does not imply integrity" and the reason for [[mdc-vs-mac]].

## Question 2 — One-Time Pad and Perfect Secrecy

**a) Conditions for unconditional secrecy.** The key must be secret, uniformly random, independent of the message, at least as long as the message, and never reused; sender and receiver must share it securely. Note what is *not* on the list: the algorithm. That is Kerckhoffs' principle, and the OTP is where it costs the most — the key is as long as the message, so the key distribution problem is as hard as the message distribution problem.

**b) Equations.** `c = m ⊕ K`, `m = c ⊕ K`, and decryption works because `(m ⊕ K) ⊕ K = m ⊕ (K ⊕ K) = m ⊕ 0 = m`.

**c) Key-bit arithmetic.** 2048 bytes × 8 = **16384 bits** (computed) for the first message; 512 bytes × 8 = **4096 bits** (computed) for the second; total independent material **20480 bits = 2560 bytes** (computed). The word *additional* is the whole point: a reused pad is the attack in Q4 and Q9.

**d) Why a pseudorandom key is weaker.** A pseudorandom keystream from a short seed is a function of that seed. Against an unbounded adversary it is predictable (enumerate the seed), so the guarantee degrades from information-theoretic to computational. Perfect secrecy requires the key distribution to be uniform over the full message space, which a `k`-bit seed cannot supply for a message longer than `k` bits.

**e) Modification?** No. Flipping a ciphertext bit flips exactly the corresponding plaintext bit after decryption, silently. Confidentiality does not imply integrity — Q8c asks the same thing in one bit.

## Question 3 — Substitution Cipher (ZIT LTEXKOZN …)

**a) Frequency.** The three most frequent ciphertext letters, counted here: **T (25), L (21), Z (18)**, then Q (16), R (14), K (13). English's top three are E, T, A, so the first guess is `T→E, L→T, Z→A`. The actual key is `T→E, Q→A, Z→T`, i.e. the frequency order of the ciphertext does not equal the frequency order of English in this message. That is the heuristic's weakness: the mapping is statistical, the sample is 179 letters, and rank order is not preserved by a small sample.

**b) Plaintext.**

> THE SECURITY TEAM DISCOVERED THAT SEVERAL STUDENTS HAD REUSED THE SAME PASSWORD ACROSS DIFFERENT SERVICES. THE ATTACKER USED THE STOLEN PASSWORD TO ACCESS A UNIVERSITY ACCOUNT AND DOWNLOAD CONFIDENTIAL RECORDS.

Two pattern clues, as the solution names them: the repeated three-letter word `ZIT` → `THE` (the most frequent English trigram, and it opens the message), and `ZIQZ` → `THAT`, which is only consistent with `Z→T` and `Q→A` simultaneously. Both were checked mechanically here: the ciphertext and the claimed plaintext pair up under one fixed bijection over 20 letters with **no conflicting assignment**, and the derived mapping reproduces the whole plaintext exactly.

Full key recovered from the pair (verified): `A→K, C→V, D→M, E→C, F→N, G→O, H→P, I→H, K→R, L→S, N→Y, O→I, Q→A, R→D, S→L, T→E, V→W, X→U, Y→F, Z→T`.

**c) Why the attack works.** A monoalphabetic substitution is a fixed bijection on letters, so it preserves letter frequencies, digrams and repeated-word patterns. The key space (`26!`) is irrelevant because the attack never searches it — it exploits the preserved statistics.

## Question 4 — Reused 8-bit Pad

Given `m1 = 01011010`, `c1 = 11101100`, `c2 = 01110011`.

**a) Key.** `K = c1 ⊕ m1 = 11101100 ⊕ 01011010 = 10110110` (verified).

**b) Second message.** `m2 = c2 ⊕ K = 01110011 ⊕ 10110110 = 11000101` (verified).

**c) What `c1 ⊕ c2` gives.** `c1 ⊕ c2 = (m1⊕K) ⊕ (m2⊕K) = m1 ⊕ m2` because `K ⊕ K = 0`. Numerically `11101100 ⊕ 01110011 = 10011111` (verified), and `m1 ⊕ m2 = 01011010 ⊕ 11000101 = 10011111` — equal, as it must be. The attacker learns the XOR of the plaintexts with no key at all; that alone often breaks English text, because the XOR of two ASCII letters is heavily constrained.

## Question 5 — Columnar Transposition, Width 4

**a) Encrypt `MEET AT THE LIBRARY`.** Strip spaces: `MEETATTHELIBRARY` (16 letters). Rows of 4: `MEET / ATTH / ELIB / RARY`. Read columns left to right: `MAER ETLA ETIR THBY`, ciphertext **`MAERETLAETIRTHBY`** (verified).

**b) Decrypt.** 16 letters at width 4 means 4 rows × 4 columns. Fill column by column (4 letters each) and read rows: `MEETATTHELIBRARY`. Spaces are not encoded and must be re-inferred.

**c) Transposition vs substitution.** Transposition permutes positions and leaves the multiset of letters untouched, so exact letter counts survive; substitution permutes the alphabet and leaves positions untouched, so counts change but patterns survive. Both are broken by different statistics — which is why the two compose badly rather than well.

## Question 6 — Enigma Crib, `GAAHADFDEGFDTGH`

**a) Alignments.** Ciphertext length 15, crib `WAHRHEIT` length 8, so `15 − 8 + 1 = 8` placements. Checking each placement for a position where the plaintext letter equals the ciphertext letter: eliminated are starts **1, 2, 4, 6**; remaining are **3, 5, 7, 8** (recomputed by exhaustive comparison, matches the official answer).

**b) Does a surviving position prove the word is there?** No. No-self-encryption is a *necessary* condition. A placement can satisfy it and still be wrong, because the rotors, the ring settings, the plugboard and every other letter of the plaintext must also be consistent.

**c) Attack category.** Known-plaintext (crib) cryptanalysis — with the qualification the solution adds: the attacker starts from a *guessed* plaintext word, not a verified pair, so it is a crib attack rather than a full known-plaintext attack.

## Question 7 — Substitution, Classroom Variant

**a) Frequency.** Counted here: **Q (23), Z (20), T (19)**, then F (14), G (13), K (13). The solution names Q, T, Z — the same three letters, with Z and T swapped in rank. Correct mapping: `Q→A, T→E, Z→T`.

**b) Plaintext.**

> A NETWORK ADMINISTRATOR NOTICED REPEATED LOGIN ATTEMPTS FROM AN UNFAMILIAR LOCATION. AFTER EXAMINING THE SERVER LOGS THE TEAM FOUND THAT A WEAK PASSWORD HAD ALLOWED AN ATTACKER TO READ INTERNAL DOCUMENTS.

Clues: the one-letter word `Q` must be `A` (the only single-letter English word in context), and `SGUOF` → `LOGIN` fixes five letters at once. Verified mechanically: one fixed bijection over 21 letters, no conflicts, exact reproduction. The recovered key is the Q3 key plus `U→G` and `B→X` — the two variants were generated from nearly the same alphabet, which is why the same `Q→A, T→E, Z→T` triple appears in both.

**c) Would a larger key space help?** No. The attack does not search the key space; it reads statistics. Only destroying the statistics (polyalphabetic, homophonic, or a modern cipher) helps.

## Question 8 — OTP, 8 Bits

`m = 01101001`, `K = 11000110`.

**a)** `01101001 ⊕ 11000110 = 10101111` (verified).

**b)** `10101111 ⊕ 11000110 = 01101001` (verified) — the same key recovers the message, because XOR is its own inverse.

**c) One flipped ciphertext bit.** Exactly the corresponding plaintext bit flips, and the OTP cannot detect it: there is no redundancy, no tag, no length check. This is the one-bit version of Q2e.

## Question 9 — Reused Pad, Classroom Variant

`m1 = 11100010`, `c1 = 10111011`, `c2 = 01101110`.

**a)** `K = m1 ⊕ c1 = 11100010 ⊕ 10111011 = 01011001` (verified).

**b)** `m2 = c2 ⊕ K = 01101110 ⊕ 01011001 = 00110111` (verified).

**c)** `c1 ⊕ c2 = 10111011 ⊕ 01101110 = 11010101` and `m1 ⊕ m2 = 11100010 ⊕ 00110111 = 11010101` (verified, equal). The equality is the algebra of part (c) of Q4 restated: the key cancels, so the attacker obtains the XOR of the plaintexts for free.

## Question 10 — Columnar Transposition, Width 5

**a) Encrypt `SEND THE SECRET FILE`.** Strip spaces: `SENDTHESECRETFILE` (16 letters), pad to 20 with `X`: rows `SENDT / HESEC / RETFI / LEXXX`. Columns: `SHRL EEEE NSTX DEFX TCIX`, ciphertext **`SHRLEEEENSTXDEFXTCIX`** (verified).

**b) Decrypt.** 20 letters at width 5 gives 4 rows. Column-fill and row-read recovers `SENDTHESECRETFILEXXX`; remove the three trailing `X` and the plaintext is `SENDTHESECRETFILE`. Note the trap: removing *all* `X` would corrupt any genuine `X`, so padding must be removed by count, from the end.

**c) Two transpositions in succession.** Not a new cipher class. The composition of two fixed permutations of positions is itself a permutation of positions — a transposition with a different key. This is the transposition analogue of "two substitutions compose to one substitution" from exercise 4.

## Question 11 — Enigma Crib, `XMQLKATTEXPNQCV`

**a)** Ciphertext length 15, crib `SECRET` length 6, so `15 − 6 + 1 = 10` placements. Excluded: **2, 3, 5, 8**. Remaining: **1, 4, 6, 7, 9, 10** (recomputed by exhaustive comparison, matches).

**b)** A surviving placement is necessary, not sufficient — same argument as Q6b: the property can only reject.

**c)** A crib eliminates most placements cheaply and the surviving placements constrain rotor and plugboard settings, so the deeper search runs on a much smaller space. This is the Bombe's logic in miniature: test many settings against a guessed fragment, keep the few that survive.

## Exam-Relevant Points

- Block cipher = fixed-block permutation; stream cipher = keystream generator. Padding is an artefact of the first, keystream reuse the failure mode of the second.
- `c1 ⊕ c2 = m1 ⊕ m2` is the single most examined equation here; it needs no key, only reuse.
- OTP conditions are five: secret, uniform, independent, as long as the message, never reused. Key bits = 8 × message bytes.
- Monoalphabetic substitution preserves statistics, so key-space size is irrelevant to its security.
- Columnar transposition preserves letter counts; decryption needs the grid dimensions, and padding is removed by count from the end.
- A crib check with the no-self-encryption property can only *reject* placements. Never claim it confirms one.

## Connections

- [[one-time-pad]] — the primitive Q2, Q4, Q8 and Q9 test, including the reuse algebra.
- [[block-cipher]] and [[block-cipher-modes]] — the definitions behind Q1, and the padding/mode dependence the solution flags.
- [[classical-cipher-cryptanalysis]] — the frequency and word-pattern method of Q3, Q5, Q6, Q7, Q10, Q11.
- [[unconditional-vs-conditional-security]] — the distinction Q2d rests on: information-theoretic versus computational security.
- [[mdc-vs-mac]] — why Q1d and Q2e are "no": integrity is a separate service.
- [[advanced-it-security-exercise-4]] — the previous sheet asked the same substitution and transposition questions on smaller examples; Q5 and Q10 here are the same width-4 and width-5 cases.
- [[advanced-it-security-lecture-3]] — where the OTP and the block/stream split were introduced.

## Open Questions

- **No marking scheme.** The PDF gives answers, not points or a grading rubric, so the expected depth for a written exam is not stated in the ingested material.
- **The two Enigma answers stop at the placement test.** Neither the sheet nor the solution shows how the surviving placements would be searched further; the rotor logic is declared out of scope ("does not require simulating Enigma rotors").
- **Q1b's padding count depends on a convention the sheet does not name.** The 24-bit answer is right for pure block alignment; a PKCS#7-style scheme would produce a different number, and the solution acknowledges this without picking one.
- **The Q3/Q7 substitutions are two variants of nearly the same key** (`U→G` and `B→X` added). Whether that is intentional or an artefact of how the sheet was generated is not stated in the ingested material.
