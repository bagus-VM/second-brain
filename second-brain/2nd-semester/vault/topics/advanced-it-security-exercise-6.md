---
title: "Advanced IT Security — Exercise 6: Block Cipher Modes, ECB/CBC and Randomness"
tags: [topic, advanced-it-security, semester-2, exercise, cryptography]
course: "Advanced IT Security"
source_count: 2
status: current
last_updated: 2026-12-04
prerequisites: ["[[block-cipher-modes]]", "[[random-number-generator]]", "[[advanced-it-security-lecture-5]]"]
---

## One-line Summary

Five questions that make modes of operation concrete — a 4-bit substitution cipher encrypted in ECB and CBC by hand — and then test the randomness and key-management material of lecture 5 with an LCG that turns out to have a period of 16.

## Core Map

```
Exercise Sheet 6 (discussion 03.12.2026) — official solutions arrived 2026-12-04
├── Q1 modes: ECB vs CBC, the IV, dependency/parallelism table
├── Q2 4-bit block cipher, P = 1,1,4,1, IV = 0
│   ├── ECB  → 11, 11, 12, 11   (repetition visible)
│   ├── CBC  → 11, 2, 14, 1     (repetition hidden)
│   └── decrypt CBC → 1, 1, 4, 1
├── Q3 physical source vs PRNG vs CSPRNG; next-bit test; where randomness matters
├── Q4 LCG x' = (5x + 3) mod 16, x0 = 2 → period 16 (maximal)
└── Q5 key management: the six questions, and key agreement without a shared secret
```

## Question 1 — Block Cipher Modes

**a) ECB vs CBC.** ECB encrypts each block independently (`C_i = eK(P_i)`), so equal plaintext blocks give equal ciphertext blocks and the ciphertext carries the plaintext's structure — the "ECB penguin". CBC XORs each plaintext block with the previous ciphertext block before encrypting (`C_i = eK(P_i ⊕ C_{i-1})`), so each block's input depends on everything before it and repetition disappears.

**b) The IV.** It randomises the first block's input, so two messages with the same opening do not produce the same first ciphertext block. It does not need to be secret — it travels with the ciphertext — but it must be unpredictable (CBC) or a never-reused nonce (CTR/OFB), and it must be fresh per message.

**c) Dependencies and parallelism.**

| Mode | Encryption | Decryption in parallel | Encryption in parallel |
|---|---|---|---|
| ECB | none | yes | yes |
| CBC | needs `C_{i-1}` → serial | yes | no |
| OFB | keystream is serial | yes (regenerate keystream) | no |
| CTR | none | yes | yes |

CBC's asymmetry is the exam point: encryption is a serial chain, decryption is parallel because `C_{i-1}` is already in hand. CTR is the only mode that parallelises both directions *and* allows random access to any block.

## Question 2 — ECB and CBC on the 4-bit Cipher

`eK`: `0→6, 1→11, 2→0, 3→9, 4→12, 5→3, 6→14, 7→5, 8→8, 9→15, 10→2, 11→13, 12→4, 13→7, 14→10, 15→1`. It is a permutation, so `dK` exists: `1→15, 2→10, 6→0, 11→1, 14→6, 15→9` are the entries this question needs.

**a) ECB** — `C_i = eK(P_i)`:

| i | P_i | C_i |
|---|---|---|
| 1 | 1 | 11 |
| 2 | 1 | 11 |
| 3 | 4 | 12 |
| 4 | 1 | 11 |

Ciphertext **`11, 11, 12, 11`**.

**b) CBC** — `C_i = eK(P_i ⊕ C_{i-1})`, `C_0 = IV = 0`:

| i | P_i | C_{i-1} | P_i ⊕ C_{i-1} | C_i |
|---|---|---|---|---|
| 1 | 1 (`0001`) | 0 (`0000`) | 1 (`0001`) | **11** (`1011`) |
| 2 | 1 (`0001`) | 11 (`1011`) | 10 (`1010`) | **2** (`0010`) |
| 3 | 4 (`0100`) | 2 (`0010`) | 6 (`0110`) | **14** (`1110`) |
| 4 | 1 (`0001`) | 14 (`1110`) | 15 (`1111`) | **1** (`0001`) |

Ciphertext **`11, 2, 14, 1`**.

**c) CBC decryption** — `P_i = dK(C_i) ⊕ C_{i-1}`:

| i | C_i | dK(C_i) | C_{i-1} | P_i |
|---|---|---|---|---|
| 1 | 11 | 1 | 0 | 1 |
| 2 | 2 | 10 | 11 | 1 |
| 3 | 14 | 6 | 2 | 4 |
| 4 | 1 | 15 | 14 | 1 |

Recovered `1, 1, 4, 1` — original plaintext.

**d) What the comparison shows.** In ECB the value `11` occurs three times, exactly where the plaintext `1` occurs three times: an attacker without the key learns which blocks are equal, which enables block replay and cut-and-paste. CBC produces four distinct values, so equality of plaintext blocks is no longer visible. What CBC still leaks: determinism (same key + same IV + same message ⇒ same ciphertext) and equality of prefixes when the IV repeats.

**e) IV reuse.** With `IV = 0` fixed, plaintexts `[1, 4]` and `[1, 1]` both start with `C1 = eK(1) = 11` — the shared first block is visible, and so is any longer shared prefix. Combined with attacker-chosen plaintext, a repeated IV gives a known input differential into `eK` across two messages. The IV must therefore be fresh and unpredictable per message.

## Verified by Running Code

The script `study/homework/advanced-it-security/ecb_cbc_modes.py` performs exactly this encryption and decryption and checks both round-trips:

```
ECB ct       [11 (1011), 11 (1011), 12 (1100), 11 (1011)]
ECB decrypt: [1, 1, 4, 1]

CBC encryption:
  P= 1 (0001) XOR C_prev= 0 (0000) -> x= 1 (0001) -> C=11 (1011)
  P= 1 (0001) XOR C_prev=11 (1011) -> x=10 (1010) -> C= 2 (0010)
  P= 4 (0100) XOR C_prev= 2 (0010) -> x= 6 (0110) -> C=14 (1110)
  P= 1 (0001) XOR C_prev=14 (1110) -> x=15 (1111) -> C= 1 (0001)
CBC ct       [11 (1011),  2 (0010), 14 (1110),  1 (0001)]

ECB round-trip ok: True
CBC round-trip ok: True
ECB != CBC:        True
repeated ciphertext blocks in ECB: [11] (plaintext has three 1s: 3)
repeated ciphertext blocks in CBC: []
```

## Question 3 — Random Numbers and CSPRNGs

**a) Three kinds of source.** A *physical source* (TRNG) samples a non-deterministic process — thermal noise, oscillator jitter, user timing — and is unpredictable but biased and slow. A *PRNG* is a deterministic algorithm with state, seeded once: fast, statistically well-behaved, and fully predictable to anyone who knows the seed. A *CSPRNG* is a PRNG whose output is computationally indistinguishable from random to an efficient adversary, including an adversary who has seen earlier output — so the seed plus the state is the only secret, and reseeding gives recovery.

**b) Next-bit test.** Given the first `k` bits, no efficient algorithm predicts bit `k+1` better than `1/2` plus a negligible term, for every `k`. Balanced zeros and ones is only a first-order statistic and proves nothing: the sequence `01010101…` is perfectly balanced and perfectly predictable, and the LCG in Question 4 is near-uniform over 16 values while being invertible from a single output.

**c) Where unpredictability is required, and one consequence.** Keys and session keys; signature nonces (ECDSA/DSA reuse of `k` leaks the private key); IVs and nonces (WEP's 24-bit IV reuse); salts; RSA primes. Consequence, using this sheet's own generator: a period-16 LCG offers 16 possible outputs, so a "16-bit" key generated that way is found by enumerating 16 candidates — key strength equals seed entropy, not bit length.

## Question 4 — Predictable Pseudorandom Numbers

`X_{n+1} = (5·X_n + 3) mod 16`, `X_0 = 2`.

**a) X1…X8.**

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| X_n | 13 | 4 | 7 | 6 | 1 | 8 | 11 | 10 |

Computations: `5·2+3 = 13`; `5·13+3 = 68 = 4 mod 16`; `5·4+3 = 23 = 7`; `5·7+3 = 38 = 6`; `5·6+3 = 33 = 1`; `5·1+3 = 8`; `5·8+3 = 43 = 11`; `5·11+3 = 58 = 10` (all computed). The sheet's `X3 = 7` matches.

**b) From `X3 = 7` to the next output.** Yes: `X4 = (5·7 + 3) mod 16 = 38 mod 16 = 6`. The parameters are public and the state is the output, so one observation determines the whole future — the generator is a function, not a secret.

**c) Period.** Continuing: `5, 12, 15, 14, 9, 0, 3, 2`. The cycle is `2, 13, 4, 7, 6, 1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3` then it returns to `2`, so the **period is 16** — maximal for `m = 16`, with every residue appearing exactly once. The Hull–Dobell conditions hold (`gcd(3,16) = 1`, `2 | 4`, `4 | 4`), which is why the cycle is single and full; a short cycle would make the generator even weaker, and a full one is still only 4 bits of state.

## Question 5 — Key Management

**a) Why the algorithm is not enough.** The algorithm is public and identical for everybody, so the key is the entire secret. Predictable generation, plaintext storage, a keylogger, a shared default certificate or a key generated by the CA each defeat a perfect cipher without touching its mathematics.

**b) Four design questions.** Where are keys generated; how are they generated; where are they stored; how are they revoked and replaced. (The lecture's list also asks how keys reach their storage and where they are used.)

**c) No shared secret.** Symmetric encryption presupposes the key, so sending a secret reduces to sending a secret key. Options: a different channel, a different time, or in person — all cumbersome, which is why the course moves to public key. Concretely: **Diffie–Hellman** lets both sides derive `g^{ab}` from public values, giving a shared key with no prior secret. The gap: unauthenticated DH is open to a man in the middle, so each side must verify the other's public value — which is exactly the problem certificates solve in lecture 6.

## Exam-Relevant Points

- Write both mode equations and say what each XOR achieves: `C_i = eK(P_i)` vs `C_i = eK(P_i ⊕ C_{i-1})`.
- CBC encryption is serial, decryption is parallel; CTR parallelises both.
- The IV is public but must be fresh, and for CBC unpredictable. Reuse leaks prefix equality.
- In ECB, repeated plaintext blocks produce repeated ciphertext blocks — the whole reason CBC exists.
- Next-bit test: balanced bits are not evidence of unpredictability; `01010101…` is the counterexample.
- An LCG's period bounds its state: period 16 means 4 bits of entropy, so the period is a security parameter, not a quality metric.
- DH gives a shared key without a shared secret, but not authentication.

## Connections

- [[block-cipher-modes]] — the mode definitions Q1 and Q2 exercise; the lecture's comparison slides are image-only, so this sheet is the course's own worked version.
- [[block-cipher]] — the substitution table is a miniature block cipher, and the question shows why a cipher alone is not a mode.
- [[random-number-generator]] — the taxonomy and the next-bit test behind Q3.
- [[advanced-it-security-lecture-5]] — slides 130–131 print the same LCG family, slide 136 lists the key-management questions.
- [[advanced-it-security-lecture-6]] — the answer to Q5c's gap: authenticated key distribution via certificates.
- [[advanced-it-security-exercise-5]] — the previous sheet's OTP and reuse algebra; `c1 ⊕ c2 = m1 ⊕ m2` is the same cancellation that makes a repeated CBC IV informative.
- `study/homework/advanced-it-security/advanced-it-security-exercise-06-solution.md` — the long-form worked solution.
- `study/homework/advanced-it-security/ecb_cbc_modes.py` — the runnable ECB/CBC implementation quoted above.

## Open Questions

- **The official PDF arrived on 2026-12-04 and confirms every answer.** `Exercise_6_with_solutions.pdf`
  carries a template header ("Sheet 7, 10. December") but its content is exactly sheet 6. It adds
  three classroom items the task sheet does not print: the `2,2,5,2`/`IV=3` instance (ECB
  `0,0,3,0`, CBC `11,15,2,6`), `(3x+5) mod 16`, and `(3x+5) mod 17`. All are recomputed in the
  solution note. One extra observation: `(3x+5) mod 16` has period **8**, unlike the maximal-period
  `(5x+3) mod 16` generator.
- **Q1c's table is textbook, not course-verified.** Slides 103–116 of the lecture deck (mode comparisons, OFB/CTR advantages) carry no text layer, so the course's own wording for OFB's parallelism is not in the ingested material.
- **Q5b asks for four questions; the lecture lists six.** Which four the marker expects is not stated in the ingested material.
- **The sheet gives no IV-generation rule** beyond "use IV = 0", so whether the course requires a random IV or accepts a counter is not stated.
