---
title: "Schnorr Signatures and MuSig2"
tags: [concept, bitcoin-and-cryptocurrencies-technologies, semester-2, cryptography, taproot]
course: "Bitcoin and Cryptocurrencies Technologies"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[digital-signatures]]", "[[asymmetric-encryption]]"]
---

## One-line Summary

Schnorr signatures are linear — keys and signatures add — so several signers can produce one ordinary
signature, and MuSig2 is the two-round protocol that does it without letting any signer forge the group.

## Core Intuition

ECDSA is a verification equation with modular inverses in it; Schnorr is a verification equation that is
just addition. That single difference is the whole story. Because `(x_1 + x_2)·G = x_1·G + x_2·G`, two
people who each hold a private key can add their public keys into one public key, and later add their
signatures into one signature that verifies against it. The blockchain sees one key and one signature —
which is why a 3-of-3 treasury can look exactly like a single-sig wallet, and why an observer cannot
even count the participants.

The catch is that pure addition is trivially gameable: if the aggregate key is `X_1 + X_2` and I am
signer 2, I can publish `X_2 = X' − X_1` and then sign for the whole group alone. This is the rogue-key
attack, and it is why MuSig2 multiplies each key by a coefficient derived from the full key list. Nobody
can choose their key to cancel someone else's, because the coefficient depends on everybody's key
including their own.

Schnorr arrived in Bitcoin in the Taproot soft fork of 2021, together with MAST and Tapscript (slide 39).
The deck's own framing of why: multisig costs weight, weight costs fees, and script conditions are
public knowledge; aggregation shrinks the transaction and hides the structure (slides 36–37).

## Formal Definition / Statement

**Schnorr over secp256k1.** Key pair `(x, X)` with `X = xG`. To sign message `m`:

    r ← random nonce,  R = rG,  e = H(R ‖ X ‖ m),  s = r + e·x
    signature = (R, s)                     verify:  sG = R + e·X

Because the equation is linear in `x`, signatures add: `s_1 + s_2 = (r_1 + r_2) + e·(x_1 + x_2)`.

**Aggregate keys and signatures.** `X = X_A + X_B` and `s = s_A + s_B` verify jointly against the
aggregate key — slide 36 states exactly this as the property that makes "multiple signatures ⇝ one
signature" possible, with the side effects it lists: space-efficient, complex transactions indistinguishable
from simple ones, transaction analysis much harder.

**MuSig2 (slides 173, 175).**

    setup      : all signers share public keys X_i; coefficients a_i and aggregate key X̃ are computed
    round 1    : each signer picks a secret nonce, sends the nonce point R_i; joint nonce R = Σ R_i
    round 2    : each signer computes the challenge c = H(X̃ ‖ R ‖ m) and a partial signature
                 s_i = r_i + c·a_i·x_i, and sends it to the aggregator
    aggregation: s = Σ s_i, final signature (R, s), verified exactly like a Schnorr signature

The slide prints only the symbols (`a`, `X̃`, `R`, `c`, `s`) and not their formulas; the coefficient
`a_i = H(X̃, X_i)` is the standard construction (BIP-327) and is not written in the deck.

**Taproot key path.** The output key is a tweaked key, `Q = P + hash(P ‖ merkle_root)·G`, spent with one
Schnorr signature under `Q` (slide 39). Taproot, Tapscript and Schnorr were activated together in the
2021 soft fork; the deck's notes cite them as BIP-340 (Schnorr), BIP-341 (Taproot), BIP-342 (Tapscript).

## Key Properties

- **Linearity is the feature and the vulnerability.** It gives key and signature aggregation; it also
  makes rogue keys possible unless coefficients bind each key to the whole set.
- **Two rounds, not more.** MuSig2's selling point over earlier schemes is exactly that: one nonce
  exchange, one partial-signature exchange (slide 173).
- **Nonce commitment prevents last-minute cheating.** Round 1 exchanges nonce points before the message
  is signed, so a signer cannot grind a nonce after seeing the others' (slide 173: "no one can cheat
  later").
- **Privacy is structural.** A 2-of-3 MuSig2 spend and a 1-of-1 spend are byte-identical in size and
  shape; only the keys differ, and they are not linked to an address type (slide 177).
- **Space is money.** One signature instead of N saves weight, and weight is the fee unit — the deck ties
  this directly to the multisig cost complaint on slide 37.
- **Aggregation is what Spark-style statechains trade on.** Moving control of an output to a new owner
  without an on-chain transaction is the same algebra: adjust the key, keep the output (slide 101).
- **Not post-quantum.** Shor's algorithm breaks the discrete logarithm; the deck's own remark is that
  Taproot key-path spends expose the public key permanently, and P2MR (BIP-360) is a proposal to avoid
  that long-term exposure (slides 41, 165).

## Worked Example

**Key handover by tweak, reconstructed from slide 101.** Spark represents a balance as a tree leaf whose
key is a combined key `K = A + S`, where `A` is the user's key and `S` the operator's. To pass spending
capability to B, the operator adjusts its own key instead of moving coins:

    before:  K = A + S_A          with A = aG,  S_A = s_A·G
    claim:   t = b − a,  s_B = s_A + t,  therefore K = B + S_B

Check the arithmetic. With `B = bG`:

    B + S_B = bG + (s_A + t)G = (b + s_A + b − a)G = (s_A + 2b − a)G

which equals `(a + s_A)G` only when `b = a`, i.e. only for a zero tweak. The identity the slide asserts
holds if the tweak is taken with the opposite sign, `t = a − b`:

    B + S_B = bG + (s_A + a − b)G = (a + s_A)G = K   ✓

So either the slide's difference is written in the wrong order, or the extraction lost a sign. The
mechanism survives the typo — an additive adjustment to the operator's key keeps the output key fixed
while changing who can produce a signature for it — and the security claim is unchanged: the operator
must actually delete `s_A`, because anyone holding both `s_A` and the tweak can reconstruct the old key
(slide 101, slide 103 "deletion of the old key — unverifiable").

**Why coefficients exist.** Suppose the aggregate key were plain `X_1 + X_2`. Signer 2 publishes
`X_2 = X' − X_1`, so the group key becomes `X'`, and signer 2 signs alone with `x'` — the group never
agreed to anything. With `X̃ = a_1X_1 + a_2X_2` and `a_i = H(X̃, X_i)`, signer 2 would have to solve for
an `X_2` that cancels `a_1X_1` while `a_2` itself depends on `X_2` — a fixed point it cannot choose.
Slide 177 lists exactly this as "improved security (no rogue-key attacks)".

## Common Pitfalls

- **Reusing a nonce.** Two signatures with the same `r` and different messages leak `x` by subtraction:
  `s_1 − s_2 = (e_1 − e_2)x`. The speaker notes cite the PS3 (2010) and an Android wallet (2013) as the
  canonical failures, and note that wallets now derive nonces deterministically (RFC 6979) — that is
  ECDSA's fix; Schnorr's BIP-340 uses a similar deterministic derivation.
- **Aggregating keys without coefficients.** "Just add the public keys" is the rogue-key attack, not a
  design.
- **Thinking MuSig2 is one round.** It is two, and the first exists solely to commit nonces before the
  message is known.
- **Confusing MuSig2 with threshold signatures.** MuSig2 is n-of-n; an M-of-N needs FROST or a Taproot
  script path.
- **Assuming aggregation hides the signers from the protocol.** It hides them from observers; the
  participants still need a signing protocol, and losing one signer loses the key.
- **Reading "one signature" as "one key".** It is one signature under one aggregate key that several
  parties can produce — the distinction is the whole point of `s = Σ s_i`.

## Connections

- [[digital-signatures]] — the EUF-CMA notion; Schnorr is a concrete scheme with a much cleaner
  algebraic structure than ECDSA.
- [[asymmetric-encryption]] — `X = xG` on secp256k1, the one-way map both schemes rest on.
- [[bitcoin-transaction-script]] — `CHECKSIG` on a Taproot output verifies a Schnorr signature; key-path
  spends are a single signature over a tweaked key.
- [[lightning-payment-channel]] — 2-of-2 channel outputs can be MuSig2-aggregated, and PTLCs (slide 185)
  swap the HTLC hash for a curve point.
- [[blockchain-fork-resolution]] — Taproot was a soft fork; the activation argument is the one on
  slide 50.
- [[bitcoin-and-cryptocurrencies-technologies-lecture-1]] — the deck, slides 18–19, 36–43, 172–177.

## Open Questions

- The sign of the Spark tweak (`t = b − a` versus `a − b`) is inconsistent with the slide's own claim
  that the keys stay equal; which is intended cannot be settled from the deck.
- BIP-327 is not named anywhere in the slides — the coefficient formula, the two-nonce variant
  (MuSig2 is defined with two nonces per signer) and the key-prefix argument are all absent, so the exam
  can only ask the round structure, not the formulas.
- The deck gives no security reduction for MuSig2 and no failure mode for a signer who aborts in round 2;
  the protocol's handling of that is not in the material.
