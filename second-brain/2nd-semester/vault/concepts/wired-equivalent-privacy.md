---
title: "Wired Equivalent Privacy (WEP)"
tags: [concept, advanced-it-security, semester-2, cryptography]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[one-time-pad]]", "[[birthday-bound]]"]
---

## One-line Summary
WEP protects 802.11b WLAN frames by XORing the data with an RC4 keystream seeded by a network-wide shared key and a 24-bit per-frame IV, but the static key, the manual key management and the tiny IV space let an observer recover the keystream within hours.

## Core Intuition
WEP's goal is its name: make the radio link as private as a wire. It uses RC4, a Vernam (stream) cipher, so that encryption XORs a pseudo-random byte stream against the data and decryption XORs the same stream back. The stream is derived from one key shared by every station and every access point, plus a 24-bit IV meant to make each frame's stream unique. That is the design; the failure is that the stream is *not* unique. There are only `2^24` IVs and one shared key, so keystreams repeat — and the one-time-pad algebra from the start of the course says exactly what a repeat costs: the keystream bits cancel and only the XOR of the two plaintexts is left. Even without exhausting the space, the birthday paradox means two frames collide on the same IV after only a few thousand packets, not after sixteen million. WEP forced the deck's own retrospective: "it is not a good idea to encrypt two bytes of data with the output of a Vernam Cipher PRNG".

## Formal Definition / Statement
**WLAN threat model (slide 94).** Four main threats:

1. Intruder (user authentication)
2. Eavesdropping
3. Man-in-the-middle attack (fake AP)
4. Back door (rogue AP)

**WEP design (slide 95).**

- One shared key between n stations and n access points.
- In an Extended Service Set, all access points share the same key.
- No key management: the shared key is entered manually into stations and access points — a "key management nightmare in large wireless LANs".

**RC4 as a Vernam cipher (slide 96).** "The WEP encryption algorithm RC4 is a Vernam Cipher." Encryption key `K` feeds a pseudo-random number generator giving a random byte `b`; plaintext byte `p` XOR `b` gives ciphertext byte `c`. "Decryption works the same way: `p = c XOR b`."

**IEEE 802.11b frame (slide 97).** The frame is `802.11 Hdr | IV | C_i Data | ICV`, with `C_i = Pi XOR RC4(vi, k)`. The key stream is `RC4(IV, k)`; the IV is 24 bits; the seed is 64 or 128 bits; the CRC-32 checksum is the ICV.

**Worked example (slide 98).**

- `"WIRELESS" = 574952454C455353`
- `RC4("foo") = 0123456789ABCDEF`
- XOR gives `566A1722C5EE9EBC` (computed check: this XOR reproduces the slide's result exactly.)

**Keystream reuse (slide 99).**

- The IV `vi` is 24 bits, so it repeats after (at most) 16 million packets.
- If the same "random" byte `R` encrypts two plaintexts `P1` and `P2`, the air carries `C1 = P1 XOR R` and `C2 = P2 XOR R`, and the deck's algebra gives `C1 XOR C2 = (P1 XOR R) XOR (P2 XOR R) = (P1 XOR P2) XOR (R XOR R) = P1 XOR P2`.

**Birthday paradox (slide 100).** The IV is 24 bits. "By the Birthday Paradox, probability Pn two packets will share same IV after n packets is: `P2 = 1/2^24` after two frames, and `Pn = Pn-1 + (n-1)(1-Pn-1)/2^24` for n > 2." Consequences: "50% chance of a collision exists already after 4823 packets"; "after only a few hours of observation, you can recover all `2^24` key streams."

**Computed checks (this page).** `sqrt(2 * ln2 * 2^24) = 4822.67`, i.e. about 4823 — the deck's figure is correct. Running the deck's recurrence `Pn = Pn-1 + (n-1)(1-Pn-1)/2^24` shows the first `n` with `Pn >= 0.5` is exactly 4823 (`P_4823 = 0.50001`), so the recurrence is the standard birthday recursion and the two agree.

## Key Properties
- **A shared static key for the whole network.** One key covers n stations and n access points, and an Extended Service Set shares it across access points; there is no per-station or per-session key.
- **No key management.** Keys are typed in manually, which the deck calls a "nightmare in large wireless LANs" — the scheme has no rekeying, distribution or revocation.
- **RC4 is a Vernam cipher.** Encryption and decryption are the same XOR operation with the same keystream, so all the one-time-pad caveats apply ([[one-time-pad]]), including the punishment for reuse.
- **The IV is the only thing that varies the keystream, and it is 24 bits.** The seed is 64 bits (24-bit IV + 40-bit key) or 128 bits (24-bit IV + 104-bit key); the IV's 24 bits are the entire source of variety.
- **IV collision is a birthday problem, not a `2^24` problem.** Two frames share an IV by chance after only thousands of packets ([[birthday-bound]]); the full `2^24` space is exhausted in a few hours.
- **The ICV is a CRC-32 checksum.** It is an error-detecting code, not a cryptographic MAC; the deck presents it as the frame's integrity value, in the pre-MAC era of the course ([[mdc-vs-mac]]).

## Worked Example
The reuse algebra, computed. Suppose the network encrypts `WIRELESS` twice and the second keystream happens to repeat the first. The two ciphertexts are `C1 = P1 XOR R` and `C2 = P2 XOR R`. XOR them: `C1 XOR C2 = P1 XOR P2`, because `R XOR R = 0`. An attacker with both ciphertexts therefore learns `P1 XOR P2` with no key at all — if one plaintext is partly guessable (a known protocol header, or padding), the XOR exposes the other. The deck's statement is the same fact one level down: base the whole network on one key and one 24-bit IV and the keystream `R` is guaranteed to reappear.

**Verified checks.** The slide's own bytes: `574952454C455353 XOR 0123456789ABCDEF = 566A1722C5EE9EBC`, confirmed by direct computation. And the birthday figure: `sqrt(2 * ln 2 * 2^24) = 4822.67 ~ 4823`, exactly the deck's "4823 packets".

## Common Pitfalls
- **Reading "repeats after 16 million packets" as safe.** By the birthday bound, two frames collide after about 4823 packets, and 16 million is reached in hours, not years.
- **Treating RC4/WEP as a one-time pad.** The pad requires a key used once ([[one-time-pad]]); WEP reuses one key across an entire network, which is exactly what a pad forbids.
- **Trusting the ICV against tampering.** A CRC-32 is linear and not a keyed MAC; it detects accidental corruption, not a deliberate edit ([[mdc-vs-mac]]).
- **Thinking a longer key fixes WEP.** The seed's 40 versus 104 key bits do not help, because the 24-bit IV — not the key length — is the binding constraint.
- **Presenting the birthday formula as if the PDF printed it cleanly.** The extracted text carries the superscripts mangled (`1/224`, `/ 224`); the intended reading is `1/2^24` and `/2^24`, which this page restores explicitly.
- **Assuming WEP's authentication details are covered.** The deck lists "intruder (user authentication)" as a threat but does not describe WEP's authentication mechanism.

## Connections
- [[one-time-pad]] — the Vernam cipher WEP builds on, and the reuse algebra that breaks it.
- [[birthday-bound]] — the recurrence and the `2^(n/2)` collision rule behind the 4823-packet figure.
- [[block-cipher]] — where the deck goes next; contrasts a stream cipher (RC4) with a block cipher.
- [[classical-cipher-cryptanalysis]] — keystream reuse as a cryptanalytic break, the same idea as classical key reuse.
- [[mdc-vs-mac]] — why the frame's CRC-32 ICV is not integrity in the cryptographic sense.
- [[security-terminology-and-risk-model]] — the threat-model vocabulary the four WLAN threats use.
- [[advanced-it-security-lecture-4]] — the deck this page is drawn from.

## Open Questions
- The deck names the four WLAN threats but does not present their mitigations; WPA/WPA2/802.11i are not in the ingested material.
- WEP's authentication and the way the CRC-32 ICV can be manipulated are not described in the surviving slides.
- The seed bit-widths extract as "40/105", which contradicts the standard 40/104-bit RC4 key length (64 = 24 + 40, 128 = 24 + 104); whether the deck printed 104 or 105 is not resolvable from the text.
- The frames-per-second assumption behind "a few hours of observation" is not stated.
