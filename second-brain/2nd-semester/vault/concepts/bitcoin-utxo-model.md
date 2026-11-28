---
title: "Bitcoin UTXO Model"
tags: [concept, bitcoin-and-cryptocurrencies-technologies, semester-2, transactions, data-structures]
course: "Bitcoin and Cryptocurrencies Technologies"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[digital-signatures]]"]
---

## One-line Summary

Bitcoin has no accounts and no stored balance: coins exist only as individual unspent outputs of past
transactions, and spending means consuming whole outputs and writing new ones.

## Core Intuition

A bank account is a number. Bitcoin is a pile of banknotes — and every banknote is itself the output
of an earlier transaction that nobody has spent yet. You cannot tear a note in half, so paying 50,000
sat with a 40,000-sat note and a 30,000-sat note means handing over both and receiving 19,000 sat back
as a brand-new output. Nothing in the protocol tracks that the 19,000 belongs to you; the output simply
carries a spending condition that only your key can satisfy.

That design choice is what makes verification cheap and stateless. A node does not have to replay a
history of debits and credits to check a payment; it asks one local question — does this referenced
output exist in my unspent set, and does this transaction's unlocking data satisfy its condition? The
set of unspent outputs (the UTXO set) is a derived index, not the ledger itself: the ledger is the
chain of transactions, and every full node recomputes the set from it.

Slide 11 states the consequence bluntly: no "account balance", only transactions in the blockchain.
The wallet balance the student sees is an arithmetic convenience — the sum of the outputs the wallet's
keys can sign for (slide 55) — computed locally, never stored on-chain.

## Formal Definition / Statement

A transaction is a pair `(vin, vout)`.

- An input `vin_i = (txid, vout_index, scriptSig)` references one specific output of an earlier
  transaction and carries data that satisfies that output's spending condition.
- An output `vout_j = (value, scriptPubKey)` carries an integer amount in satoshi and a locking
  script. `1 BTC = 100 000 000 sat` (slide 12).
- Inputs carry **no explicit value**. The value of an input is the value of the output it references
  (slide 14).

Validity constraints used by every full node (slides 14, 47):

1. `Σ_vout value ≤ Σ_vin value`, with every value inside the allowed range (0 … 21 M₿).
2. Every referenced output exists and is **unspent**.
3. Every input's unlocking data satisfies the referenced `scriptPubKey`.
4. Neither list is empty; the transaction's weight fits in a block; locktime and sequence rules hold.

The **fee** is the residual: `fee = Σ_vin value − Σ_vout value`. It is not a field; it is whatever the
outputs fail to claim, and the winning miner collects it in the coinbase transaction.

The **UTXO set** is the set of all outputs of confirmed transactions that no confirmed transaction has
yet referenced as an input. It lives in each full node's local database, is not part of the block
format, and is what makes "is this input unspent?" a lookup instead of a scan.

A **coinbase transaction** is the first transaction of every block. It has no real input, and it pays
the miner `block subsidy + Σ fees` (slide 14). Its outputs are spendable only after 100 confirmations
(slide 47, verification criteria).

## Key Properties

- **Indivisibility.** An output is spent whole. Any remainder must be returned as an explicit new
  output — "change returned as tx output, new UTXO" (slide 12).
- **The fee is a residual, not a promise.** Omit the change output and the difference silently becomes
  the miner's fee. The protocol has no concept of "change" at all (pub quiz Q13).
- **No double spend inside a valid history.** A signature proves authorisation, never uniqueness: two
  signatures over two conflicting transactions can both be valid, and only the one that a miner
  includes in the chain the network follows counts (pub quiz Q11, Q16).
- **Addresses are not registered.** An address is an encoding of a spending condition derived locally
  from keys, so it can be created offline and receive funds before any node has heard of it (pub quiz
  Q14).
- **Consolidation is a fee decision.** Many small inputs make a bigger, more expensive transaction;
  merging UTXOs when blocks are empty and fees are low makes later payments cheaper (slide 51).
- **Privacy is a graph property.** The input set links outputs that were spent together, so UTXO
  selection leaks ownership clustering — the reason coin control exists in wallets (slide 55).

## Worked Example

**The deck's own JSON (slide 14), recomputed.** One input, two outputs:

    vin:  0.1 BTC  referenced UTXO
    vout: 0.015 + 0.0845 BTC
    fee = 0.1 − (0.015 + 0.0845) = 0.1 − 0.0995 = 0.0005 BTC = 50 000 sat

The 0.0005 BTC is not written anywhere in the transaction; it is the gap the node computes and the
miner claims.

**The quiz's change arithmetic (pub quiz Q12, answered 19 000 sat).** Alice's wallet holds 40 000 sat
and 30 000 sat, and pays Bob 50 000 sat with a 1 000 sat fee:

    inputs         40 000 + 30 000      = 70 000 sat
    to Bob                              = 50 000 sat
    fee                                 =  1 000 sat
    change (must be an output) 70 000 − 50 000 − 1 000 = 19 000 sat

Drop the change output — as the buggy wallet in Q13 does — and the remaining 20 000 sat becomes the
fee: `70 000 − 50 000 = 20 000`. The transaction stays valid; the money is simply gone to the miner.

## Common Pitfalls

- **Thinking in account balances.** "Alice has 1 BTC" is shorthand for "Alice's keys can sign for
  outputs summing to 1 BTC". Nothing on-chain stores the sum.
- **Believing the input carries its value.** It does not; a validator looks the referenced output up.
  Any argument that adds "the value in the input" to the sums is wrong from the first step.
- **Assuming a signature prevents double spending.** It authorises one spend; only ordering by miners
  plus the unspent-input rule prevents the second.
- **Forgetting that change need not return to a fresh address, but should.** Reusing one change address
  links every payment in the wallet's history.
- **Treating "confirmed once" as settled.** The output is spendable, but a reorg can still remove the
  transaction (see [[blockchain-fork-resolution]]).
- **Spending immature coinbase outputs.** 100 blocks of maturity, not one (slide 47).

## Connections

- [[bitcoin-transaction-script]] — the `scriptPubKey` half of every output is a program; this page is
  only the accounting shell around it.
- [[blockchain-fork-resolution]] — the unspent rule is enforced per chain, so "spent" means "spent in
  the chain the node currently considers best".
- [[lightning-payment-channel]] — a channel is a single UTXO locked in a 2-of-2 script, and all
  off-chain payments are re-allocations of that one output.
- [[digital-signatures]] — Semester 1's signature model; the UTXO page adds what the signature is *for*
  (unlocking one specific output) and what it does not provide (uniqueness).
- [[bitcoin-and-cryptocurrencies-technologies-lecture-1]] — the deck that introduced the model
  (slides 12, 14, 46–47).

## Open Questions

- The deck never states a **dust threshold** or a UTXO-selection strategy; both are wallet policy, not
  consensus, and the exam slide (154) says only a gross idea of exact values is expected.
- The UTXO-set size is given only in the speaker notes as "≈170–190 M UTXOs, ~11 GB chainstate in
  2026" with an explicit "figures approximate" caveat — no slide states it.
- Whether the course expects the full verification-criteria list (slide 47, marked ⁂ optional in the
  notes) to be reproduced, or only the value and unspent rules, is not stated anywhere.
