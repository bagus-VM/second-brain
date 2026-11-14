---
title: "Advanced IT Security — Exercise 4 Solutions"
tags: [homework, advanced-it-security, semester-2, exercise, cryptography]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-11-14
prerequisites: ["[[cryptographic-security-games]]", "[[classical-cipher-cryptanalysis]]"]
---

# Exercise 4 — Attack Models and Classical Ciphers

Source: `raw/lectures/Advanced IT Security/Ubung/Advanced_IT_Sec_Exercise_4.pdf`. The sheet gives the discussion date as 19 November 2026. It has no official solution file in the supplied sources. The course's intro says hand-in is optional and there are no exercise credit points, but exercise content is examinable.

## 1. Classification of Cryptographic Attacks

### 1(a) Attacker capability

| Model | What the attacker receives or can do |
|---|---|
| Ciphertext-only (COA) | Observe ciphertexts and attempt to recover plaintext or key information. |
| Known-plaintext (KPA) | Knows one or more plaintext/ciphertext pairs. |
| Chosen-plaintext (CPA) | Can choose plaintexts and obtain their encryptions. |
| Adaptive chosen-plaintext | Can choose each later plaintext after seeing earlier encryption results. |
| Chosen-ciphertext (CCA) | Can submit selected ciphertexts to a decryption service and observe the plaintexts. |

Chosen-plaintext access asks the attacker to control the inputs to encryption. Chosen-ciphertext access instead gives decryption queries. Adaptive CPA is stronger than non-adaptive CPA because the next query can depend on previous answers.

### 1(b) Chosen ciphertext versus chosen plaintext

A chosen-plaintext attacker asks for `E_K(m)` on selected messages `m`. A chosen-ciphertext attacker asks for `D_K(c)` on selected ciphertexts `c`. The oracle operation differs: encryption versus decryption. A scheme secure only against passive observation has not thereby been shown secure against either oracle.

### 1(c) Classify the scenarios

| Scenario | Most specific model |
|---|---|
| a) Eve only intercepts encrypted messages | Ciphertext-only |
| b) Eve knows a published announcement and its ciphertext | Known-plaintext |
| c) Eve can submit messages to an encryption service | Chosen-plaintext |
| d) Eve chooses each new message after seeing earlier encryption results | Adaptive chosen-plaintext |
| e) Eve can submit ciphertexts to a decryption service | Chosen-ciphertext |

### 1(d) Why evaluate stronger attackers?

A security claim is conditional on the attacker's access. A design that withstands only passive eavesdropping may fail once an attacker can obtain known pairs or query an encryption/decryption interface. Testing stronger, relevant capabilities avoids treating a weak threat model as proof of general security. It also makes the claimed protection precise: the system must specify which observations and queries it tolerates.

## 2. Security of Substitution Ciphers

### 2(a) Number of monoalphabetic keys

A key is a permutation of the 26 letters, so the number is

```text
26! = 403,291,461,126,605,635,584,000,000 ≈ 4.03 × 10^26.
```

The exact integer is computed with factorial arithmetic.

### 2(b) Why the large key space does not save it

Each plaintext letter always maps to the same ciphertext letter. The cipher therefore preserves repeated-letter patterns and maps the plaintext's letter-frequency distribution by a permutation. English has strong frequency and word-pattern structure, so an attacker can use enough ciphertext to infer the mapping without searching all `26!` keys.

### 2(c) Homophonic substitution and known plaintext

Homophonic substitution maps a frequent plaintext letter to several ciphertext symbols, distributing its occurrences and flattening the obvious frequency counts. It does not make the mapping secret once an attacker has enough corresponding plaintext/ciphertext examples: those pairs reveal which ciphertext symbols represent which plaintext letters.

### 2(d) Encrypting twice

No. Let the first substitution be permutation `π₁` and the second be `π₂`. Their composition is another permutation:

```text
π₂(π₁(p)) = (π₂ ∘ π₁)(p).
```

The result is still a monoalphabetic substitution. It preserves the same repeated-symbol structure and does not remove the statistical weakness.

## 3. Caesar Cipher

Use `A = 0, …, Z = 25` and `c = (p + k) mod 26`. Trying the shift back by 7 gives:

```text
TLLA TL HMALY AOL SLJABYL.
MEET ME AFTER THE LECTURE.
```

Thus `k = 7`. There are 26 distinct shifts, `k ∈ {0,…,25}`; `k = 0` is the identity, leaving 25 nontrivial shifts. The cipher is insecure because an attacker can test all 25 nontrivial keys and inspect the short candidate plaintexts; letter-frequency structure also provides evidence.

## 4. Vigenère Cipher

Advance the key only on letters, using `A = 0`.

### 4(a) Encrypt with `KEY`

```text
Plaintext:  NETWORK SECURITY
Key:        KEYKEYK EYKEYKEY
Ciphertext: XIRGSPU WCMYPSXW
```

### 4(b) Decrypt with `SUN`

```text
Ciphertext: HLBLYPL NUW ERQ
Key:        SUNSUNS UNS UNS
Plaintext:  PROTECT THE KEY
```

### 4(c) Why a known key length helps

If the repeating key has length `r`, ciphertext letters at positions `i, i+r, i+2r, …` were encrypted with the same key letter. Splitting the text into `r` groups therefore gives `r` Caesar-shifted streams. Frequency analysis can be applied to each stream separately. Knowing the period removes the uncertainty about which positions share a shift; it does not by itself reveal the key.

## 5. Columnar Transposition

The sheet's rule removes spaces, writes rows of four, pads with `X` only if necessary, then reads columns top-to-bottom from left to right.

### 5(a) Encrypt `MEET AT THE LIBRARY`

After removing spaces, the 16 letters fit exactly in a 4×4 grid, so no padding is needed:

| | | | |
|---|---|---|---|
| M | E | E | T |
| A | T | T | H |
| E | L | I | B |
| R | A | R | Y |

Reading columns yields `MAER` + `ETLA` + `ETIR` + `THBY`, hence **`MAERETLAETIRTHBY`**.

### 5(b) Decrypt `MAERETLAETIRTHBY`

Split the ciphertext into four columns of four letters: `MAER`, `ETLA`, `ETIR`, `THBY`. Place each group top-to-bottom in its column, then read across the rows. This gives:

```text
MEETATTHELIBRARY
```

The original word spaces are not represented by the cipher, so the letter sequence is exact but the spacing must be inferred.

### 5(c) Transposition versus substitution

A substitution changes which symbols appear but leaves their positions and repetition pattern tied to the plaintext. A transposition keeps the exact symbols and their frequencies but permutes their positions. The two operations conceal different kinds of structure.

## Connections

- [[advanced-it-security-exercise-4]] — the topic overview and exam map.
- [[cryptographic-security-games]] — attacker capabilities and oracle access.
- [[classical-cipher-cryptanalysis]] — why frequency and period structure defeat these classical ciphers.
- [[advanced-it-security-lecture-3]] — the course lecture on symmetric ciphers and classical cryptanalysis.

## Open Questions

- The source does not specify a word-spacing convention for decrypted transposition text; spaces are removed before encryption.
- It does not provide a scoring rubric or require a submission; the course-wide rule says these exercise topics are examinable.
