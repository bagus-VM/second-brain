---
title: "Advanced IT Security — Lecture 5: Randomness, PRNGs and Key Management"
tags: [topic, advanced-it-security, semester-2, cryptography, randomness]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[advanced-it-security-lecture-4]]", "[[random-number-generator]]"]
---

## One-line Summary

The deck's "Random Numbers" section finally arrives — natural sources, PRNGs, CSPRNGs, linear congruential generators and Blum Blum Shub — and then pivots to the thing randomness is for: keys, Kerckhoffs' principle, and the six questions of key management; most of the slides are images, so only the skeleton survives in text.

## Extraction Warning

This file is `20261119_1_Symmetric.pdf`, pages 1–18, printed slides 127–144. **Only five of the eighteen slides carry real prose** (135, 136, 139, 143, 144); two more carry a single formula (130, 131); the rest are a title, a caption, a URL, a screenshot — or, on slides 138 and 140, nothing at all. Everything below separates what the PDF states from what is standard background added to make the page usable; the distinction is marked in each place. Nothing was invented to fill the pictures.

## Core Map

```
Randomness (slides 127–134) — all image-only except one formula
├── 127–129 Natural Sources | PRNGs | CSPRNGs — three titles, three pictures
├── 130 RND Sources in Computers: LCG x_{n+1} = (a·x_n + c) mod m
├── 131 Example: same LCG, worked on the slide, not in the text layer
├── 132 BBS: Blum Blum Shub — title only
├── 133 Other Methods — title only
└── 134 Random noise from Safari vs V8 in the browser (medium.com/betable)
Keys (slides 135–142)
├── 135 Cryptographic keys: Kerckhoffs' principle, standardised algorithms
├── 136 Six key-management questions + "cryptography relies on strong computer security"
├── 137 Key Loggers (picture) | 138 empty | 139 WHID-Elite (text)
├── 140 garbled (title extracts as "^") | 141 non-unique X.509/SSH keys in embedded devices
└── 142 scans.io / censys.io (screenshot)
Why public key (slides 143–144)
├── 143 Back to square one? distributing a symmetric key is the hard part
└── 144 Key exchange without secrets: the two-padlock box (forward ref to protocols)
```

## Key Concepts at a Glance

| Page | One-line idea |
|------|---------------|
| [[random-number-generator]] | The Semester-1 taxonomy page: TRNG vs PRNG, DRBGs, entropy distillation, memory-based sources. |
| [[key-management-lifecycle]] | The Semester-1 page on generation → distribution → storage → use → rotation → destruction. |
| [[symmetric-encryption]] | The shared-key model that slide 143 declares to be the actual problem. |
| [[advanced-it-security-exercise-6]] | The LCG this lecture names is instantiated and run to period there. |

## Lecture Structure

**Randomness, slides 127–134.** Slide 127 opens with "Natural Sources" — the physical entropy sources (radioactive decay, thermal noise, timing jitter, user input) that a TRNG samples; the slide is a picture. Slides 128 and 129 name the two algorithmic classes, PRNG and CSPRNG, again as pictures, so the course's own definition of "cryptographically secure" is not recoverable from the text. Slide 130 is the only slide in this block with a formula: *RND Sources in Computers* gives the linear congruential generator

    x_{n+1} = (a · x_n + c) mod m

and slide 131 repeats the same formula under the heading "Example", so the worked instance (which parameters, which period) was drawn, not typed. Slide 132 is the title "BBS: Blum Blum Shub" and nothing else. Slide 133 is "Other Methods" — an enumeration that is gone. Slide 134 is a screenshot titled "Random noise from Safari (left) and V8 (right) generated in browser", sourced to a Medium post by betable, which is the deck's evidence that browser `Math.random` output looks structured rather than random.

**Keys, slides 135–142.** Slide 135 is the pivot and the only fully textual slide of the section: most cryptographic algorithms take a key as an input; Kerckhoffs' principle says do not rely on the secrecy of the algorithm, only the keys have to be kept secret; state of the art is standardised, intensively examined algorithms that are often the strongest part of a security architecture; therefore good key management practices are required to reap the benefits of strong cryptography. Slide 136 turns that into six questions (below) and adds the sentence that decides the whole section: *when keys are stored on a computer, cryptography relies on strong computer security.* Slides 137–142 are the evidence for that sentence — a keylogger picture, an empty slide, the WHID-Elite USB implant (a GSM-controlled device that injects keystrokes into air-gapped machines, mousejacks, does acoustic surveillance and replays RF), a garbled slide, the finding that embedded devices ship non-unique X.509 certificates and SSH host keys, and a screenshot of the scans.io / Censys internet-wide scan data that produced that finding.

**Why public key, slides 143–144.** Slide 143 states the problem the whole second half of the course exists to solve: symmetric encryption requires sender and receiver to share a key, so "to solve the problem of sending secret messages, we have to solve the problem of sending secret keys?" The deck's answer is "not quite" — keys can travel on a different channel (courier), at a different time, or in person — but all of that is cumbersome "and we would prefer to do without shared secrets". Slide 144 shows the classic two-padlock protocol (Alice locks the box and ships it, Bob adds his lock and returns it, Alice removes hers, Bob opens it) and defers the analysis to the cryptographic-protocols lecture.

## Key Management: The Six Questions

Slide 136, verbatim in substance:

1. Where are keys generated?
2. How are keys generated?
3. Where are keys stored?
4. How do they get there?
5. Where are the keys actually used?
6. How are keys revoked and replaced?

Each question is a place where a system that is cryptographically perfect fails operationally. Questions 1–2 are the randomness section: a key generated with a predictable generator is not a key. Questions 3–5 are the platform: a key in a file on a machine with a keylogger (slide 137) is a key the attacker already has. Question 6 is the certificate/PKI problem that the next deck picks up.

## What This Deck Adds Over the Existing Pages

The randomness material is already covered in depth by [[random-number-generator]] (Semester 1: TRNG vs DRBG taxonomy, NIST SP 800-90A, von Neumann debiasing, memory-based sources), and the operational side by [[key-management-lifecycle]]. This deck adds four things those pages do not have:

- **The LCG as the named counter-example.** `x_{n+1} = (a·x_n + c) mod m` is the specific generator the course uses to show why "looks random" is not "is unpredictable" — a linear recurrence is recoverable from a handful of outputs.
- **Blum Blum Shub as the named secure-ish alternative.** Title only in the extract, but it is what the course sets against the LCG.
- **The browser demonstration.** Serialised `Math.random` output from Safari and V8 as a picture — randomness as a *visible artefact*, not a statistical claim.
- **The pivot argument.** Kerckhoffs' principle applied as an argument about *where the security actually lives*: the algorithm is public and strong, so the key is the only secret, so key management is the only remaining attack surface. The two pages above cover the mechanisms; this deck supplies the reason the course spends two lectures on keys.

## Exam-Relevant Points

1. State Kerckhoffs' principle and use it to explain why standardised algorithms are preferred over secret ones.
2. Write the LCG and explain why it is predictable: given `a`, `c`, `m` (and the course prints them on the slide), three consecutive outputs determine the state, so the sequence is not a one-way function.
3. Know that Blum Blum Shub exists as the "provably hard" generator the course contrasts with the LCG — the security reduction is to factoring, not to statistical quality.
4. Recite the six key-management questions in order; they are the exam's most likely bullet list from this slide.
5. Explain the sentence "cryptography relies on strong computer security" with the deck's own examples: keyloggers, the WHID-Elite hardware implant, and non-unique device certificates.
6. Explain why a symmetric key must be shared *before* it can be used, and name the three workarounds (separate channel, different time, in person) plus their cost.
7. Describe the two-padlock exchange as the intuition for a key agreement that needs no shared secret.

## Connections

- [[advanced-it-security-lecture-4]] — the previous deck ends on a bare "Random Numbers" slide (126); this one is that section, one week later.
- [[random-number-generator]] — the Semester-1 page that already holds the taxonomy, NIST DRBGs and entropy distillation; this deck supplies the LCG/BBS framing and the browser demonstration.
- [[key-management-lifecycle]] — the Semester-1 lifecycle page; slide 136's six questions are its index.
- [[symmetric-encryption]] — the shared-key requirement slide 143 starts from.
- [[advanced-it-security-exercise-6]] — Question 4 runs the LCG of slide 130 to a full period, which is the concrete version of the slide's "Example".
- [[advanced-it-security-lecture-6]] — the continuation: public-key cryptography, signatures and certificates, i.e. the answer to slide 143's problem.
- [[x509-certificate]] — the object behind slide 141's "non-unique X.509 certificates" finding.

## Open Questions

- **Almost the whole randomness section is image-only.** Slides 127–134 have no text layer beyond eight titles and one formula, so the course's own definitions of PRNG and CSPRNG, its list of "other methods", and the parameters of the printed LCG example are not in the ingested material.
- **What does the course call "cryptographically secure"?** Slide 129 is a picture. The next-bit test, the distinguishing game and the seed-length argument appear in [[random-number-generator]] from a different course, not from this deck.
- **The BBS slide is a title.** Whether the course states the correct parameter restrictions (`p ≡ q ≡ 3 mod 4`, `n = p·q` with `p ≠ q`) or only the name is not stated in the ingested material.
- **Slide 140 is unreadable.** Its title extracts as `^` — a single caret — and the slide carries no other text, so its topic is unknown.
- **Slide 142's scans.io screenshot has no findings text**, only the URL. The claim on slide 141 (embedded devices reuse X.509 certificates and SSH host keys) is stated without the numbers behind it.
- **The two-padlock protocol is deferred.** Slide 144 ends with "More on this later when we meet Cryptographic Protocols", and that lecture is not in the ingested material.
