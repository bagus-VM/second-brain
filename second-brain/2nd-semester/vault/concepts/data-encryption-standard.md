---
title: "Data Encryption Standard (DES) and Multiple Encryption"
tags: [concept, advanced-it-security, semester-2, cryptography]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[block-cipher]]"]
---

## One-line Summary
DES is a Feistel block cipher; because "DES is not a group", applying it several times under different keys (2DES/2, 3DES/2, 3DES/3) strengthens it, but the two-key forms are weaker than their key length suggests — 2DES/2 falls to meet-in-the-middle at about 2^56 work.

## Core Intuition
DES alone is one key-indexed permutation, and its short key makes brute force a concern. The natural fix is to apply DES several times under several keys. That only works if composing two DES applications is genuinely different from one DES application — and the deck's key statement is that it is: "DES is not a group". A group would collapse, so `eK2(eK1(P))` could always be rewritten as `eK(P)` for some single equivalent key, and the extra key would buy nothing. It does not collapse, so multiple encryption is real. But composition has a hidden cost, and the deck flags it on the 2DES/2 slide: meeting in the middle. If you encrypt for the first key forward and decrypt for the last key backward, the two computations meet in the middle, and a stored table of one side finds the pair for far less than the whole key space. Doubling the key therefore does not double the security — the honest count is the meet-in-the-middle cost, not `2^112`.

## Formal Definition / Statement
Slides 119-122, in the deck's own wording:

- **"DES is not a group."** "No two encryptions are the same as a single one: `eK(P) != eK1(eK2(P))`."
- "We can use multiple DES. Take X keys and apply DES y times: 2DES/2, 3DES/2, 3DES/3."
- "We can effectively extend the length of encryption keys using existing DES."
- **3DES/2** (two keys, EDE — encrypt/decrypt/encrypt): `C = eK1(dK2(eK1(P)))` and `P = dK1(eK2(dK1(C)))`.
- "Using two keys to extend the key length to 112 bits, making DES much more secure against brute-force attacks."
- **Notes on 2DES/2:** "2DES/2 uses just as many keys as 3DES/2, extending the key length to 112"; "However, 2DES/2 is vulnerable to the meet-in-the-middle attack."

**Computed, from the slide's own figures:**

- The "112 bits" figure means each DES key contributes 56 bits, so two keys span `2^56 * 2^56 = 2^112` key *pairs*. The deck says "112 bits"; the 56 is implied by the arithmetic, and DES's 56-bit key size is not printed in this segment.
- **Meet-in-the-middle on 2DES/2**, where `C = eK2(eK1(P))`: compute `eK1(P)` for every candidate `K1` (about `2^56` encryptions) and store the results (about `2^56` entries); then compute `dK2(C)` for every candidate `K2` (about `2^56` decryptions) and look for a match. Total time is on the order of `2^57` block operations and storage on the order of `2^56`. So 2DES/2 gives roughly `2^56`-to-`2^57` security, not the `2^112` its key length advertises — "doubling the key does not double the security".
- **Why 3DES/2 is not hit the same way:** with `C = eK1(dK2(eK1(P)))` the first key `K1` is used twice, so a naive two-sided meet-in-the-middle does not split cleanly into a forward half and a backward half, and the deck accordingly treats 3DES/2 as giving the full 112-bit strength. The `2^56` count above is a *computed* consequence of the standard attack; the deck quantifies only the key length, not the attack.

## Key Properties
- **DES is not a group — the reason multiple encryption exists.** The slide spells out the inequality `eK(P) != eK1(eK2(P))`; if DES *were* a group, `eK1(eK2(P))` would equal some single-key encryption and the extra keys would be pointless.
- **Two keys, three applications (EDE).** 3DES/2 uses `eK1(dK2(eK1(P)))`; the middle *decryption* under `K2` is there so that setting `K1 = K2` degrades gracefully to single DES, not as a security feature in itself.
- **Key length is not security.** The slide's phrase "extend the key length to 112 bits" describes the key *space*; meet-in-the-middle is the reminder that the *effective* security is set by the best attack, and for 2DES/2 that is `2^56`, not `2^112`.
- **Meet-in-the-middle is time *and* memory.** The `2^56` table is as much a constraint as the `2^56` encryptions; the deck does not state the memory requirement, but it is half the cost.
- **DES's round structure is the Feistel network.** `Li = Ri-1`, `Ri = (Li-1 XOR F(Ri-1, Ki))` ([[block-cipher]]). Because the left half is passed through unchanged, the decryption round uses the *same* `F` with the subkeys in reverse order — which is why `dK` above can be implemented with the same circuit as `eK`. This is why 3DES's "encrypt/decrypt/encrypt" and its inverse "decrypt/encrypt/decrypt" are both cheap.
- **2DES/2 and 3DES/2 use the same number of keys.** The deck calls this out explicitly: the security difference comes entirely from how the keys are *used*, not from how many there are.

## Worked Example
The two schemes as the deck frames them, with the computed attack cost added:

| Scheme | Definition | Nominal key bits | Computed effective security |
|---|---|---:|---|
| 2DES/2 | `C = eK2(eK1(P))` | 112 | about `2^56` (meet-in-the-middle) |
| 3DES/2 | `C = eK1(dK2(eK1(P)))` | 112 | about `2^112` (no clean forward/backward split) |
| 3DES/3 | apply DES three times, three keys | deck states keys, not level | not stated in the ingested material |

The 2DES/2 row is the lesson. Take `P`, guess `K1`, encrypt to `X = eK1(P)`; guess `K2`, decrypt the observed `C` to `Y = dK2(C)`. Find `X = Y` and you have both keys — the forward and backward searches meet in the middle after about `2^56` guesses each rather than `2^112` total. That is why the deck pairs "2DES/2 uses just as many keys as 3DES/2" with "2DES/2 is vulnerable to the meet-in-the-middle attack": the key count is identical, the security is not.

## Common Pitfalls
- **Believing 2DES/2 gives 112-bit security.** It does not: meet-in-the-middle brings it to about `2^56`, which is why nobody uses 2DES/2.
- **Concluding "DES is a group".** The deck's slide says the exact opposite; the inequality `eK(P) != eK1(eK2(P))` is the premise that makes multiple encryption worth doing.
- **Thinking three applications triple the security.** 3DES/2 is named at 112 bits, not 168; the deck never claims 3 * 56, and 3DES/3's level is not stated in this segment.
- **Forgetting meet-in-the-middle needs storage.** A `2^56`-entry table is a real cost; the attack is bounded by memory as well as time.
- **Reading the EDE middle decryption as a weakness.** `dK2` in the middle is a compatibility device (so `K1 = K2` gives single DES), not a security hole.
- **Assuming DES's key and block sizes are in this deck.** They are not printed here; the 64-bit block follows only from slide 101's list of typical sizes, and the 56-bit key only from the "112 bits" claim.

## Connections
- [[block-cipher]] — the Feistel round structure and the block-cipher context this page builds on.
- [[birthday-bound]] — the other "the count is not what the length suggests" result in the course; meet-in-the-middle is not the birthday bound, but both show that effective security follows the best attack, not the parameter length.
- [[symmetric-encryption]] — a Semester-1 page covering the shared-key model and symmetric primitives; this deck supplies the DES-specific multiple-encryption arithmetic that page does not carry.
- [[aes]] — a Semester-1 page; AES is DES's successor, and the deck lists both as block ciphers without detailing either.
- [[advanced-it-security-lecture-3]] — where block and stream ciphers were first separated.
- [[advanced-it-security-lecture-4]] — the deck this page is drawn from.

## Open Questions
- DES's key length (56 bits) and block size (64 bits) are not printed in this slide segment; only the "112 bits" claim implies the 56.
- 3DES/3's effective security level is not stated, even though the deck names the scheme.
- The meet-in-the-middle cost is described by name but not quantified in the deck; the `2^56` figures here are computed.
- Whether the course treats DES as obsolete (the deck does not say so) or discusses its replacement by AES is not stated in the ingested material.
