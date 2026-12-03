---
title: "Bitcoin and Cryptocurrencies Technologies"
tags: [course, semester-2, bitcoin-and-cryptocurrencies-technologies]
professor: "not stated in the ingested material"
semester: "WS 2026/27"
exam_date: "2027-02-12 (student, 2026-12-02; not stated in the ingested material)"
credits: "not stated in the ingested material"
language: "English"
source_count: 2
status: active
last_updated: 2026-11-28
prerequisites: []
---

## One-line Summary

A Passau Master's lecture that explains Bitcoin and its layer-2 ecosystem technically — data structures,
protocols, crypto primitives — and pairs that with a hands-on track where students actually move small
amounts of money through a wallet, a Lightning payment, ecash and a stablecoin.

## Course Information

- **Institution and term:** University of Passau, Winter Semester 2026/27 (slide 1).
- **Lecturer:** not stated in the ingested material. No name appears in the 187 slides or in the 186
  note pages; the notes only say "introduce yourself and how the course is organised".
- **Format:** lectures plus practical work with real tools (slide 2, note for slide 1). The practical
  column of the syllabus lists: wallet, Lightning, a "🍺 tx" at a meetup, LN, cashu, Ark, Spark, eth;
  P2P/DEX/CEX swaps and bridges; DeFi, loans and vaults; stablecoins and a crypto card.
- **Audience:** CS, business/economics and law students, explicitly mixed (note for slide 1). Slides
  marked `⁂` are optional deep dives and the notes mark several of them "not required for the exam".
- **Money required:** no. The notes say buying crypto is not required and testnet/signet or faucet
  amounts are fine; if real money is used, only a few euros, and never a seed reused from an exercise.
- **Language:** English, with a German-audience adaptation — every note page is tagged `[DE NOTES]` and
  the slides carry German regulatory material (§23 EStG, MiCA, BMF drafts).
- **Reading (slide 3):** *Mastering Bitcoin* and *Mastering Lightning* (Antonopoulos et al., free on
  GitHub), learnmeabitcoin.com as the visual reference, *The Bitcoin Standard* (Ammous), *Broken Money*
  (Alden), and the aantonop video channel. The notes flag Ammous as opinionated and worth reading
  critically.
- **Provenance:** the deck is an import. Its own notes record replacing the Charles University course
  code NSWI204 and the `teaching.mff.cuni.cz/nswi204-web` URL with "University of Passau / Winter
  Semester 2026/27", and slide 156 still advertises the Prague seminar NSWI206 — a leftover, not a
  Passau course.

## Assessment

**What the material does state** is the exam's *scope*, on slide 154:

- **Required:** "how it works" — principles, data structures, protocols; the ability to explain a topic;
  a short discussion about practical experience with some crypto technology.
- **Not required:** social/legal/economic consequences in detail; hardcore engineering ("6th bit of the
  28th byte", exact opcodes, code snippets, formulas); exact values (210 000 blocks, 3.125 ₿ — "but a
  gross estimation"); knowledge of all implementations of all technologies and services.

**What it does not state:** the exam format (written or oral), the date, the credits/ECTS, the
registration procedure or the weighting. The note for slide 1 defers all of it — "Exam format and
registration deadlines follow Passau rules; confirm them with the examination office" — and the note for
slide 154 repeats "adapt to Passau exam rules (written vs. oral, ECTS, registration via the university
portal) and state the exam dates". These are open, not zero.

**Practice instrument:** `pubquiz-1.md` (24 questions, in `raw/…/Vorlesung/`). It is a quiz bank keyed to
slide numbers, not an official exam: Part A is warm-up arithmetic and issuance numbers, Part B is UTXO,
confirmation depth and double spends, Part C a filtered subset of consensus questions (the numbering
jumps — Q23, Q26, Q35, Q41, Q49 — so the file is an extract of a larger set). It asks numeric answers in
CZK and about a bike bought "in the mountains", which dates it to the Czech version of the course.

## Structure

Slide 2 splits the semester into six blocks:

1. Bitcoin fundamentals (transactions, script, signatures, consensus, wallets)
2. Lightning Network
3. L2s and related technologies (Ark, Spark, Cashu, Taproot Assets, sidechains)
4. Monetary aspects and the real world (exchanges, taxation, regulation, stablecoins)
5. Ethereum and some altcoins
6. DeFi and smart contracts

The ingested 187-slide deck covers block 1 in full, block 3 in full, block 4 in full, and stops before
block 5. It is therefore the Bitcoin half of the course, delivered as one file rather than as a weekly
series — which is why the vault files it as "lecture 1" with the whole deck on one page.

## Topic List

| # | Topic | Slides | Status |
|---|-------|--------|--------|
| 1a | Money, fiat, why Bitcoin; feature claims | 1–7 | ingested → [[bitcoin-and-cryptocurrencies-technologies-lecture-1]] |
| 1b | Chain, PoW, halving, retargeting; UTXO; transaction internals | 8–16 | ingested → [[bitcoin-utxo-model]] |
| 1c | Keys, hashes, encodings, ECDSA | 17–23 | ingested → [[schnorr-signatures-and-musig2]], [[cryptographic-hash-functions]] |
| 1d | Script, P2PKH, multisig, timelocks, P2SH | 24–30 | ingested → [[bitcoin-transaction-script]] |
| 1e | Malleability, SegWit, P2WPKH/P2WSH | 31–35 | ingested |
| 1f | Schnorr, MAST, Taproot, address types | 36–45 | ingested → [[schnorr-signatures-and-musig2]] |
| 1g | Lifecycle, verification, fork resolution, soft/hard forks | 46–50 | ingested → [[blockchain-fork-resolution]] |
| 1h | Fees, 51 % attack, security budget, wallet security, backups | 51–63 | ingested |
| 2 | Lightning: channels, HTLC, invoices, routing, watchtowers | 64–83 | ingested → [[lightning-payment-channel]] |
| 3a | Ark: VTXOs, rounds, expiry, covenants | 84–97 | ingested (sections on the lecture page) |
| 3b | Spark: statechains, shared signing, trust model; Liquid | 98–113 | ingested (sections on the lecture page) |
| 3c | Taproot Assets, Cashu/ecash, other L2s | 114–122 | ingested (sections on the lecture page) |
| 4 | Exchanges, P2P, lending, ETFs, tax, regulation, stablecoins, CBDC | 123–147 | ingested (sections on the lecture page) |
| 5 | Ethereum and altcoins | — | not in this deck |
| 6 | DeFi and smart contracts | — | not in this deck |
| — | Appendix: SPV and filters, covenants, MuSig2, ordinals, BitVM, DLC, Nostr | 148–187 | ingested (sections on the lecture page) |

## Lecture Index

| # | Topic | Source | Status |
|---|-------|--------|--------|
| 1 | Whole deck: money → Bitcoin mechanics → Lightning → Ark/Spark/Cashu → stablecoins/regulation → exam scope and appendix | `bitcoin-passau.pptx` (187 slides) + `pubquiz-1.md` | ingested → [[bitcoin-and-cryptocurrencies-technologies-lecture-1]] |

## Open Questions

- **Exam format, date and credits are absent.** Slide 154 gives scope only; the notes explicitly push
  format, ECTS and registration to Passau's examination office. Nothing in `raw/` supplies them.
- **No lecturer is named.** The course page frontmatter therefore carries "not stated in the ingested
  material" rather than a guessed name; the deck is a Charles-University import, so a name from the
  Prague course would be the wrong attribution.
- **Where are blocks 5 and 6?** Ethereum, altcoins, DeFi and smart contracts are promised on slide 2 and
  absent from all 187 slides. Either a second deck exists or the semester ended early.
- **Is one deck one lecture or half a term?** The file is titled `bitcoin-passau` with no week number,
  and the vault's `lecture-1` naming is a convention, not a claim about the timetable.
- **The quiz is loose in places.** Q13 ("forgotten change") answers "the miner can collect 20 000 sat",
  which is true only if the miner includes the transaction; and Q1 requires a live BTC/CZK price, so it
  cannot be answered offline. Neither is an error, but neither is a fixed answer key.

## Connections

- [[bitcoin-and-cryptocurrencies-technologies-lecture-1]] — the deck's overview page: slide map, exam
  points, and the seven concept pages it produced.
- [[advanced-it-security]] — the other Semester-2 cryptography course; its hash, signature and block
  cipher material is the prerequisite vocabulary this course assumes.
- [[dependable-distributed-systems]] — consensus, broadcast and failure models; Bitcoin solves the same
  problem with work instead of rounds, and the contrast is worth an exam sentence.
- [[digital-signatures]] and [[asymmetric-encryption]] — Semester 1's IoT-security versions of the
  primitives, which this course re-derives for secp256k1.
