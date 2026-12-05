---
title: "Advanced IT Security — Exercise 6 Solution"
tags: [homework, advanced-it-security, semester-2, exercise, cryptography]
course: "Advanced IT Security"
source_count: 2
status: current
last_updated: 2026-12-04
prerequisites: ["[[block-cipher-modes]]", "[[random-number-generator]]"]
---

# Exercise Sheet 6 — Worked Solution

Discussion 03.12.2026, supervisor Emiliia Gelóczi. The official solution PDF
(`Exercise_6_with_solutions.pdf`) arrived on 2026-12-04 and is cross-checked below: every
printed answer agrees with the independent computation. Its header is a template error — it says
"Exercise Sheet 7, 10. December 2026", while the content is exactly sheet 6 (block modes, the
`1,1,4,1` instance, randomness, the `(5x+3) mod 16` LCG and key management). The PDF also adds
three classroom items that the task sheet does not print: Q3 (the `2,2,5,2`, `IV = 3` instance),
Q6 (`(3x+5) mod 16`) and Q7 (`(3x+5) mod 17`). Their answers are recomputed here as well.

The arithmetic is checked by `ecb_cbc_modes.py` (ECB/CBC) and by
`advanced-it-security-exercise-07.py` (both classroom ECB/CBC instances and all three LCGs).

The companion pages are [[advanced-it-security-exercise-6]] (the answer summary), [[block-cipher-modes]] and [[advanced-it-security-lecture-5]].

---

## Question 1 — Block Cipher Modes

### a) ECB versus CBC

ECB encrypts each block independently: `C_i = e_K(P_i)`. CBC XORs each plaintext block with the previous **ciphertext** block first: `C_i = e_K(P_i ⊕ C_{i-1})`, with `C_0 = IV`.

ECB reveals structure because the map `P ↦ C` is a fixed function of the key alone. Equal plaintext blocks give equal ciphertext blocks, so the ciphertext preserves the plaintext's repetition pattern — the classic "ECB penguin": the image outline survives because 16-byte tiles that are identical encrypt identically. CBC destroys this by making each block's input depend on everything encrypted before it, so the same plaintext block at two positions meets two different inputs.

### b) Purpose of the IV

The IV randomises the *first* block's input. Without it, two messages with the same first block under the same key produce the same first ciphertext block — CBC would then leak prefix equality exactly as ECB leaks block equality.

The IV does **not** have to be secret. It must be **unpredictable** (for CBC, unpredictable at encryption time; for CTR/OFB it must be a nonce, never reused under the same key). It travels in the clear, prepended to the ciphertext. What it must never be is *reused with the same key* for a fresh message — see (e).

### c) Dependencies and parallelism

| Mode | Encryption dependency | Decryption dependency | Encrypt in parallel | Decrypt in parallel |
|---|---|---|---|---|
| ECB | none | none | yes | yes |
| CBC | `C_{i-1}` needed → serial | only `C_{i-1}`, which is already available | no | yes |
| OFB | keystream block `i` needs block `i-1` → serial | keystream is regenerable, so yes | no | yes (precompute keystream) |
| CTR | none — counter blocks are independent | none | yes | yes |

Reading: ECB and CTR are fully parallel and fully random-access; CBC encryption is inherently serial (a pipeline of `i` sequential block cipher calls) though its decryption parallelises; OFB is serial on both sides but its keystream can be generated ahead.

Caveat on provenance: the lecture's own comparison slides (103–116) are image-only in the extracted text, so this table is standard textbook content, not transcribed from the deck.

---

## Question 2 — ECB and CBC on a 4-bit Block Cipher

The cipher is the substitution table

| x | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| eK(x) | 6 | 11 | 0 | 9 | 12 | 3 | 14 | 5 | 8 | 15 | 2 | 13 | 4 | 7 | 10 | 1 |

and it is a permutation of `0…15`, so decryption is the inverse table `dK`. Plaintext blocks `P1 = 1, P2 = 1, P3 = 4, P4 = 1`, `IV = 0`, all XOR on 4 bits.

Inverse table, for the decryption step: `dK(0)=2, dK(1)=15, dK(2)=10, dK(3)=5, dK(4)=12, dK(5)=7, dK(6)=0, dK(7)=13, dK(8)=8, dK(9)=3, dK(10)=14, dK(11)=1, dK(12)=4, dK(13)=11, dK(14)=6, dK(15)=9`.

### a) ECB

`C_i = eK(P_i)`, no chaining, no IV:

- `C1 = eK(1) = 11`
- `C2 = eK(1) = 11`
- `C3 = eK(4) = 12`
- `C4 = eK(1) = 11`

**Ciphertext: `11, 11, 12, 11`.**

### b) CBC

`C_i = eK(P_i ⊕ C_{i-1})` with `C_0 = IV = 0`:

| i | P_i | C_{i-1} | P_i ⊕ C_{i-1} | C_i = eK(·) |
|---|---|---|---|---|
| 1 | 1 (`0001`) | 0 (`0000`) | 1 (`0001`) | **11** (`1011`) |
| 2 | 1 (`0001`) | 11 (`1011`) | 10 (`1010`) | **2** (`0010`) |
| 3 | 4 (`0100`) | 2 (`0010`) | 6 (`0110`) | **14** (`1110`) |
| 4 | 1 (`0001`) | 14 (`1110`) | 15 (`1111`) | **1** (`0001`) |

**Ciphertext: `11, 2, 14, 1`.** Note `eK(10) = 2` — the table's `x = 10` column, which is where the second block's unexpected `2` comes from.

### c) CBC decryption

`P_i = dK(C_i) ⊕ C_{i-1}`:

| i | C_i | dK(C_i) | C_{i-1} | P_i |
|---|---|---|---|---|
| 1 | 11 (`1011`) | 1 (`0001`) | 0 (`0000`) | **1** |
| 2 | 2 (`0010`) | 10 (`1010`) | 11 (`1011`) | **1** |
| 3 | 14 (`1110`) | 6 (`0110`) | 2 (`0010`) | **4** |
| 4 | 1 (`0001`) | 15 (`1111`) | 14 (`1110`) | **1** |

Recovered `1, 1, 4, 1` — the original plaintext. The script asserts this and asserts the ECB round-trip too.

### d) Comparing the two ciphertexts

ECB: `11, 11, 12, 11`. CBC: `11, 2, 14, 1`.

In ECB the block `11` appears three times, exactly where the plaintext `1` appears three times. An attacker who does not know the key still learns the equality pattern: blocks 1, 2 and 4 are the same plaintext block, block 3 is different. In a structured message (a form, a session record, a repeated header) that is real information: it reveals structure, and it enables block replay and cut-and-paste of meaningful blocks at the application level.

In CBC all four ciphertext blocks differ even though the plaintext repeats, because `C1 ⊕ P2 ≠ C2 ⊕ P3 ≠ C3 ⊕ P4`. The repetition is hidden behind the chaining value. What CBC does *not* hide: identical messages under the same key with the same IV produce identical ciphertexts (deterministic encryption), and equal-length prefix equality is still observable if the IV repeats.

### e) IV purpose and IV reuse

Purpose: make encryption of the same plaintext under the same key non-deterministic, and make the first block's input unpredictable. Without a fresh, unpredictable IV, CBC degrades toward ECB for the first block and toward deterministic encryption overall.

If the same IV is reused for two messages under the same key:

- Identical first blocks give identical first ciphertext blocks: with `IV = 0`, plaintexts `[1, 4]` and `[1, 1]` both start with `C1 = eK(1) = 11` — the equality of the first blocks leaks, and the leak extends to the length of the shared prefix.
- More seriously, an attacker who can *choose* part of a plaintext next to a repeated IV gets a controlled differential: `P1 ⊕ P1'` is known, so `eK`'s inputs differ in a known way across two messages, which is the BEAST-style setup.
- The IV must therefore be random (or a counter) per encryption and shipped with the ciphertext.

### Script output (real run)

```
$ python3 study/homework/advanced-it-security/ecb_cbc_modes.py
substitution table eK:
  x          0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15
  eK(x)      6  11   0   9  12   3  14   5   8  15   2  13   4   7  10   1
eK is a permutation of 0..15: True

plaintext blocks: [1, 1, 4, 1]  IV = 0

ECB ct       [11 (1011), 11 (1011), 12 (1100), 11 (1011)]
ECB decrypt: [1, 1, 4, 1]

CBC encryption:
  P= 1 (0001) XOR C_prev= 0 (0000) -> x= 1 (0001) -> C=11 (1011)
  P= 1 (0001) XOR C_prev=11 (1011) -> x=10 (1010) -> C= 2 (0010)
  P= 4 (0100) XOR C_prev= 2 (0010) -> x= 6 (0110) -> C=14 (1110)
  P= 1 (0001) XOR C_prev=14 (1110) -> x=15 (1111) -> C= 1 (0001)
CBC ct       [11 (1011),  2 (0010), 14 (1110),  1 (0001)]

CBC decryption:
  C=11 (1011) -> d(C)= 1 (0001) XOR C_prev= 0 (0000) -> P= 1 (0001)
  C= 2 (0010) -> d(C)=10 (1010) XOR C_prev=11 (1011) -> P= 1 (0001)
  C=14 (1110) -> d(C)= 6 (0110) XOR C_prev= 2 (0010) -> P= 4 (0100)
  C= 1 (0001) -> d(C)=15 (1111) XOR C_prev=14 (1110) -> P= 1 (0001)
recovered    [ 1 (0001),  1 (0001),  4 (0100),  1 (0001)]

ECB round-trip ok: True
CBC round-trip ok: True
ECB != CBC:        True
repeated ciphertext blocks in ECB: [11] (plaintext has three 1s: 3)
repeated ciphertext blocks in CBC: []
```

The last two lines are the answer to part (d) in one shot: ECB shows exactly one value repeated (the block `11`, three times), CBC shows none.

---

## Question 3 — Random Numbers and CSPRNGs

### a) Physical source, PRNG, CSPRNG

- **Physical random source (TRNG).** Samples a non-deterministic physical process — thermal noise, ring-oscillator jitter, radioactive decay, disk timing, user input. Unpredictable in principle, but usually biased and slow, so it must be conditioned before use.
- **PRNG.** A deterministic algorithm with internal state, seeded once. Same seed ⇒ same output. Fast and unbounded in output, but its whole entropy is the seed, and its statistical quality says nothing about predictability. An LCG is the textbook example.
- **CSPRNG.** A PRNG whose output is computationally indistinguishable from random to any efficient adversary, including *given earlier output* (the next-bit test). Built to withstand state-compromise with forward secrecy after reseeding; NIST SP 800-90A's Hash_DRBG, HMAC_DRBG and CTR_DRBG are the standard constructions.

The distinction that matters: a PRNG is judged by *tests*, a CSPRNG is judged by *no efficient test exists*.

### b) The next-bit test

Given the first `k` bits of the output, no efficient algorithm predicts bit `k+1` with probability better than `1/2 + ε(k)` where `ε` is negligible. It must hold for every `k`, i.e. the generator cannot be "run forward" once you have seen enough of it. (Yao's theorem: passing the next-bit test is equivalent to passing every polynomial-time statistical test.)

Balanced zeros and ones is only a first-order statistic. Counterexample: `0101010101…` has exactly equal counts and is perfectly predictable. Likewise the LCG in Question 4 has a nearly uniform output distribution over 16 values while being trivially invertible. Frequency balance, chi-square and runs tests are all *tests*; a generator can be built to pass them and still be predictable — that is precisely what the lecture's Safari/V8 noise slides show for `Math.random`.

### c) Values that need unpredictable randomness, and one consequence

1. **Symmetric keys and session keys** (AES-256 keys, TLS session keys).
2. **Signature nonces** — ECDSA/DSA `k`. If `k` repeats or is guessable, the private key is recoverable from two signatures by solving a linear equation in the group.
3. Further examples: IVs and nonces (WEP's 24-bit IV reuse), salts for password hashing, RSA prime generation, password-reset tokens.

Consequence of poor randomness, made concrete with this sheet's own generator: an LCG with period 16 has **16 possible outputs**, so an attacker guesses a "16-bit-looking" key by enumerating 16 values. If the seed is a timestamp, the enumeration is even smaller. The strength of the key is the entropy of its *seed*, not the number of bits printed.

---

## Question 4 — Predictable Pseudorandom Numbers

`X_{n+1} = (5·X_n + 3) mod 16`, `X_0 = 2`.

### a) X1 … X8

| n | computation | X_n |
|---|---|---|
| 0 | given | 2 |
| 1 | `5·2 + 3 = 13` | 13 |
| 2 | `5·13 + 3 = 68`; `68 mod 16 = 4` | 4 |
| 3 | `5·4 + 3 = 23`; `23 mod 16 = 7` | 7 |
| 4 | `5·7 + 3 = 38`; `38 mod 16 = 6` | 6 |
| 5 | `5·6 + 3 = 33`; `33 mod 16 = 1` | 1 |
| 6 | `5·1 + 3 = 8` | 8 |
| 7 | `5·8 + 3 = 43`; `43 mod 16 = 11` | 11 |
| 8 | `5·11 + 3 = 58`; `58 mod 16 = 10` | 10 |

`X1…X8 = 13, 4, 7, 6, 1, 8, 11, 10` (computed). Note `X3 = 7`, which is the value the sheet hands you in part (b) — a consistency check on the recurrence.

### b) From `X3 = 7`, can the attacker predict the next output?

Yes, trivially. `a`, `c` and `m` are public (the algorithm is known — Kerckhoffs), so

`X4 = (5·7 + 3) mod 16 = 38 mod 16 = 6`

and every later value follows. There is no key and no secret state: the generator's state *is* its output, so one observation gives full prediction. With `a, c` unknown, three consecutive outputs determine them by solving `X_{n+1} - X_n = a·(X_n - X_{n-1})` over `Z_m` (when the difference is invertible), so even an unpublished LCG is not a secret.

### c) Period

Continuing the recurrence: `X9 = 5, X10 = 12, X11 = 15, X12 = 14, X13 = 9, X14 = 0, X15 = 3, X16 = 2 = X0`.

The full cycle is `2, 13, 4, 7, 6, 1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3` and then it repeats: **period 16**, the maximum possible for `m = 16`, and every residue appears exactly once (a single cycle, not several short ones).

That the period is maximal follows from the Hull–Dobell conditions, all satisfied here: `gcd(c, m) = gcd(3, 16) = 1`; every prime factor of `m` (only 2) divides `a − 1 = 4`; and since `4 | m`, `4 | (a − 1)`. Maximal period is still useless for cryptography: the period bounds the *number* of distinct values, so period 16 means 4 bits of state, whatever the output looks like.

---

## Question 5 — Key Management and Security

### a) Why a secure algorithm is not enough

Because the algorithm is public and identical for everyone; the only secret in the system is the key. If the key is generated predictably (Question 4), stored in a readable file, transmitted in the clear, logged, or never rotated, the attacker never attacks the cipher. Kerckhoffs' principle makes this structural rather than accidental: you *cannot* compensate with algorithm secrecy, so all security is concentrated in key handling.

Three concrete failure modes from the lecture: keys held in memory of a machine with a keylogger (slide 137); keys in an embedded device that ships with a non-unique default certificate or SSH host key (slide 141, the Censys finding); keys whose private half is generated by the CA, which destroys non-repudiation (the PKI lifecycle slide).

### b) Four questions for a key management design

Pick four of the lecture's six (slide 136): where are keys generated; how are they generated; where are they stored; how are they revoked and replaced. (The other two: how do keys get to where they are stored, and where are they actually used.)

A good answer names the *forcing* constraint for each: generation location decides non-repudiation; generation method decides entropy; storage decides the attacker's required access; revocation decides the blast radius of a compromise.

### c) Alice and Bob with no shared secret

The problem: symmetric encryption presupposes the key, so "send a secret" reduces to "send a secret key" — over the same channel you do not trust. The lecture's answer is that the problem is shifted (separate channel, later time, in person) but never removed: "all of this can be quite cumbersome and we would prefer to do without shared secrets."

One way to establish a shared key: **Diffie–Hellman key agreement** — both sides send `g^a` and `g^b` mod `p`, each computes `g^{ab}`, and an eavesdropper who sees both values faces the discrete logarithm problem. The result is a shared symmetric key with no prior secret.

The catch, and the reason lecture 6 exists: plain Diffie–Hellman is unauthenticated. An active attacker sits in the middle and runs one exchange with Alice and another with Bob, and both derive a key the attacker knows. So the mechanism only works once Alice can verify that `g^b` really came from Bob — which is what a certificate binds, and what the whole PKI machinery in the next lecture is for. Alternatives: a key distribution centre (a trusted third party that already shares a key with each side), or an out-of-band channel for a short authentication string.

---

## Arithmetic Check Summary

| Quantity | Value | How |
|---|---|---|
| ECB ciphertext | 11, 11, 12, 11 | table lookup, no chaining |
| CBC ciphertext | 11, 2, 14, 1 | `eK(P ⊕ C_prev)`, verified by script |
| CBC decryption | 1, 1, 4, 1 | `dK(C) ⊕ C_prev`, verified by script |
| `X1…X8` | 13, 4, 7, 6, 1, 8, 11, 10 | recomputed by hand and by script |
| LCG period | 16 (maximal, all residues once) | full cycle listed |
| `X4` from `X3 = 7` | 6 | `38 mod 16` |

---

## Official Solution Cross-Check (arrived 2026-12-04)

`Exercise_6_with_solutions.pdf` is the official answer set for this sheet, despite its header
reading "Exercise Sheet 7 / 10. December 2026". The header is a template error: every question in
the file belongs to sheet 6. The comparison below was recomputed independently, not transcribed.

| Item | Official answer | Recomputed | Verdict |
|---|---|---|---|
| Q1 ECB/CBC, IV, parallelism | ECB independent; CBC chains; IV not secret; ECB/CTR parallel, CBC encryption serial | same | agree |
| Q2 ECB on `1,1,4,1` | `11, 11, 12, 11` | `11, 11, 12, 11` | agree |
| Q2 CBC on `1,1,4,1`, `IV=0` | `11, 2, 14, 1` | `11, 2, 14, 1` | agree |
| Q2 CBC decryption | `1, 1, 4, 1` | `1, 1, 4, 1` | agree |
| Q3 classroom ECB/CBC on `2,2,5,2`, `IV=3` | ECB `0, 0, 3, 0`; CBC `11, 15, 2, 6` | identical | agree |
| Q4 physical/PRNG/CSPRNG, next-bit test, examples | as printed | same | agree |
| Q5 `X1…X8` for `(5x+3) mod 16` | `13, 4, 7, 6, 1, 8, 11, 10` | identical | agree |
| Q5 prediction from `X3=7` | `X4 = 6` | `6` | agree |
| Q5 period | `16` | `16` | agree |
| Q6 classroom `(3x+5) mod 16` | `11, 6, 7, 10, 3, 14, 15, 2` | identical | agree |
| Q7 classroom `(3x+5) mod 17` | `11, 4, 0, 5, 3, 14, 13, 10` | identical | agree |
| Q8 key management | algorithm alone insufficient; four design questions; in-person/trusted courier | same | agree |

Two facts worth recording rather than correcting:

- The classroom `(3x+5) mod 16` generator has period **8**, not 16: its sequence returns to
  `X0 = 2` at `X8`. The sheet does not ask for the period, so the official answer is not wrong,
  but it is a useful contrast to the maximal-period `(5x+3) mod 16` generator.
- The official Q1(b) says a CBC IV "normally needs to be unpredictable and unique"; the lecture
  states the requirement as random/unpredictable per message. Both agree that it is not secret.
