---
title: "Advanced IT Security — Exercise 7 Solution"
tags: [homework, advanced-it-security, semester-2, exercise, cryptography, rsa]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[asymmetric-encryption]]", "[[block-cipher]]", "[[block-cipher-modes]]"]
---

# Exercise Sheet 7 — Worked Solution

Discussion 10.12.2026, supervisor Emiliia Gelóczi. All arithmetic is recomputed by
`advanced-it-security-exercise-07.py` in this folder; the output is recorded in
`output-advanced-it-security-exercise-07.txt`.

The companion pages are [[advanced-it-security-exercise-7]] (overview),
[[asymmetric-encryption]] (Semester 1) and [[advanced-it-security-lecture-6]].

---

## Question 1 — Symmetric vs Public-Key Cryptography

**a) The fundamental difference.** Symmetric encryption uses one shared secret key for both
encryption and decryption; public-key encryption uses a key pair, where the public key can be
distributed openly and the private key stays with its owner. For Alice to send a confidential message
to Bob:

- symmetric: Alice and Bob must both possess the same secret key `K`; Alice computes `C = E_K(M)`.
- public key: Alice needs **Bob's public key** `pk_B`; Bob decrypts with **his private key**
  `sk_B`. Alice does not need a private key for confidentiality, and Bob's private key never leaves
  him.

**b) One advantage and one disadvantage.** Public-key encryption removes the need to transport a
shared secret over a secure channel before communicating, which is the central key-distribution
advantage. Its disadvantage is cost: public-key operations are orders of magnitude slower and have
size restrictions, so they are unsuitable for bulk data.

**c) A public key labelled "Bob" is not enough.** Confidentiality is with respect to the holder of
the matching private key, not with respect to the name on the key. If Mallory substitutes her own
public key and Alice encrypts to it, Mallory decrypts the message. This is the man-in-the-middle
attack; the missing property is **authentic binding** of key to identity, which is what
certificates and fingerprints provide.

**d) What remains.** The key-distribution problem is transformed, not eliminated. Alice and Bob no
langer need a shared secret, but they still need authenticated public keys and a way to validate,
revoke and replace them. Public-key encryption also does not provide integrity or sender
authentication by itself.

## Question 2 — One-Way and Trapdoor Functions

**a) Definitions.** A one-way function is easy to compute on every input and hard to invert on a
random image: given `y = f(x)`, finding any `x'` with `f(x') = y` is computationally infeasible.
A trapdoor one-way function is one-way unless a secret trapdoor is known; with the trapdoor,
inversion is easy.

**b) `f(x) = x^3 mod 33`:**

```
f(4) = 4^3 mod 33 = 64 mod 33 = 64 − 33 = 31
f(5) = 5^3 mod 33 = 125 mod 33 = 125 − 3·33 = 26.
```

**c) RSA publication and trapdoor.** Published: the modulus `n = p q` and public exponent `e`. Kept
secret: the private exponent `d`, and equivalently the factors `p`, `q` (and `φ(n)`). The trapdoor
is knowledge of `φ(n)` — or of the factors — which makes computing `d = e^{-1} mod φ(n)` easy.
Without it, recovering `d` from `(n,e)` is believed to require factoring `n`.

**d) One-wayness is not a security proof.** An encryption scheme must hide partial information,
resist chosen-plaintext and chosen-ciphertext attacks, and use a message encoding that does not
leak structure. A one-way permutation used raw is deterministic, so equal plaintexts give equal
ciphertexts; it can also be malleable and can leak the message when the message space is small.
The function is a primitive, not the scheme.

## Question 3 — RSA Key Generation, Encryption and Decryption

Given `p = 11`, `q = 17`, `e = 7`, `m = 42`.

**a) Modulus and totient:**

```
n = p·q = 11·17 = 187
φ(n) = (p−1)(q−1) = 10·16 = 160.
```

**b) Validity of `e` and the private exponent:** `gcd(7, 160) = 1`, so `e` is valid. Extended
Euclid gives `d = 23`, because `7·23 = 161 = 1 + 160`, i.e. `e·d ≡ 1 (mod 160)`.

**c) Keys:** public `(n, e) = (187, 7)`; private `(n, d) = (187, 23)`.

**d) Encryption:** `c = m^e mod n = 42^7 mod 187 = 15`. Modular exponentiation is square-and-
multiply: `42^2 = 81`, `42^4 = 81^2 mod 187 = 16`, so `42^7 = 42^4·42^2·42 = 16·81·42 mod 187 = 15`.

**e) Decryption:** `m' = c^d mod n = 15^23 mod 187 = 42`, the original message. The script asserts
both directions.

## Question 4 — Security Limitations of Textbook RSA

**a) Determinism.** Textbook RSA has no randomness: `c = m^e mod n` is a function of `(n,e,m)`
alone. The same plaintext under the same key always yields the same ciphertext, so an attacker can
recognize repeated messages, compare ciphertexts, and — when the plaintext space is small — encrypt
candidate messages and match them against the observed ciphertext.

**b) A large modulus does not fix the encoding.** Factoring hardness protects `d`, not the message
format. A large `n` still leaves deterministic encryption, malleability
(`E(m1)·E(m2) = E(m1·m2)`), and the low-exponent/small-message attack of Question 5. Real RSA uses
randomized, structured padding (OAEP for encryption) precisely to remove these properties.

**c) Brute-forcing the private key vs exploiting a small plaintext.** The first attacker tries to
recover `d` (or factor `n`) and reads *every* message; the cost is the factoring/key-search cost.
The second attacker never touches the key: if `m^e < n`, the ciphertext is just the integer `m^e`,
so taking the `e`-th root recovers this message. The goal differs — long-term key compromise versus
one plaintext — and so does the method — factoring versus integer root extraction.

**d) Hybrid encryption.** Public-key operations are slow and can only process short inputs, while
symmetric ciphers are fast and handle arbitrary streams. Applications therefore generate a fresh
symmetric session key, encrypt the data with it, and encrypt only that key with RSA. This combines
public-key key distribution with symmetric throughput, and it limits the amount of data exposed to
one RSA key.

## Question 5 — Breaking a Simplified RSA Encryption

Given `n = 187`, `e = 3`, `c = 27`.

**a) Encryption equation:** `c = m^3 mod 187`.

**b) Recovery when `m^3 < n`:** the modular reduction never happens, so `m^3 = 27` over the
integers. The cube root is `m = 3`; `3^3 = 27 < 187`. No private key is needed.

**c) Why the condition matters, and the countermeasure:** `c = m^e mod n` reduces only when
`m^e ≥ n`. If `m^e < n`, `c` is literally `m^e`, and a public integer root breaks the scheme in
polynomial time. The countermeasure is randomized padding that maps the message to a full-size
representative before exponentiation (RSA-OAEP), so the encoded value is not a small perfect
`e`-th power.

**d) Changing `e` alone is not enough.** A larger `e` makes the direct root attack less likely for
the same small `m`, but it does not remove determinism, malleability, common-modulus or
chosen-ciphertext weaknesses, and a small message can still be brute-forced by encrypting
candidates. Security comes from the padding scheme and the protocol, not from the exponent.