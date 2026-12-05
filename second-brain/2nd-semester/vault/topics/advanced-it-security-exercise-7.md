---
title: "Advanced IT Security — Exercise 7: RSA and Public-Key Cryptography"
tags: [topic, advanced-it-security, semester-2, exercise, cryptography, rsa]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[asymmetric-encryption]]", "[[advanced-it-security-lecture-6]]", "[[block-cipher]]"]
---

## One-line Summary

Five questions that turn public-key cryptography from a slogan into arithmetic: RSA key generation
with `p=11, q=17`, a low-exponent attack that recovers a plaintext without the private key, and the
reason real systems use RSA only to wrap a symmetric session key.

## Core Map

```text
Exercise Sheet 7 (discussion 10.12.2026)
├── Q1 symmetric vs public key
│   ├── shared secret vs public/private pair
│   ├── advantage: no pre-shared secret; disadvantage: cost
│   ├── "Bob's" public key still needs an authentic binding (MITM)
│   └── remaining problem: authenticated key distribution
├── Q2 one-way and trapdoor functions
│   ├── f(4) = 64 mod 33 = 31
│   ├── f(5) = 125 mod 33 = 26
│   └── RSA publishes (n,e), hides d and the factors; one-wayness ≠ scheme security
├── Q3 RSA with p=11, q=17, e=7, m=42
│   ├── n = 187, φ(n) = 160, gcd(7,160)=1
│   ├── d = 23 because 7·23 = 161 = 1 + 160
│   ├── public (187,7), private (187,23)
│   ├── c = 42^7 mod 187 = 15
│   └── m' = 15^23 mod 187 = 42
├── Q4 textbook RSA limitations
│   ├── deterministic: same plaintext → same ciphertext
│   ├── large n does not fix encoding, malleability or small messages
│   ├── key recovery vs one-message root extraction
│   └── hybrid encryption: RSA for the session key, symmetric for the data
└── Q5 low-exponent attack, n=187, e=3, c=27
    ├── c = m^3 mod 187
    ├── m^3 = 27 < 187, so no reduction happened
    └── m = cube_root(27) = 3, no private key needed
```

## Key Concepts at a Glance

| Page | What the sheet exercises |
|---|---|
| [[asymmetric-encryption]] | RSA key generation, encryption/decryption, the trapdoor and why raw RSA needs padding. |
| [[block-cipher]] | The symmetric primitive that hybrid encryption uses for the payload. |
| [[block-cipher-modes]] | Why deterministic encryption leaks equality, the same weakness as ECB at message level. |
| [[x509-certificate]] | The missing authentic binding in Q1(c). |
| [[cryptographic-hash-functions]] | One-wayness as a property, distinct from a secure encryption scheme. |
| [[unconditional-vs-conditional-security]] | RSA's security is computational, not information-theoretic. |

## Exercise Structure

**Q1** is the conceptual frame: symmetric encryption needs a shared secret, public-key encryption
needs an authentic public key. The attack in Q1(c) is the man in the middle: Mallory replaces
Bob's key with her own, and Alice's "confidential" message is confidential to Mallory. Q1(d) is
the point that public key changes the key-distribution problem into an authentication and
key-management problem.

**Q2** separates one-way functions from trapdoor one-way functions and computes
`f(x) = x^3 mod 33`: `4^3 = 64 = 2·33 + 31`, and `5^3 = 125 = 3·33 + 26`. RSA publishes `(n,e)`
and keeps `d` (equivalently the factors) secret; the trapdoor is `φ(n)`. Q2(d) warns that a hard
primitive does not automatically make a secure scheme: encoding, randomness and attack model are
separate design obligations.

**Q3** is the full RSA computation. `n = 187`, `φ(n) = 160`, `d = 23`; encryption gives 15 and
decryption returns 42. The worked square-and-multiply chain is `42^2 mod 187 = 81`,
`42^4 mod 187 = 16`, and `42^7 = 16·81·42 mod 187 = 15`.

**Q4** is the limitation analysis: textbook RSA is deterministic, malleable and vulnerable to
small-message attacks even with a large modulus. Brute-forcing `d` is a different attacker goal
from taking an integer root of one ciphertext. Hybrid encryption is the practical answer.

**Q5** is the attack. With `m^3 < n`, `c = m^3` is an equality over the integers, so `m = 3` is
recovered by a cube root. The countermeasure is randomized padding such as RSA-OAEP, which makes
the encoded message full-size and non-predictable; changing `e` alone does not make textbook RSA
secure.

## Exam-Relevant Points

1. **Public key removes the shared secret, not the authentication problem.** A public key with a
   name attached is not an identity.
2. **RSA's trapdoor is `φ(n)`/the factors, not `e`.** `e` is public; `d` is the secret.
3. **`d = e^{-1} mod φ(n)`** — for the exercise, `7·23 = 161 ≡ 1 (mod 160)`.
4. **Textbook RSA is deterministic and malleable.** Both properties are fatal for real message
   encryption; OAEP-style padding is the fix.
5. **The low-exponent attack needs `m^e < n`.** If the modulus is larger than `m^e`, the modular
   reduction never happens and the ciphertext is a perfect `e`-th power.
6. **Hybrid encryption is the standard composition:** public key for key establishment, symmetric
   encryption for data.

## Connections

- [[advanced-it-security-lecture-6]] — RSA, signatures, certificates and PKI.
- [[advanced-it-security-lecture-7]] — authentication, the other half of the key-binding problem.
- [[asymmetric-encryption]] — the Semester-1 RSA/ECC reference.
- [[x509-certificate]] — how a public key gets an authenticated identity.
- [[block-cipher-modes]] — the symmetric side of hybrid encryption.
- `study/homework/advanced-it-security/advanced-it-security-exercise-07-solution.md` — the full
  worked answers and the script output.

## Open Questions

- **The sheet does not name a padding scheme.** OAEP is the standard answer and is named in the
  solution, but the course material has not yet introduced it in the ingested slides.
- **Q2(b)'s function is a teaching example, not a secure one-way function.** `x^3 mod 33` is
  invertible by inspection on a small domain; the exercise does not claim it is one-way.
- **No official solution for sheet 7 is in `raw/` yet.** The answers are derived and checked by
  script; the discussion may add expected phrasing.