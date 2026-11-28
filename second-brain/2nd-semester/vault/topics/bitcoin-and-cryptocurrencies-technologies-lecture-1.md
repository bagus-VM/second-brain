---
title: "Bitcoin and Cryptocurrencies Technologies — Course Deck (Slides 1–187)"
tags: [topic, bitcoin-and-cryptocurrencies-technologies, semester-2, bitcoin, lightning-network]
course: "Bitcoin and Cryptocurrencies Technologies"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[cryptographic-hash-functions]]", "[[digital-signatures]]"]
---

## One-line Summary

One 187-slide deck carries the whole course: fiat money and why Bitcoin exists, the UTXO/script/signature
machinery, fork resolution and fees, Lightning and its channel economics, the newer L2s (Ark, Spark,
Cashu), then stablecoins, regulation, taxation and the ecosystem — with an explicit slide saying what the
exam does and does not require.

## Core Map

```
Framing (1–7)
├── fiat issuance, fractional reserve, hyperinflation, CPI loss          [4–6]
└── Bitcoin's claimed features: 21M cap, no confiscation, permissionless [7]

Bitcoin mechanics (8–63)
├── chain, PoW, halving, retargeting, 21M sum                           [11, 15, 16]
│   └── → [[blockchain-fork-resolution]]
├── UTXO: no accounts, change, fee = Σin − Σout, coinbase               [12, 14]
│   └── → [[bitcoin-utxo-model]]
├── keys → hash → address; Base58Check / Bech32; ECDSA sign+verify       [17–20]
│   └── → [[digital-signatures]], [[cryptographic-hash-functions]]
├── Script: stack machine, no loops; P2PKH / P2MS / P2SH                 [24–30]
│   └── → [[bitcoin-transaction-script]]
├── malleability → SegWit → weight; P2WPKH / P2WSH                       [31–35]
├── Schnorr → MAST → Taproot (key path / script path)                    [36–45]
│   └── → [[schnorr-signatures-and-musig2]]
├── lifecycle, verification criteria, FORK RESOLUTION, soft/hard fork    [46–50]
├── fees (RBF, CPFP, consolidation), 51 % attack, security budget        [51–53]
└── wallets, HD derivation, seed/Shamir backup, 7 tx/s + trilemma        [55–63]

Lightning (64–83)
├── funding tx → commitment tx → states → revocation → penalty           [66–67, 71–75]
│   └── → [[lightning-payment-channel]]
├── HTLC, invoice (BOLT 11), onion routing (BOLT 4), routing fees        [69–72]
├── LNURL / Lightning Address / BOLT 12, splicing, watchtowers           [76–80]
└── ecosystem split: self-hosted node vs custodial, 8-billion goals      [83]

L2s and related tech (84–122)
├── Ark: VTXO, rounds, quad-tree, expiry 28 d, forfeit/connector          [85–97]
├── Spark: statechain + shared signing, MuSig2-like tweak, SE/SSP/SO      [98–113]
├── Taproot Assets (Merkle Sum Tree), Cashu/ecash (BDHKE blind sigs)      [114–120]
└── comparison table: node / Ark / Spark / Cashu trust models            [122]

Real world, money, stablecoins (123–147)
├── exchanges, P2P marketplaces, Firefish lending, ETF, tax, MiCA/DAC8    [124–133]
├── stablecoins: fiat-backed, crypto-backed, RWA, risks, MiCA EMT/ART     [135–146]
└── CBDC vs Bitcoin table (supply, privacy, programmability)              [147]

Concluding + appendix (148–187)
├── history timeline, European ecosystem, EVENTS, EXAM SCOPE slide 154    [149–154]
├── nodes/SPV, bloom filters, compact block filters, covenants            [157–164]
├── post-quantum sizes, economic "laws", anti-₿ claims, 4-year cycle      [165–169]
├── wallet security personas, inheritance, PSBT/miniscript/MuSig2         [170–177]
└── anchors, ordinals/BRC-20/Runes, BitVM, DLC, PTLC, Nostr               [179–187]
```

`⁂` marks optional deep-dive slides (Base58Check, Bech32, Forth, P2TR internals, Taproot Assets,
Firefish rates, ERC-20, Unilateral-exit case study, quantum table …). The speaker notes say those are
"not required for the exam".

## Key Concepts at a Glance

| Page | One-line idea |
|------|---------------|
| [[bitcoin-utxo-model]] | Coins are whole outputs, not balances; change is an explicit output and the fee is the residual. |
| [[bitcoin-transaction-script]] | An output locks coins with a small stack program; spending means satisfying it on a shared stack. |
| [[blockchain-fork-resolution]] | Forks resolve by accumulated work, so a confirmation is depth, not finality. |
| [[lightning-payment-channel]] | One 2-of-2 output, re-signed off-chain; the timelock plus revocation key is the whole security model. |
| [[schnorr-signatures-and-musig2]] | Linear signatures let N keys sign as one, and coefficients stop any signer from stealing the group key. |
| [[cryptographic-hash-functions]] | `HASH160 = RIPEMD160(SHA256(x))`, Merkle roots, PoW targets — the deck's only primitive besides the curve. |
| [[digital-signatures]] | Semester 1's abstract signature model; the deck adds ECDSA in `(r, s)` form and Schnorr's linearity. |

## Lecture Structure

The deck is a single 187-slide file, not a weekly series; slide 2 is the semester plan and the rest is
the first block of it (Bitcoin, Lightning, L2s, real world). The slide ranges below are the deck's own
section dividers plus the transitions where the topic changes without one.

| Slides | Content | Depth |
|---|---|---|
| 1–3 | Title (University of Passau, WS 2026/27), syllabus and practical track, reading list | framing |
| 4–7 | Fiat money: central-bank issuance, fractional reserve arithmetic (100 → 10 000 on a 1 % reserve), hyperinflation cases, German CPI, Bitcoin's feature list | framing |
| 8–12 | What Bitcoin is; whitepaper 31.10.2008; distributed database + PoW + wallets; transactions and UTXO; satoshi unit | core |
| 13–20 | Transaction internals (vin/vout, scriptSig/scriptPubKey, coinbase), validation, mempool, Merkle root, block header, mining/halving table, keys and address prefixes, ECDSA sign/verify | core |
| 21–23 | ⁂ Base58Check, Bech32, the Forth language as a Script ancestor | optional |
| 24–30 | Script: opcode groups, `2 3 ADD 5 EQUAL`, "Alice sends one ₿ to Bob", P2PK/P2PKH, P2MS + timelocks + IF/ELSE, P2SH | core |
| 31–35 | Malleability, SegWit (BIP-141, weight = base×3 + total), P2WPKH, P2WSH, ⁂ SegWit address detail | core |
| 36–45 | Schnorr, multisig weight problems, Merkle tree/MAST, Taproot key vs script path, ⁂ P2TR internals, address summary table, address evolution | core |
| 46–50 | Lifecycle (wallet → nodes → miners → nodes), verification criteria, **fork resolution**, Mar 2013 reorg of 24 blocks, soft vs hard fork, block size war | core |
| 51–54 | Fees (RBF, CPFP, consolidation), 51 % attack limits, security budget options, exchange hack list | core |
| 55–63 | Wallet types, HD derivation paths, normal vs hardened keys, BIP-39 seed + passphrase, Shamir/SLIP-39/SuperShamir, 7 tx/s and the trilemma | core |
| 64–83 | Lightning: paper 2016, funding/commitment, states and revocation, HTLC, invoice BOLT 11, onion routing, LNURL/Address/BOLT 12, splicing, watchtowers, ecosystem split | core |
| 84–97 | Ark: VTXO, ASP, rounds ≈ 1 h, quad-tree, 28-day expiry, forfeit and connector, Ark addresses, covenants variant | L2 |
| 98–113 | Spark: Lightspark, statechain + shared signing (SE/SSP/SO), tree, key tweak, exit path, trust/privacy, fees, Ark comparison; Liquid as counterexample | L2 |
| 114–116 | Taproot Assets: Merkle Sum Tree, Sparse Merkle Tree, no new issuance | L2 |
| 117–120 | Cashu/ecash: Chaumian blind signatures, BDHKE algebra, double-spend invalidation, custodial trust | L2 |
| 121–122 | ⁂ Other L2 projects (opinionated), payment-method comparison table by trust model | summary |
| 123–134 | Real world: exchanges/ATMs, P2P marketplaces, Firefish lending protocol, ETFs, KYC/bank-coins, German tax (§23 EStG, Freigrenze €1 000), MiCA/DORA/DAC8, money functions | context |
| 135–147 | Stablecoins: fiat-backed, benefits, MiCA EMT/ART, risks, TradFi use cases, crypto-backed/RWA, CBDC vs Bitcoin table | context |
| 148–156 | History timeline, European companies, meetups, **exam scope (154)**, "The End", a Charles-University seminar slide (156) | closing |
| 157–164 | Appendix: nodes and SPV, bloom filters (BIP-37), compact block filters (BIP-157/158), covenants, Ark-with-covenants | appendix |
| 165–181 | Post-quantum size/CPU table, Gresham/Cantillon/Lindy, anti-₿ claims, pro/anti 4-year cycle, wallet-security personas, inheritance, MuSig2 (173–177), anchors, ordinals/BRC-20/Runes, BitVM | appendix |
| 182–187 | DLC with its oracle arithmetic, PTLC, a duplicate CBDC slide, Nostr | appendix |

## Exam-Relevant Points

Slide 154 is the only statement of scope, and it is unusually explicit: **required** are how things work
— principles, data structures, protocols — the ability to explain a topic, and a short discussion of
practical experience with some crypto technology. **Not required**: political/legal/economic consequences
in detail, hardcore engineering (the deck's example: "6th bit of the 28th byte", exact opcodes, code
snippets, formulas), exact values (210 000 blocks, 3.125 ₿ — "a gross estimation" suffices), or knowledge
of every implementation and service. Format, date, credits and registration are deferred to Passau rules
in the notes, so they are not in the material.

1. UTXO arithmetic: inputs minus outputs is the fee; change is an output; a UTXO is spent whole
   (pub quiz Q12, Q13 — the quiz asks for 19 000 sat and for the 20 000 sat "donation" when change is
   omitted).
2. P2PKH: name the locking and unlocking scripts, and trace the stack (`DUP HASH160 <hash> EQUALVERIFY
   CHECKSIG`, `<sig> <PubKey>`) and the address derivation `Base58Check(RIPEMD160(SHA256(pubkey)))`.
3. Signature versus double spend: two valid signatures, one confirmation; who wins is decided by mining,
   not by timestamps or the sender (Q11, Q16).
4. Fork resolution: accumulated work, reorg, stale block, and why changing an old block forces rewriting
   every later block (Q18, Q19).
5. The issuance numbers as an order of magnitude: 21 M cap, halving every 210 000 blocks, 3.125 ₿
   subsidy since 2024, issuance ending ≈ 2140, retargeting every 2 016 blocks — and the distinction
   between halving interval and difficulty interval (Q3, Q6, Q7, Q8, Q23).
6. 51 % limits: reorg, own-coin double spend, censorship — but not theft of others' coins and not
   inflation beyond the subsidy (Q35, slide 52).
7. Lightning: funding/commitment distinction, why a payment is not a transaction, HTLC preimage versus
   timeout, revocation penalty, and the ~1-day `to_self_delay`.
8. Wallet model: keys not coins, seed as the root, Shamir M-of-N recovery, seed compromise needs no PIN
   (Q41).
9. Scalability argument: ~7 tx/s, VISA 4 000–20 000 tx/s, trilemma, L2 as the answer (Q49, slide 63).
10. Trust-model ladder across payment rails: on-chain → LN node → Ark → Spark → Cashu, by who must be
    trusted and what exit looks like (slide 122).

## Connections

- [[bitcoin-and-cryptocurrencies-technologies]] — the course page: assessment, structure and the
  registry row.
- [[bitcoin-utxo-model]], [[bitcoin-transaction-script]], [[blockchain-fork-resolution]],
  [[lightning-payment-channel]], [[schnorr-signatures-and-musig2]] — the five concept pages this deck
  produced.
- [[cryptographic-hash-functions]] — the Merkle-Damgård/SHA-256 material reused wholesale on slides 15,
  20 and 37.
- [[digital-signatures]] and [[asymmetric-encryption]] — the Semester-1 abstract model; this deck
  supplies the concrete `(r, s)` ECDSA form and Schnorr's aggregation.
- [[consensus]] — Semester 2's round-based consensus from Dependable Distributed Systems; Bitcoin's
  answer replaces agreement rounds with accumulated work and accepts probabilistic finality.
- [[safety-and-liveness-properties]] — the vocabulary for "eventually consistent view" on slide 48.

## Open Questions

- **Speaker notes exist and matter.** Unlike the usual case, this PPTX carries 186 notes slides with
  ≈ 184 000 characters of talking points — including the P2PKH stack walkthrough (the slide itself is a
  figure), the "not required for the exam" markers on ⁂ slides, and the admission that exam format and
  ECTS follow Passau rules rather than this deck. They are offset by one file number behind the slide
  numbers in the later half of the deck, so `notesSlide26` belongs to slide 27.
- **The deck is an import.** The notes state that the Charles University course code NSWI204 and the
  `teaching.mff.cuni.cz` URL were replaced with "University of Passau, Winter Semester 2026/27", and
  slide 156 still advertises the Prague seminar NSWI206. No lecturer name appears anywhere in slides or
  notes.
- **Slide 2 promises material the deck does not contain.** Ethereum, altcoins, DeFi and smart contracts
  are on the syllabus but the 187 slides stop at Bitcoin L2s, stablecoins and the real world, so the
  Ethereum block is a later deck.
- Slide 49 ("Fork Resolution") is a title with a diagram, and the `⁂` deep dives (35, 40, 56, 74, 78, 81,
  115–116, 121, 125, 129, 137–138, 150–151, 174, 176) carry almost no text, so their argument lives only
  in the figures and the speaker notes.
- The four-year-cycle slides (168–169) present two opinionated arguments side by side with no resolution,
  and the exam slide puts economic consequences out of scope — so it is unclear whether they are
  examinable at all.
