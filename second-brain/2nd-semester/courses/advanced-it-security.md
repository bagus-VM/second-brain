---
title: "Advanced IT Security"
tags: [course, semester-2, advanced-it-security]
professor: "Prof. Dr. Joachim Posegga"
semester: "WS 2026/27"
exam_date: "2027-02-11 (student, 2026-12-02; lecture-0 sheet said 2027-04-05 — retake date unresolved)"
credits: "TBD"
language: "English"
source_count: 22
status: active
last_updated: 2026-12-04
prerequisites: []
---

## One-line Summary
A Master's-level security lecture (Posegga) whose exercise course prepares you for a written exam covering everything from lectures and exercises.

## Course Information

- **Lecture:** Prof. Dr. Joachim Posegga
- **Exercise:** Emiliia Gelóczi (emiliia.geloczi@uni-passau.de, ITZ Room 121)
- **Exercise slots:** Thursdays, 10:00–12:00, 12:00–14:00, 14:00–16:00, 16:00–18:00 — room assignments in Stud.IP
- **First exercise:** 29.10.2026
- **Language:** English
- **Exam:** written, 11.02.2027 (student, 2026-12-02) — the lecture-0 organisation sheet prints 05.04.2027, so one of the two is the retake; 10:00–12:00 comes from the sheet

## Exercise Rules (from the intro sheet)

- Handing in solutions is **not mandatory**; there are **no credit points** for solutions.
- Attendance is **not mandatory** — but "highly recommended".
- Exam content: everything from the lectures **and** everything from the exercises. Exercise material is examinable.

## Lecture Index

Overview pages:
- [[advanced-it-security-lecture-0]] — Lecture 0: Basics
- [[advanced-it-security-lecture-0b]] — Lecture 0b: Basics II (properties beyond CIA, attackers, cell phones)
- [[advanced-it-security-lecture-1]] — Lecture 1: Introduction to Cryptography (hashes, MACs, unconditional vs conditional)
- [[advanced-it-security-lecture-2]] — Lecture 2: Cryptography continued (checksums, birthday bound, MD5/SHA history, HMAC, encryption)
- [[advanced-it-security-exercise-0]] — exercise organisation
- [[advanced-it-security-exercise-1]] — Sheet 1: terminology, attackers, the faulty sensor
- [[advanced-it-security-exercise-2]] — Sheet 2: cryptography, the adversary, hash functions
- [[advanced-it-security-lecture-3]] — Lecture 3: security games, symmetric ciphers, one-time pad
- [[advanced-it-security-exercise-3]] — Sheet 3: hash functions and symmetric cryptography
- [[advanced-it-security-exercise-4]] — Sheet 4: attack models and classical ciphers
- [[advanced-it-security-lecture-4]] — Lecture 4: WLAN threats and WEP, block ciphers and modes, DES/3DES, Feistel, AES
- [[advanced-it-security-lecture-5]] — Lecture 5: randomness, PRNG/CSPRNG, LCG and Blum Blum Shub, keys and key management
- [[advanced-it-security-lecture-6]] — Lecture 6: public-key cryptography, RSA pitfalls, signatures, certificates, X.509 and PKI
- [[advanced-it-security-exercise-5]] — Sheet 5: block vs stream, OTP arithmetic, substitution, transposition, Enigma cribs (official solutions)
- [[advanced-it-security-exercise-6]] — Sheet 6: ECB vs CBC on a 4-bit cipher, CSPRNGs, an LCG, key management (official solutions arrived 2026-12-04)
- [[advanced-it-security-lecture-7]] — Lecture 7: authentication, password storage and salt, address-based trust, web activation
- [[advanced-it-security-exercise-7]] — Sheet 7: symmetric vs public key, RSA arithmetic and the low-exponent attack

| # | Topic | Source | Status |
|---|-------|--------|--------|
| 0 | Basics: what security means, the elements of security, risk, CIA | `20261020_0_Basics.pdf` | ingested → [[advanced-it-security-lecture-0]] |
| 0b | Basics II: properties beyond CIA, attacker classes, cell-phone OPSEC | `20261027_0_Basics.pdf` | ingested → [[advanced-it-security-lecture-0b]] |
| 1 | Introduction to Cryptography: cryptology, old vs new paradigm, TTP, key recovery/escrow, unconditional vs conditional security, services, hash functions (MDC/MAC, OWHF/CRHF, three resistance properties) | `20261102_1_Symmetric.pdf` (16 slides) | ingested → [[advanced-it-security-lecture-1]] |
| 2 | Cryptography continued: checksums vs CRC, birthday bound, Merkle-Damgård, hash history, MACs/HMAC, first statement of symmetric encryption | `20261105_1_Symmetric.pdf` (slides 18–55) | ingested → [[advanced-it-security-lecture-2]] |
| 3 | Security games, classical symmetric ciphers, one-time pad, block vs stream ciphers | `20261110_1_Symmetric.pdf` (slides 56–93) | ingested → [[advanced-it-security-lecture-3]] |
| 0 | Exercise organisation | `Advanced_IT-Security__Introduction.pdf` | ingested → [[advanced-it-security-exercise-0]] |
| E1 | Terminology, attacker classification, the faulty sensor, policy/mechanism/assurance | `AdvITSEC_Übung_1.pdf` + `Exercise_1_with_solutions.pdf` (official answers) | ingested → [[advanced-it-security-exercise-1]] |
| E2 | Cryptography and the adversary; hash functions (pre-image / 2nd pre-image / collision, MDC vs MAC, 32-bit digest arithmetic) — discussion 05.11.2026 | `Advanced_IT_Sec_Exercise_2.pdf` | ingested → [[advanced-it-security-exercise-2]] | + official solutions (three extra tasks)

| E3 | Hash functions, birthday work, symmetric encryption and relay confidentiality — discussion 12.11.2026 | `Advanced_IT_Sec_Exercise_3.pdf` + `Exercise_3_with_solutions.pdf` | answered + officially cross-checked → [[advanced-it-security-exercise-3]]; solution PDF adds questions absent from the task sheet |
| E4 | Attack models, substitution, Caesar, Vigenère and transposition — discussion 19.11.2026 | `Advanced_IT_Sec_Exercise_4.pdf` + `Exercise_4_with_solutions.pdf` (official answers) | answered + officially cross-checked → [[advanced-it-security-exercise-4]]; official PDF confirms Q1–Q4 but its Q5–Q6 are extra classroom questions and it has no transposition answer |
| E5 | Block vs stream ciphers, 1000-bit block arithmetic, keystream reuse, OTP conditions and 2048/512-byte key-bit arithmetic, monoalphabetic substitution, reused 8-bit pad, columnar transposition, Enigma cribs — discussion 26.11.2026 | `Exercise_5_with_solutions.pdf` (official solutions inline) | answered and cross-checked → [[advanced-it-security-exercise-5]]; every printed number recomputed, all agree |
| E6 | ECB vs CBC (a 4-bit substitution cipher, blocks 1,1,4,1, IV = 0), CSPRNGs and the next-bit test, an LCG with period 16, key management and key agreement — discussion 03.12.2026 | `Advanced_IT_Sec_Exercise_6.pdf` + `Exercise_6_with_solutions.pdf` (official answers; header mislabels it Sheet 7) | solved and officially cross-checked → [[advanced-it-security-exercise-6]] + `ecb_cbc_modes.py`; all answers agree |
| 7 | Authentication: identification vs authentication, four factor classes, address-based trust (`.rhosts`, `hosts.equiv`), password hashing and 12-bit salt, shadow passwords, web activation, the 2003 Passport .NET reset flaw | `20261201_3_Authentication.pdf` (16 slides) | ingested → [[advanced-it-security-lecture-7]]; slides 5 and 12 have no text layer |
| E7 | Symmetric vs public key, one-way and trapdoor functions, RSA key generation/encryption/decryption, textbook-RSA limits, the `m^3 < n` low-exponent attack — discussion 10.12.2026 | `Advanced_IT_Sec_Exercise_7.pdf` | solved → [[advanced-it-security-exercise-7]] + `advanced-it-security-exercise-07-solution.md`; no official solution in `raw/` |
| 4 | WLAN threat model and WEP (RC4 as a Vernam cipher, 24-bit IV reuse, the birthday-collision attack), block ciphers, cipher modes (ECB/CBC/OFB/CFB/CTR), product ciphers and the avalanche effect, DES/2DES/3DES, Feistel, AES | `20261117_1_Symmetric.pdf` (slides 94–126) | ingested → [[advanced-it-security-lecture-4]]; slides 103–116 are image-only and the deck ends mid-topic at slide 126 |
| 5 | Randomness: natural sources, PRNGs, CSPRNGs, the LCG `x_{n+1} = (a·x_n + c) mod m`, Blum Blum Shub, browser noise; then keys, Kerckhoffs' principle, the six key-management questions, keyloggers and the WHID-Elite implant, non-unique device certificates, and why symmetric key distribution forces public key | `20261119_1_Symmetric.pdf` (slides 127–144) | ingested → [[advanced-it-security-lecture-5]]; slides 127–134 are image-only titles, 137/138/140/141/142 have no usable text |
| 6 | Public-key cryptography: Diffie–Hellman 1976, one-way and trapdoor functions, RSA construction/correctness/pitfalls, NIST key-length table; then Merkle–Hellman knapsack, elliptic curves, signatures, electronic signatures, non-repudiation, certificates, CAs, X.509, PKI life cycle, revocation, OCSP, validation, PKI incidents, conclusions | `20261119_2_PKI.pdf` (slides 2–15, 17, 30) + `20261124_2_PKI.pdf` (slides 32–78, minus 51–53) | ingested → [[advanced-it-security-lecture-6]]; the two files are sequential parts of one deck, not two versions of it |

## The Course Agenda

Lecture 0 sets out the whole semester:

| # | Topic |
|---|-------|
| 0 | Basics |
| 1 | Symmetric Cryptography |
| 2 | Asymmetric Schemes (PKI) |
| 3 | Authentication |
| 4 | Access Control |
| 5 | Crypto-Protocols |
| 6 | "Real-life" Protocols: SSL/SSH, possibly others depending on time left |

Lecture 0 is the frame for the other six, and it is where the exam's vocabulary comes from:
[[risk-perception-and-dread-risk]], [[security-policy-mechanism-assurance]],
[[security-relationship-model]], [[security-cost-benefit-optimum]],
[[integrity-definition-landscape]], [[gsm-security-political-constraints]],
[[security-evaluation-and-assurance-levels]].

## What the exam asks

The exercise rules fix the scope: **everything from the lectures and everything from the
exercises is examinable.** Lecture 0 already contains the kind of question the exam will use — the
signed-but-wrong temperature reading — so the exam is not going to be about recalling slides.

## Open Questions

- **Authentication is now ingested; access control and protocols remain absent.** Lecture 7 covers authentication (agenda item 3). Agenda items 4–6 — access control, cryptographic protocols and real-life protocols (SSL/SSH) — still have no material. The two-padlock key exchange at the end of lecture 5 is explicitly deferred to the protocols lecture.
- **Two slide blocks are missing from the PKI deck itself.** Slides 16, 18–29 and 31 appear in neither export, and 51–53 are absent from the 1124 file; deterministic-encryption and padding detail may sit there.
- Which of the four Thursday slots is the "real" one? The sheet lists all four with "check rooms in Stud.IP" — the slot structure is unresolved.
- The lecture-0 slides name the exam date (05.04.2027) via the course organisation sheet, but the student reports 11.02.2027 (2026-12-02) — which date is the first sitting is unresolved. Whether the written exam's duration and any sub-parts are specified anywhere is not stated.
- Sheet 4's official solution does not match the task sheet's question set: the official Q5–Q6 are Caesar and Vigenère classroom exercises, while the sheet's Q5 (columnar transposition) has no official answer. Whether both versions were assigned is not stated.

## Connections

- [[introduction-to-deep-learning]] — the other course whose lecture 0 was ingested on the same day.
