---
title: "Advanced IT Security — Exercise 3 Solutions"
tags: [homework, advanced-it-security, semester-2, exercise, cryptography]
course: "Advanced IT Security"
source_count: 2
status: current
last_updated: 2026-11-14
prerequisites: ["[[advanced-it-security-lecture-2]]", "[[advanced-it-security-lecture-3]]"]
---

# Exercise 3 — Hash Functions and Symmetric Cryptography

Sources: `raw/lectures/Advanced IT Security/Ubung/Advanced_IT_Sec_Exercise_3.pdf` and the official `Exercise_3_with_solutions.pdf`. The sheet gives the discussion date as 12 November 2026. The official solutions agree with the answers below for the questions that appear in the exercise sheet.

## Question 1 — Cryptographic Hash Functions

### 1(a) CRC versus cryptographic hash

A cyclic redundancy check is designed to catch accidental transmission errors, not an adversary. It is not keyed, and an attacker who changes a message can compute the matching CRC for the changed message. A cryptographic hash is also publicly computable, but is designed to make security-relevant tasks—such as finding a pre-image or a collision—computationally hard. A CRC is therefore not a defense against malicious modification.

### 1(b) Why collisions must exist

A hash maps arbitrarily many possible inputs to a fixed finite set of outputs. By the pigeonhole principle, different inputs must share an output. Collision resistance does not mean collisions do not exist; it means an attacker cannot feasibly find one.

### 1(c) Work estimates

For an ideal `n`-bit hash, pre-image search costs about `2^n`, while a generic birthday collision search costs about `2^(n/2)`:

| Digest length | Pre-image of a specified digest | Any collision (birthday estimate) |
|---:|---:|---:|
| 64 bits | `2^64` attempts | about `2^32` messages |
| 128 bits | `2^128` attempts | about `2^64` messages |

These are order-of-magnitude complexities, not exact thresholds for a stated success probability. The official solution uses the same estimates.

## Question 2 — Symmetric Cryptography

### 2(a) Encryption and decryption

In symmetric encryption, the communicating parties use the same shared secret key `K`. In the lecture's notation:

```text
c = e_K(m)       m = d_K(c)       d_K(e_K(m)) = m
```

The key must remain secret for confidentiality.

### 2(b) Interception and key compromise

A secure cipher should prevent an attacker without `K` from learning the plaintext content from ciphertext. It may still reveal metadata such as message length, timing or endpoints. An attacker who controls the channel can delete, block or delay ciphertexts; encryption alone does not provide availability. If the attacker obtains `K`, they can decrypt ciphertexts under that key and produce ciphertexts of their own, so confidentiality is compromised.

### 2(c) Alice → Bob → Charlie

With `K_AB` shared by Alice and Bob, and `K_BC` shared by Bob and Charlie:

```text
Alice:   c1 = e_KAB(m)
Bob:     m  = d_KAB(c1)
Bob:     c2 = e_KBC(m)
Charlie: m  = d_KBC(c2)
```

Bob can read the plaintext because he decrypts the first leg before encrypting the second. For end-to-end confidentiality, Alice and Charlie need a key `K_AC` that Bob does not know: Alice sends `e_KAC(m)`, and Charlie decrypts it. Bob can relay the ciphertext without seeing `m`; the parties still need a secure way to establish `K_AC`.

## Extra Material in the Official Solution PDF

The official file contains questions that are **not printed in the exercise sheet PDF**. They are preserved here as extra practice, not silently treated as assigned tasks.

- **Hash and MAC.** Publishing `h(m)` beside `m` does not authenticate a sender: an attacker can replace both with `m'` and `h(m')`. A MAC uses a shared secret key, so an attacker without the key cannot compute a valid tag for a modified message. If the key is compromised, the attacker can generate valid tags and the guarantee is lost. The solution PDF also notes that a hash published on the same compromised website as an application can be replaced together with the application; use a digitally signed digest or a trusted independent channel.
- **8-bit XOR example.** The solution gives `m=10110110₂`, `K=01101101₂`. Then `c=m⊕K=11011011₂`, and `c⊕K=10110110₂` recovers the plaintext. There are `2^8=256` possible keys. Reusing the same XOR key gives `c₁⊕c₂=m₁⊕m₂`, exposing a relationship between plaintexts; a one-time pad requires a random key at least as long as the message and used once.
- **Security by obscurity.** Hiding an algorithm's design is not a sound security basis. The algorithm should withstand public analysis; the secret key, not the algorithm, is what must remain confidential (Kerckhoffs's principle).

The provenance mismatch matters: these extra questions are answered in `Exercise_3_with_solutions.pdf` but are absent from `Advanced_IT_Sec_Exercise_3.pdf`. The source does not explain why the solution file contains the extras.

## Connections

- [[advanced-it-security-exercise-3]] — the topic overview and exam map.
- [[cryptographic-hash-functions]] and [[birthday-bound]] — the hash properties and complexity estimates.
- [[mdc-vs-mac]] — why a public hash cannot authenticate and how a keyed MAC differs.
- [[one-time-pad]] — the XOR example and the consequence of key reuse.
- [[symmetric-encryption]] — shared-key encryption; this canonical concept page is in Semester 1.

## Open Questions

- The exercise sheet gives no submission deadline or channel.
- The official solution PDF contains extra questions not in the sheet; their assignment status is not stated.
- The sheet asks for approximate attempts but does not fix a success-probability convention or a hash rate.
