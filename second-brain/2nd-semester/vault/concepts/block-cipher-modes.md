---
title: "Block Cipher Modes of Operation"
tags: [concept, advanced-it-security, semester-2, cryptography]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[block-cipher]]", "[[one-time-pad]]"]
---

## One-line Summary
A mode of operation wraps a fixed-block cipher so it can encrypt more than one block, and the mode — not the cipher — fixes the security and the error-propagation behaviour of the result.

## Core Intuition
A block cipher ([[block-cipher]]) only turns one fixed-size block into one fixed-size block. Anything longer needs a rule for feeding blocks in and stitching blocks out, and that rule is the mode. The deck's framing is exact: modes "offer different security and error propagation characteristics". Choosing a mode is therefore choosing what happens when a plaintext block repeats, when a ciphertext block is lost, altered or reordered on the wire, and how much of the message a single error damages. ECB encrypts every block in isolation, so two identical plaintext blocks under one key become two identical ciphertext blocks — the mode leaks the *pattern* of the message even though the key is unknown. CBC chains each block to the previous ciphertext block, so the same input block encrypts differently depending on where it sits. OFB and CFB go further and drive the block cipher as a keystream generator, i.e. as a stream cipher ([[one-time-pad]]), so that the plaintext is XORed rather than permuted. The cipher underneath is unchanged; only the way it is driven changes.

## Formal Definition / Statement
Slide 102 "Block cipher modes" gives the deck's four definitions:

- "Block ciphers modes offer different security and error propagation characteristics."
- "**Electronic code book (ECB):** blocks are encrypted independently under the same key."
- "**Cipher block chaining (CBC):** cipher block Ci depends on the previous block Ci-1."
- "**Output feedback (OFB):** block cipher used as a key stream generator."
- "**Cipher feedback (CFB):** block cipher used as a data dependent key stream generator."

Later slides in the region are titled "OFB" and "CTR (Counter)".

**What this PDF does not contain.** Slides 103-110 (the ECB-versus-CBC comparison imagery, labelled in the deck *Comparison (for AES, by Bart Preneel)* and *Another example (Source: Markus Kuhn)*) and slides 112, 115 and 116 (the OFB and CTR "Advantages and Limitations" slides) are pictures or screenshots only: none of their text survives into the extracted file beyond the slide title. The OFB and CTR diagram slides at 111, 113 and 114 are likewise bare titles here. Nothing on this page is inferred from those images — the picture-only slides are recorded as gaps, not reconstructed.

## Key Properties
- **The mode sets error propagation.** A lost or altered ciphertext block damages one block under ECB, corrupts that block and the next under CBC, and for a synchronised OFB keystream propagates only into the affected bytes — this ordering is the substance of the "Advantages and Limitations" slides, whose text is not in the file.
- **ECB leaks repetition.** Because identical plaintext blocks map to identical ciphertext blocks under the same key, ECB preserves the block-level pattern of the message. *(This is the standard consequence of the slide-102 definition, not a slide statement — the slide that would show it is image-only.)*
- **CBC removes that repetition and needs an IV.** Because `Ci` depends on `Ci-1`, the first block must be chained to something, and that something is the initialisation vector (IV). The same plaintext under the same key then produces different ciphertext when the IV differs, so the IV must be unpredictable and must not repeat; a fixed or reused IV reintroduces the pattern ECB leaks. *(Standard consequence, labelled as reasoning, since the deck's CBC slides are image-only.)*
- **OFB and CFB are stream modes.** OFB generates the keystream from the cipher alone (a "key stream generator"); CFB generates it from ciphertext feedback, which makes it "data dependent". The distinction decides whether a lost block desynchronises the stream.
- **CTR is a counter-driven stream mode.** The deck shows slides titled "CTR (Counter)" and a "CTR: Advantages and Limitations" slide, but no CTR definition or property text survives in this file, so this page states none.
- **A mode is not authentication.** None of the modes named here detects a deliberate modification; that is the job of a MAC ([[mdc-vs-mac]]), not of the mode.

## Worked Example
CBC versus ECB on two identical plaintext blocks, computed. Let `P1 = P2 = P`, and let `E_K` be the block cipher.

- **ECB:** `C1 = E_K(P1) = E_K(P)` and `C2 = E_K(P2) = E_K(P)`, so `C1 = C2`. Two identical plaintext blocks give two identical ciphertext blocks, and their equality is visible on the wire.
- **CBC:** `C1 = E_K(P1 XOR IV)` and `C2 = E_K(P2 XOR C1)`. Even with `P1 = P2`, `C2` depends on `C1`, which depends on the IV, so `C1` and `C2` differ in general. The repetition is broken.

The contrast is the property ECB cannot satisfy: the same plaintext block must not always give the same ciphertext. This derivation follows the slide-102 definitions; the deck's own worked pictures are not in the extracted text.

## Common Pitfalls
- **Inventing what the picture slides say.** The ECB/CBC comparison images and the "Advantages and Limitations" slides carry no extractable text; the specific claims they make cannot be read off this PDF.
- **Calling ECB secure because "it's AES underneath".** The weakness is in the mode, not the cipher: identical blocks stay identical however strong the cipher is ([[aes]]).
- **Reusing or fixing the IV in CBC.** The IV must be unpredictable and unique; a constant IV makes CBC leak like ECB. *(Reasoning, not a slide statement.)*
- **Treating OFB and CFB as the same thing.** OFB is a synchronous keystream generator; CFB feeds ciphertext back and is data dependent — the slide-102 wording distinguishes them.
- **Expecting a mode to authenticate.** "Error propagation" is about accidental damage, not about catching a forged block; use a MAC for that ([[mdc-vs-mac]]).
- **Assuming the deck defines CTR.** It titles two CTR slides but the file contains no CTR text; do not supply a definition the source does not give.

## Connections
- [[block-cipher]] — what a mode wraps, and why one block is not enough.
- [[wired-equivalent-privacy]] — a real system whose stream cipher (RC4) suffers the keystream-reuse failure that modes such as CBC and counter modes with unique nonces are built to avoid.
- [[one-time-pad]] — the keystream model OFB and CFB imitate.
- [[aes]] — a Semester-1 page; it lists ECB, CBC, CTR, GCM and CCM with their properties, so it covers the mode details this deck only names and is the place to read what the picture slides would have said.
- [[mdc-vs-mac]] — why a mode is not an integrity mechanism.
- [[advanced-it-security-lecture-4]] — the deck this page is drawn from.

## Open Questions
- The "Advantages and Limitations" slides for CBC, OFB and CTR are image-only; their content is not recoverable from the extracted file, so the deck's mode guidance is only partly in the source.
- The deck shows two "CTR (Counter)" slides but prints no counter definition, so the course's exact CTR construction is not stated in the ingested material.
- Padding, IV/nonce generation and the per-mode error-propagation cost are not stated anywhere in the surviving text.
- Which mode the course recommends for which purpose is not stated in the ingested material.
