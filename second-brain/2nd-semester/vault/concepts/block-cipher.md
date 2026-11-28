---
title: "Block Ciphers"
tags: [concept, advanced-it-security, semester-2, cryptography]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[symmetric-encryption]]", "[[one-time-pad]]"]
---

## One-line Summary
A block cipher is a key-indexed, invertible permutation on fixed-length blocks of 64, 128 or 256 bits; it is designed to resist known attacks such as differential and linear cryptanalysis, but it carries no provable security.

## Core Intuition
A stream cipher protects a message one unit at a time by XORing it with a fresh keystream byte (see [[one-time-pad]]). A block cipher works the other way round: it swallows a whole fixed-size chunk at once and returns a chunk of the same size, using one secret permutation selected by the key. The same key always maps the same input block to the same output block, so the block size is an interface promise rather than a security feature — the security has to come from how hard the permutation is to invert or to distinguish from a random permutation without the key. The deck's answer is the *product cipher*: build one strong permutation by composing many weak, simple steps whose weaknesses cancel because each step protects against a different kind of analysis. Because no block cipher has a proof of security of the kind the one-time pad enjoys, its whole standing rests on the accumulated effort of cryptanalysts who have tried and failed to break it; "designed to resist known attacks" is a statement about design intent and track record, not a theorem.

## Formal Definition / Statement
Slide 101 "Block Ciphers" states the whole picture in five lines:

- **Algorithms:** AES (Rijndael), DES, 3DES, ...
- **Typical block sizes:** 64, 128, 256 bits
- **No provable security**
- **Algorithms designed to resist known attacks:** e.g. differential & linear cryptanalysis
- **Remark:** the integer factorisation problem, the discrete logarithm problem or the elliptic-curve discrete logarithm problem can be "solved" by quantum computers

**The quantum remark is about public-key mathematics, not about block ciphers.** Integer factorisation underlies RSA; the discrete logarithm problem underlies Diffie-Hellman and DSA; the elliptic-curve discrete logarithm problem underlies elliptic-curve cryptography. Those are *asymmetric* problems, and it is Shor's algorithm that "solves" them on a large quantum computer. AES, DES and 3DES are symmetric block ciphers: nothing in this deck claims a quantum algorithm breaks them, and the standard symmetric speed-up (Grover's algorithm, a square-root saving) is not mentioned anywhere in the ingested slides. Reading slide 101's remark as "block ciphers fall to quantum computers" is the single easiest mistake to make on this slide.

**Product ciphers** (slide 117): "A product cipher or composite cipher is built from simple operations offering complementary protection." The deck's example is a **substitution-permutation network**:

- **S-Boxes confuse input bits.**
- **P-Boxes diffuse bits across S-box inputs.**

**Completeness and avalanche** (slide 118), the deck's "important properties" of a product cipher:

- **Completeness (dependence):** each output bit depends on every input bit.
- **Avalanche effect:** flipping one input bit changes approximately half the output bits.

**Feistel ciphers** (slide 123), the round structure of DES:

- `Li = Ri-1`
- `Ri = (Li-1 XOR F(Ri-1, Ki))`

## Key Properties
- **A fixed block size is a contract, not a security parameter.** The deck lists 64, 128 and 256 bits as typical; a message longer than one block cannot be handled by the cipher alone and needs a mode ([[block-cipher-modes]]).
- **No provable security.** Unlike the one-time pad, whose guarantee follows from information theory ([[one-time-pad]]), a block cipher's claim is *conditional*: it holds only as long as no one finds an attack ([[unconditional-vs-conditional-security]]).
- **Designed against known cryptanalysis.** Differential and linear cryptanalysis are the two named attacks the design is meant to resist; the deck names them without defining them.
- **Confusion and diffusion.** The S-boxes confuse (make the relation between key and ciphertext non-linear and illegible); the P-boxes diffuse (spread each input bit's influence across the block). The pair is what destroys the input/output structure an attacker could otherwise exploit.
- **Completeness and avalanche quantify the mixing.** After enough rounds every output bit depends on every input bit, and a one-bit input change flips about half the output bits — so to anyone without the key the cipher looks like a random permutation.
- **The Feistel trick.** In the round equations above only the left half passes through unchanged (`Li = Ri-1`); the same circuit can both encrypt and decrypt, which is why DES hardware is cheap. See [[data-encryption-standard]].
- **AES is the modern instance.** AES (Rijndael) is the block cipher the deck names first; its full description lives on the existing Semester-1 page and is not re-derived here.

## Worked Example
A single Feistel round, computed on two 4-bit halves. Take `L0 = 1010`, `R0 = 0011`, and suppose the round function returns `F(R0, K0) = 0110`.

- `L1 = R0 = 0011`
- `R1 = L0 XOR F(R0, K0) = 1010 XOR 0110 = 1100`

So the round maps the 8-bit state `1010 0011` to `0011 1100`. The defining feature is visible in the arithmetic: `R0` is copied into the left half unchanged and is the only input to `F`, so feeding the output backwards through the identical round with the same subkey returns the input. That is the source of the "same circuit for encryption and decryption" property.

The avalanche claim is the same idea one layer up: change a single bit of `L0` (say `1010` to `1011`) and, after a full multi-round cipher, roughly half the output bits change, because every round both copies and mixes the halves. The deck states this as a property, without a worked number.

## Common Pitfalls
- **Reading slide 101's quantum remark as a threat to block ciphers.** It is about integer factorisation and discrete logarithms — public-key mathematics broken by Shor's algorithm. AES and DES are symmetric, and the deck never claims a quantum break of them.
- **Treating "no provable security" as "not secure".** It means there is no proof of the information-theoretic kind; the security is a conditional claim resting on the failure of published cryptanalysis so far.
- **Using a block cipher on a multi-block message without a mode.** The cipher alone handles one block; naive block-by-block use leaks structure ([[block-cipher-modes]]).
- **Confusing confusion with diffusion.** S-boxes confuse (involve the key, break linearity); P-boxes diffuse (spread influence across the block). They are named separately on purpose.
- **Assuming the Feistel structure halves the key-schedule effort.** The subkeys `Ki` are still per-round; only the round *circuit* is shared ([[data-encryption-standard]]).
- **Assuming a larger block is automatically safer.** The deck lists typical sizes without discussing the trade-offs; why 64-bit blocks aged badly is not in the ingested slides.

## Connections
- [[symmetric-encryption]] — the parent concept. That page lives in Semester 1 and gives the shared-key model; this deck adds the block/stream split and the design vocabulary (product ciphers, S/P-boxes, Feistel) that the Semester-1 page does not carry.
- [[aes]] — also a Semester-1 page, carrying AES's full round structure, key sizes and mode guidance; this deck only names AES as an example block cipher and restates none of it, so the Semester-1 page remains the reference.
- [[block-cipher-modes]] — the layer that lets a block cipher handle arbitrary-length data.
- [[data-encryption-standard]] — DES, the concrete Feistel cipher behind the equations above.
- [[one-time-pad]] — the informational-theoretic contrast that makes "no provable security" meaningful.
- [[unconditional-vs-conditional-security]] — the resource model behind "no provable security".
- [[advanced-it-security-lecture-3]] — introduces the block-versus-stream split that this page assumes.
- [[advanced-it-security-lecture-4]] — the deck this page is drawn from.

## Open Questions
- The deck names differential and linear cryptanalysis but neither defines them nor quantifies how much resistance a design should have; not stated in the ingested material.
- The quantum remark is printed but never tied to symmetric ciphers; whether the lecturer extends it to AES/DES, or mentions Grover, is not stated in the ingested material.
- The block-size trade-off (why 64-bit blocks such as DES's became obsolete) is not discussed — the deck only lists typical sizes.
- The AES slides (124-125) are image/animation-only; no AES-specific text survives in this file beyond the name.
