---
title: "Bitcoin Transaction Script (P2PKH and Successors)"
tags: [concept, bitcoin-and-cryptocurrencies-technologies, semester-2, transactions, scripting]
course: "Bitcoin and Cryptocurrencies Technologies"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[bitcoin-utxo-model]]", "[[cryptographic-hash-functions]]"]
---

## One-line Summary

Every Bitcoin output locks its coins with a small stack program, and spending is running the spender's
program and then the output's program over one shared stack until a single TRUE is left.

## Core Intuition

The UTXO model says a coin is an output nobody has spent. What makes it *yours* is not a name but a
program: the output carries a condition, and the next transaction carries the data that satisfies it.
The classic form, P2PKH, reads as one sentence — "whoever shows a public key whose fingerprint is this
hash, and signs with the matching private key, may take the coins."

So a transaction has two script halves that face each other. Alice's output, in the coin she received,
holds the lock (`scriptPubKey`). Bob's input, in the transaction that spends it, holds the key
(`scriptSig`). The validator runs both over the same stack. There is no branching to "accounts", no
state to carry: validity is a short computation, and any node can do it alone.

The language is deliberately weak. It is stack-based, reverse Polish, like Forth, and intentionally not
Turing-complete: no loops, only shallow conditionals (slide 24). That is a security decision, not an
oversight — every node must be able to finish verifying a transaction in predictable time, so the
halting problem never enters consensus.

## Formal Definition / Statement

**Script.** A stack machine over byte strings. Execution succeeds if it does not abort and the item
left on top of the stack is TRUE, i.e. non-zero (slide 24). The deck groups the opcodes:

- arithmetic — `NEGATE`, `ABS`, `NOT`, `0NOTEQUAL`, `ADD`, `BOOLAND`, `LESSTHAN`, `MIN`, …
- bitwise — `INVERT`, `AND`, `OR`, `XOR`, `EQUAL`, `EQUALVERIFY`
- stack — `DUP`, `DROP`, `OVER`, `PICK`, `ROLL`, `ROT`, `SWAP`, `IFDUP`, `DEPTH`, `TOALTSTACK`, …
- flow control — `IF`, `NOTIF`, `ELSE`, `ENDIF`, `VERIFY`, `RETURN`
- crypto — `RIPEMD160`, `SHA1`, `SHA256`, `HASH160`, `HASH256`, `CHECKSIG`, `CHECKSIGVERIFY`,
  `CHECKMULTISIG`, `CHECKMULTISIGVERIFY`, `CHECKLOCKTIMEVERIFY`, `CHECKSEQUENCEVERIFY`

where `HASH160(x) = RIPEMD160(SHA256(x))`.

**P2PKH (pay to public key hash).** Locking script:

    DUP HASH160 <PubKeyHash> EQUALVERIFY CHECKSIG

Unlocking script: `<sig> <PubKey>`. The address is `Base58Check(RIPEMD160(SHA256(pubkey)))` with
version prefix producing a leading `1` (slides 20, 26). P2PK, the older form that locks to the public
key directly, is obsolete (slide 26).

**P2SH (pay to script hash).** Locking script `HASH160 <RedeemScriptHash> EQUAL`; unlocking
`<Sig…> <RedeemScript>`. The sender sees only a 20-byte hash, so the complexity — and the fee — moves
to the recipient; addresses start with `3` (slide 30).

**SegWit v0.** `P2WPKH` locks with `0 <20-byte pubkey hash>`, `P2WSH` with `0 <32-byte SHA256(script)>`
— no opcodes, only data. The `scriptSig` is empty and the unlocking data (`<sig> <PubKey>`, or
signatures plus the full witness script) moves to the witness field; nodes recognise the template and
execute it as the corresponding legacy script (slides 33–34). Addresses start with `bc1q`.

**Taproot.** `P2TR` locks to a 32-byte tweaked public key, spent either by one Schnorr signature (key
path) or by a leaf script plus Merkle path and control block (script path, slide 43). Addresses start
with `bc1p`.

**P2MS** (bare multisig, `M <PubKey…> N CHECKMULTISIG`) is the legacy M-of-N form, superseded by P2SH
and Taproot constructions (slides 28–30).

## Key Properties

- **Unlocking and locking scripts execute separately, sharing the stack.** This has been the rule since
  2010 and is a security fix: the two halves must not be able to influence each other's opcodes during
  their own execution (speaker note for slide 27).
- **No loops means no unbounded work.** Every script has a static cost a validator can bound, which is
  why the sigop and weight limits are sufficient protection.
- **The public key is revealed only when spending** (P2PKH, P2SH, P2WPKH). Unspent legacy outputs
  therefore hide their public keys, which is the entire argument in the quantum-risk debate; P2TR key
  path spends are the opposite case, since the tweaked key sits in the output from the start (slide 41).
- **Addresses are UI encodings, not consensus objects.** Nothing on-chain contains "1…", "3…" or
  "bc1q…"; those are a presentation layer over a hash. `bc1q`/`bc1p` addresses are cheaper to spend
  than `1…`/`3…` (slide 44).
- **P2SH shifts responsibility.** The sender cannot verify the redeem script, so a bad script is the
  recipient's problem — the deck states this as the trade for smaller transactions and simpler sender
  wallets (slide 30).
- **Malleability was a script-level property.** ECDSA signatures are not unique — `(r, s)` and
  `(r, n − s)` are both valid — so a third party could rewrite `scriptSig` and change the txid while
  keeping the transaction valid. Signing "5", "05" and "5+1-1" are the deck's illustration (slide 31).
  SegWit fixes it per input by moving signatures out of the txid preimage (slide 32).

## Worked Example

**P2PKH execution, reconstructed from slide 27.** The slide is a title with a figure; the step-by-step
walk is in its speaker note (notesSlide26 in the file, one number behind the slide). The hash below is
the elided `<PubKeyHash>` from the deck's own `scriptPubKey` on slide 14 (`DUP HASH160 ab6802… EQUALVERIFY CHECKSIG`).

| # | Item executed | Stack after (bottom → top) |
|---|---|---|
| 1 | push `<sig>` | `sig` |
| 2 | push `<PubKey>` | `sig, PubKey` |
| 3 | `DUP` | `sig, PubKey, PubKey` |
| 4 | `HASH160` | `sig, PubKey, HASH160(PubKey)` |
| 5 | push `<PubKeyHash>` | `sig, PubKey, HASH160(PubKey), expected` |
| 6 | `EQUALVERIFY` | `sig, PubKey` — aborts the whole script if the two hashes differ |
| 7 | `CHECKSIG` | `TRUE` — signature valid for this transaction |
| 8 | end of script | `TRUE` on top ⇒ spending allowed |

Swap in a different public key at step 2 and the script dies at step 6, before `CHECKSIG` ever runs:
the hash check is what binds the spender to the intended key, and the signature check is what binds
*that key* to *this transaction*.

**The arithmetic variant on slide 24.** `2 3 ADD 5 EQUAL` pushes 2, pushes 3, adds them to 5, pushes 5,
compares: the stack ends with `TRUE`. The same machine, with no loops and no variables.

## Common Pitfalls

- **Reading `scriptSig` as "the signature".** It is a program; in SegWit it is empty and the data lives
  in the witness. "The signature is in scriptSig" is false for every input type after 2017.
- **Confusing `EQUAL` with `EQUALVERIFY`.** `EQUAL` leaves a boolean on the stack, `EQUALVERIFY` aborts
  on failure. In P2PKH the `VERIFY` form is what removes the stray boolean so `CHECKSIG` finds the key
  on top.
- **`CHECKMULTISIG` pops one item too many** — the well-known off-by-one that requires a leading dummy
  value (`OP_0`) in legacy multisig unlocks (speaker note for slides 27–28). Tapscript replaces it with
  `CHECKSIGADD` (slide 43).
- **Believing the sender of a P2SH payment validates the recipient's script.** It does not, by design.
- **Assuming a script can loop, recurse or hold state.** It cannot; there is no loop opcode and no
  storage. Anything stateful (channels, covenants) is built out of pre-signed transactions and timelocks.
- **Treating addresses as revocable identities.** They are hashes; an address cannot be "registered",
  "approved" or "deleted", which is also why address-based censorship is only ever a policy.

## Connections

- [[bitcoin-utxo-model]] — the output this script locks, and the residual fee the script knows nothing
  about.
- [[schnorr-signatures-and-musig2]] — the signature scheme behind `CHECKSIG` on Taproot outputs and the
  reason a 3-of-3 can look like a single-key spend.
- [[cryptographic-hash-functions]] — `HASH160 = RIPEMD160(SHA256(x))` and the collision argument that
  makes a 20-byte commitment safe.
- [[digital-signatures]] — the abstract EUF-CMA signature notion; this page is the concrete encoding
  and the weird parts (malleability, non-unique signatures).
- [[lightning-payment-channel]] — channels are scripts: 2-of-2 funding, CSV/CLTV timelocks, revocation
  branches, HTLC leaves.
- [[bitcoin-and-cryptocurrencies-technologies-lecture-1]] — the deck, slides 24–45.

## Open Questions

- The deck lists the P2SH redeem-script execution as a flow diagram without stating the two-phase
  evaluation rule (redeem script hashed, then evaluated with the remaining stack); whether the exam
  wants that detail is not stated.
- `P2MR` (BIP-360, pay to Merkle root) appears on slide 44 as a proposal with `bc1z` addresses; no
  status or activation information is in the deck, so it cannot be dated from this source.
- Tapscript's exact `CHECKSIGADD` stack order is named on slide 43 but not shown; the slide is a
  diagram, so only the name survives the text extraction.
