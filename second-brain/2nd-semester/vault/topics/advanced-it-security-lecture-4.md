---
title: "Advanced IT Security — Lecture 4: WLAN Security (WEP) and Block Ciphers"
tags: [topic, advanced-it-security, semester-2, cryptography]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[advanced-it-security-lecture-3]]"]
---

## One-line Summary
The lecture covers WLAN security — the WEP design and its keystream-reuse and birthday failures — then turns to block ciphers: product ciphers and their properties, the DES family with multiple encryption, the Feistel structure, and AES, ending mid-topic at a bare "Random Numbers" title.

## Core Map

```
WLAN Security (slides 94–100)
├── threat model: intruder, eavesdropping, MITM (fake AP), back door (rogue AP)
└── WEP (Wired Equivalent Privacy)
    ├── one shared key for n stations + n APs; no key management
    ├── RC4 as a Vernam cipher: p = c XOR b
    ├── 802.11b frame: IV(24) | C_i = Pi XOR RC4(vi,k) | ICV(CRC-32)
    ├── keystream reuse: C1 XOR C2 = P1 XOR P2
    └── birthday: 50% IV collision after 4823 packets → [[wired-equivalent-privacy]]
Block Ciphers (slides 101–126)
├── definition [101]: AES/DES/3DES; block sizes 64/128/256; no provable security
│   └── quantum remark is about public-key maths, not block ciphers → [[block-cipher]]
├── modes [102–116]: ECB, CBC, OFB, CFB, CTR (comparison slides image-only)
│   └── → [[block-cipher-modes]]
├── product ciphers [117–118]: SPN, S-boxes confuse, P-boxes diffuse;
│   Completeness + Avalanche effect → [[block-cipher]]
├── DES family [119–122]: DES not a group; 2DES/2, 3DES/2, 3DES/3;
│   meet-in-the-middle → [[data-encryption-standard]]
├── Feistel round [123]: Li = Ri-1, Ri = Li-1 XOR F(Ri-1, Ki) → [[block-cipher]]
├── AES [124–125]: image/animation only
└── Random Numbers [126]: section title only, no content
```

## Key Concepts at a Glance

| Page | One-line idea |
|------|---------------|
| [[wired-equivalent-privacy]] | WEP's shared RC4 keystream and 24-bit IV reuse collapse to a birthday-bound break within hours. |
| [[block-cipher]] | A key-indexed permutation on fixed blocks, built from product-cipher steps; resistant by design, not by proof. |
| [[block-cipher-modes]] | The mode decides security and error propagation; the deck's comparison slides are image-only. |
| [[data-encryption-standard]] | DES is not a group, so multiple encryption works — but 2DES/2 loses its key length to meet-in-the-middle. |
| [[advanced-it-security-lecture-3]] | The preceding lecture: security games, classical ciphers, one-time pad, block vs stream. |

## Lecture Structure

The extracted source begins at printed slide 94 and runs through slide 126. Slides 94-100 cover WLAN security: the four-threat model, the WEP shared-key design, RC4 as a Vernam cipher, the IEEE 802.11b frame, a worked XOR example, the keystream-reuse algebra, and the birthday-paradox figure for IV collisions. Slide 101 introduces block ciphers. Slides 102-116 cover modes of operation; slide 102 is the only text-bearing slide in that range (ECB, CBC, OFB, CFB), while the ECB/CBC comparison slides and the OFB/CTR "Advantages and Limitations" slides are pictures only. Slides 117-118 present product ciphers and their completeness and avalanche properties. Slides 119-122 cover DES and multiple encryption (2DES/2, 3DES/2, 3DES/3). Slide 123 gives the Feistel round equations. Slides 124-125 are AES image/animation slides, and slide 126 is the bare section title "Random Numbers".

## Exam-Relevant Points

1. Name the four WLAN threats (intruder/user authentication, eavesdropping, man-in-the-middle via a fake AP, back door via a rogue AP) and describe WEP's single shared key with no key management.
2. Explain RC4 as a Vernam cipher and why WEP's reuse of one keystream breaks it: `C1 XOR C2 = P1 XOR P2`.
3. State the 802.11b frame layout (`802.11 Hdr | IV | C_i = Pi XOR RC4(vi,k) | ICV`), the 24-bit IV, the 64/128-bit seed and the CRC-32 ICV.
4. Use the birthday bound to justify the 4823-packet 50% IV collision figure and the recovery of all `2^24` key streams.
5. Define a block cipher (AES/Rijndael, DES, 3DES; block sizes 64/128/256; no provable security) and be ready to correct the quantum remark as being about public-key mathematics.
6. Distinguish the modes: ECB (independent), CBC (chained), OFB (keystream generator), CFB (data-dependent keystream).
7. Explain product ciphers: S-boxes confuse, P-boxes diffuse, completeness and the avalanche effect.
8. Explain why multiple DES is possible ("DES is not a group") and why 3DES/2 extends the key to 112 bits while 2DES/2 falls to meet-in-the-middle.
9. Write the Feistel round equations `Li = Ri-1`, `Ri = (Li-1 XOR F(Ri-1, Ki))` and connect them to DES's reversible round.

## Connections

- [[advanced-it-security-lecture-3]] — the immediately preceding deck (slides 56-93), which introduced games, the one-time pad and the block/stream split this lecture builds on.
- [[wired-equivalent-privacy]], [[block-cipher]], [[block-cipher-modes]] and [[data-encryption-standard]] — the four concept pages for this session.
- [[one-time-pad]] and [[birthday-bound]] — the two earlier results (Vernam cipher reuse; the birthday collision rule) that WEP's failure is assembled from.
- [[aes]] and [[symmetric-encryption]] — Semester-1 pages holding AES's full detail and the shared-key model; this deck only names both and supplies nothing that changes those pages.
- [[advanced-it-security-exercise-4]] — the exercise set on attack models and classical ciphers; it does not cover this lecture's WLAN or block-cipher material.

## Open Questions

- **The deck ends mid-topic.** Slide 126 is the bare section title "Random Numbers" with no content; the treatment of random-number generation, which the one-time-pad and WEP discussions both depend on, is not in the ingested material.
- **The comparison slides carry no text.** Slides 103-110 (ECB-vs-CBC comparisons, sourced in the deck to Bart Preneel and Markus Kuhn), slide 112 and slides 115-116 (OFB and CTR "Advantages and Limitations") are images/screenshots; the OFB and CTR diagram slides at 111, 113 and 114 are likewise bare titles, so the mode material is only partly recoverable.
- **CTR is titled but not defined.** Two "CTR (Counter)" slides appear without any surviving definition, so the course's exact CTR construction is not stated in the ingested material.
- **The AES slides are not text.** Slides 124-125 name AES and link to an animation; no AES detail is present, so the deck's AES content is not in this source.
- **The WEP seed width extracts as "40/105"**, against the standard 40/104-bit RC4 key; the discrepancy cannot be resolved from the text.
