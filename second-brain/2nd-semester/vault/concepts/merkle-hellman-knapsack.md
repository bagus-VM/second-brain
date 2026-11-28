---
title: "Merkle–Hellman Knapsack Cryptosystem"
tags: [concept, advanced-it-security, semester-2, cryptography, public-key, cryptanalysis]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[asymmetric-encryption]]"]
---

## One-line Summary

Encrypt a bit string as the sum of a chosen subset of published weights; the subset-sum problem is hard in general but trivial if the weights are superincreasing, and hiding that order with one modular multiplication was Merkle and Hellman's 1978 public-key scheme — until Shamir and Brickell broke it.

## Core Intuition

RSA says: pick a hard problem, and use the fact that *you* know the factorisation. Merkle-Hellman says: pick a hard problem, and use the fact that *you* know a rearrangement of it that is easy. The hard problem is subset sum — given weights and a target, decide which weights add up to the target. The easy instance is a *superincreasing* sequence, where each weight is larger than the sum of all weights before it, so the greedy algorithm is forced: if the weight fits into the remaining target, it must be in the subset.

The public key is that easy sequence mangled by a modular multiplication, which is a bijection on `Z_m` and therefore hides the order. Anyone with the public key sees a set of weights and a number with no structure to exploit. Anyone holding the trapdoor — the modular multiplier `w` and the modulus `m` — undoes the multiplication modulo `m`, gets back to the superincreasing sequence, and reads the plaintext off greedily.

The lesson the deck spends its slide on is the outcome, not the mechanism: Merkle put a $100 bounty on the single-iteration cipher and $1000 on the multiple-iteration one. Adi Shamir broke the single iteration; Merkle paid. Merkle published the multiple-iteration version; Ernest Brickell broke that; Merkle paid again. This is the textbook case of a trapdoor that *looks* one-way and is not — the modular structure that hides the sequence is itself the handle an attacker pulls.

## Formal Definition / Statement

**Subset sum (knapsack) problem.** Given weights `w_1, …, w_n` and a target `s`, find `x_i ∈ {0,1}` with `Σ x_i w_i = s`. Stated by the deck as "selecting a number of objects with given weights from a large set, such that the sum of the weights equals a given weight". It is NP-complete in general.

**Superincreasing sequence.** A sequence with `w_i > Σ_{j<i} w_j` for every `i`. Greedy solves it in `O(n)`: scan from the largest down, take `w_i` iff `w_i <= s`, subtract.

**The scheme (standard construction — the deck states only that easy cases serve as the trapdoor, not the construction itself).** Private key: superincreasing `(w_1,…,w_n)`, modulus `m > Σ w_i`, multiplier `W` with `gcd(W, m) = 1`. Public key: `b_i = W · w_i mod m`. Encrypt bit vector `x`: `c = Σ x_i b_i`. Decrypt: `c' = W^{-1} c mod m`, then greedy on the `w_i`.

**Correctness.** `c' = Σ x_i w_i mod m`, and since `Σ x_i w_i ≤ Σ w_i < m`, no wraparound occurs, so the greedy pass on `c'` returns exactly `x`.

**Provenance.** Ralph Merkle and Martin Hellman, *Hiding Information and Signatures in Trapdoor Knapsacks*, IEEE Trans. Information Theory 24(5), 1978, pp. 525–530.

## Key Properties

- **Encryption is a sum, decryption is a greedy scan.** No exponentiation, no per-bit operations — the cheapest public-key scheme ever proposed, which is why it was attractive.
- **Ciphertext expansion is severe.** `n` message bits become about `log2(Σ w_i)`, i.e. roughly `n + log2 n` bits, but the weights themselves are `n` numbers of that size — the public key is huge.
- **It is multiplicative-insecure by construction.** The cipher is linear over the integers, so subset relations between ciphertexts leak relations between plaintexts; the same class of weakness as textbook RSA's homomorphism.
- **One modular multiplier is not enough hiding.** Shamir's attack recovers the superincreasing structure from the public key; multiple iterations add layers of the same transformation and fall to Brickell's lattice-based attack.
- **Status: historical.** The deck presents it as the cautionary example that motivates the shift to RSA and elliptic curves, not as a usable scheme.
- **The name of the problem survives.** "Knapsack" remains the standard teaching instance for NP-hardness used in cryptography, and lattice reduction (LLL) — the tool that killed it — is now the basis of post-quantum schemes.

## Worked Example

The classic instance, recomputed here. Private superincreasing key `(2, 3, 7, 14, 30, 57, 120, 251)`; check: `2+3+7+14+30+57+120 = 233 < 251`, and the total `484 < m = 491`. Multiplier `W = 41`, so `W^{-1} = 12 mod 491` (since `41·12 = 492 = 1 mod 491`).

**Public key** `b_i = 41·w_i mod 491`:

    (82, 123, 287, 83, 248, 373, 10, 471)

**Encrypt** plaintext bits `(0,1,1,0,0,0,0,1)`: sum the selected weights

    c = 123 + 287 + 471 = 881

**Decrypt.** Multiply by the trapdoor:

    c' = 881 · 12 mod 491 = 10572 mod 491 = 261

Greedy on the private sequence: `251 <= 261` → bit 8 = 1, remainder `10`; `120, 57, 30, 14` all exceed 10; `7 <= 10` → bit 3 = 1, remainder `3`; `3 <= 3` → bit 2 = 1, remainder `0`. Recovered `(0,1,1,0,0,0,0,1)` — exact match, remainder zero.

Now the attacker's view: eight public weights around 500 and one integer 881. The number of subsets is `2^8 = 256`, so brute force is trivial at this size; the security claim only ever held for `n` in the hundreds. At that size, Shamir's method — not enumeration — was what broke it.

## Common Pitfalls

- **Calling a knapsack scheme "NP-complete, therefore secure".** The scheme lives in a *dense* subset of instances created by a modular transformation of an easy one; NP-hardness says nothing about that subset. This is the deck's implicit point.
- **Forgetting `m > Σ w_i`.** If the sum can exceed the modulus, the ciphertext wraps and decryption recovers the wrong bits.
- **Confusing the two sequences.** The superincreasing sequence is secret; the public key is its image under multiplication by `W`. Publishing the superincreasing one hands over the plaintext.
- **Reusing a knapsack for signatures.** Merkle-Hellman also signed; the same structure that makes the cipher linear makes the signature forgeable by solving a subset-sum on the public key.
- **Assuming "broken" means "useless as an exam topic".** The exam's likely question is exactly why it broke — trapdoor structure is visible through the modular map.

## Connections

- [[elliptic-curve-cryptography]] — the next public-key family in the same deck; both are "hard problem" constructions, but ECDLP has no known structural attack.
- [[asymmetric-encryption]] — the RSA/DH baseline that replaced the knapsack and its `O(n)` key count argument.
- [[advanced-it-security-lecture-6]] — slide 32, the only knapsack slide in the deck.
- [[symmetric-encryption]] — the shared-key problem the knapsack was meant to solve.
- [[cryptographic-security-games]] — "a reduction to an NP-hard problem" is not a security proof; the game definition is what a proof must target.

## Open Questions

- The deck gives no dates for Shamir's and Brickell's attacks, and no detail on *how* the public key is inverted. Whether the exam expects the LLL/lattice idea or only the outcome is not stated in the ingested material.
- The deck's slide carries a subtitle naming Diffie alongside Merkle and Hellman; whether it is one slide from a shared "public-key history" sequence is not clear from the extract.
- The construction (superincreasing key, `m`, `W`) is not printed on slide 32 — only the problem and the reward story are. Whether the exam asks for the construction is not stated in the ingested material.
