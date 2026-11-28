---
title: "Lightning Payment Channel"
tags: [concept, bitcoin-and-cryptocurrencies-technologies, semester-2, lightning-network, layer-2]
course: "Bitcoin and Cryptocurrencies Technologies"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[bitcoin-transaction-script]]", "[[blockchain-fork-resolution]]"]
---

## One-line Summary

Two parties lock coins in one on-chain 2-of-2 output and then keep re-signing a redistribution of that
output off-chain, so a payment is a new signature rather than a new block.

## Core Intuition

The blockchain is a shared clock that costs money to write. A coffee purchase does not deserve a block;
it deserves a signature. A payment channel is the smallest machine that gives you that: both parties
put coins into a single output that needs both signatures to spend, then they write — and counter-sign —
a transaction that splits the output differently. Only the split changes. Nothing is broadcast. If both
parties are honest, the funding transaction is the first and last thing the chain ever sees.

The hard part is not the split, it is the past. Every payment leaves an older, still-valid signed
transaction in the other party's hands, and that older transaction says "I get more". So each new state
comes with a revocation key for the previous one: publish a superseded state and the counterparty can
take the whole channel as a penalty, after a delay long enough for them to notice. The delay is the
entire safety mechanism — roughly one day in the deck's numbers (144 blocks), which is why a node that
goes offline needs a watchtower.

Routing extends the same primitive. To pay someone you are not connected to, the payment hops through
channels, and each hop is secured by an HTLC — a conditional payment that releases the money when a
preimage is revealed and returns it when a timeout expires. The receiver chooses the preimage, so the
same secret that unlocks the last hop unlocks every hop backwards; nobody in the middle learns who is
paying whom.

## Formal Definition / Statement

**Funding transaction.** One on-chain transaction. Its output of value `channel_capacity` is a P2WSH
whose witness program is `hash("2 <A_pubk> <B_pubk> 2 CHECKMULTISIG")`, i.e. a 2-of-2 multisig; any
change goes back to the opener (slide 66). Establishment is a handshake: `open_channel` (public keys,
capacity) → `accept_channel` → `funding_created` → `funding_signed` → `funding_locked` (slide 67).

**Commitment transaction.** Spends the funding output; outputs are the balance split between the two
parties. It **references the funding transaction even before that transaction is in a block**, which is
why txid stability matters (slides 31–32, 66).

**Channel state.** `capacity` is fixed and public; the *balance distribution* is neither published nor
gossiped (slide 68). A payment is a new pair of commitment transactions, produced locally, with no
on-chain transaction (slide 67).

**Revocation.** Each payment exchanges revocation keys for the state being replaced. A commitment output
to the local party is spendable either by that party after a relative timelock, or **immediately by the
remote party holding the revocation key** (slides 71, 73). Publishing a revoked commitment lets the
counterparty claim the entire channel capacity, not just the disputed amount.

**HTLC (hash time-locked contract).** An output conditioned on either (a) the payment preimage plus a
signature, or (b) a timeout after which the sender reclaims it (slide 72). The receiver knows the
preimage; the sender gets the timeout. Timeouts are on the order of 15 minutes to an hour.

**Invoice (BOLT 11).** Recipient-generated: amount, `payment_hash`, expiry, recipient pubkey,
description, fees, routing hints, fallback on-chain address, where `payment_hash = SHA256(preimage)` and
`preimage` is a 32-byte random secret (slide 69). An invoice is payable once; after settlement the hops
have seen the preimage.

**Closing.** Mutual close: a 2-of-2 spend with no timelock and no revocation — cheap and preferred.
Forced close: publish the latest commitment, wait out the delay, and lose everything if the state was
already revoked (slide 75).

**Routing.** Nodes gossip channels (capacity, fees, not balances). Fee per hop is `base_fee +
fee_rate × amount`; pathfinding minimises the accumulated fee, not hop count, and "path ≠ route": the
sender tries pre-computed paths sequentially because balances are unknown (slide 68). Onion routing
(BOLT 4) means each hop decrypts only its own layer and learns only its predecessor and successor
(slide 70).

## Key Properties

- **One on-chain transaction to open, usually none to close.** Closing is only needed on disagreement;
  in the deck's words a channel can run "forever" with no further fee (slide 75).
- **Payments are instant and cheap because they are not transactions.** Fees of 0–1 sat, or none, on the
  Lightning leg (slide 65).
- **The delay is the security budget.** `to_self_delay` ≈ 144 blocks gives the honest party time to
  react; a pre-signed penalty transaction spends the revoked output with the revocation key.
- **Being online is a duty, not a preference.** Offline means the counterparty may try to force-close an
  old state; watchtowers watch the chain and punish on your behalf (slide 80).
- **Liquidity is directional.** Capacity is not spendable balance: to receive you need inbound liquidity,
  which is why custodial wallets and LSPs exist and why "no liquidity required" is listed as a goal the
  protocol has not met (slides 83, 95).
- **Anchors solve fee negotiation.** A 330-sat output is added to commitment transactions so a later
  CPFP child can raise the fee at broadcast time; a fixed fee agreed weeks earlier may be far too low
  when a force close finally happens (slide 179).
- **Splicing removes the open/close cycle.** Funds can be added to or removed from a channel without
  closing it — implemented in some wallets (Phoenix), not universal (slide 79).

## Worked Example

**A balance update, reconstructed from slides 66–67, 71.** The deck shows the structure and gives no
numbers, so the values below are constructed to make the mechanism explicit. Channel capacity
1 000 000 sat, funded entirely by A:

    funding tx     : 1 000 000 sat → P2WSH(2-of-2 A,B)      [one on-chain tx, one fee]
    commitment #0  : to_A 1 000 000 sat | to_B       0 sat
    A pays B 50 000: sign a new commitment, A keeps the old one
    commitment #1  : to_A   950 000 sat | to_B  50 000 sat   [nothing broadcast]
    B pays A 30 000: sign another new commitment
    commitment #2  : to_A   980 000 sat | to_B  20 000 sat

Three states now exist in signed form. With `#2` current, both parties hold each other's revocation key
for `#1` and `#0`. If A broadcasts `#0` claiming the full 1 000 000 sat, B spends A's output with the
revocation key and takes the whole capacity — the penalty is not the disputed 50 000 sat, it is
everything. That asymmetry is what makes cheating irrational rather than merely detectable.

**The deck's HTLC split (slide 72), read literally.** Input: one 2-of-2 output of 1 000 sat. Outputs:
350 sat to A (`to_self` after 1 day, or `to_remote` with B's revocation key), 600 sat to B, and a 50 sat
HTLC spendable by B with the preimage and its signature, or by A after the timeout. The printed numbers
sum to 950 sat; the remaining 50 sat is not accounted for on the slide and is presumably fee and/or
anchor output. That gap is the slide's, not a reconstruction error.

## Common Pitfalls

- **"Every Lightning payment is a transaction."** It is a signature over a replacement commitment. The
  chain sees the funding output once.
- **Reading capacity as spendable balance.** A 1 M sat channel with everything on A's side cannot receive
  a single satoshi until A spends something or someone provides inbound liquidity.
- **Forgetting the delay is relative.** `to_self_delay` counts blocks from the commitment's confirmation,
  which is why a breach has a window measured in blocks, not in wall-clock days.
- **Assuming a revoked state is invalid.** It is perfectly valid — that is the point. It is *punishable*.
- **Thinking one confirmation settles a force close.** A reorg during the delay can still change what
  the penalty transaction sees; this is the direct link back to [[blockchain-fork-resolution]].
- **Reusing an invoice.** BOLT 11 invoices are single-use; the preimage becomes known to the route.
- **Confusing path with route.** The sender knows the graph, not the balances, so the chosen path may
  fail mid-way and the next candidate path is tried.

## Connections

- [[bitcoin-transaction-script]] — CSV/CLTV timelocks, 2-of-2 multisig and the revocation branch are all
  script; SegWit's txid stability is what makes commitment chaining possible.
- [[bitcoin-utxo-model]] — a channel is one UTXO with a two-party spending condition.
- [[blockchain-fork-resolution]] — confirmation depth is the reason channels exist, and reorgs are the
  reason force closes are delicate.
- [[schnorr-signatures-and-musig2]] — MuSig2-style aggregation is what makes a 2-of-2 channel look like a
  single-key output, and PTLCs (slide 185) replace the hash in an HTLC with a curve point.
- [[bitcoin-and-cryptocurrencies-technologies-lecture-1]] — the deck, slides 64–83.

## Open Questions

- Fee accounting inside a commitment is never stated numerically; the 1 000 → 950 sat gap on slide 72 is
  unexplained in the material.
- The commitment format is presented "still simplified"; whether the course expects anchor outputs,
  `to_remote` key derivation and the two-stage HTLC transactions by name is not stated.
- Channel factories and multi-party channels appear on slide 79 as "seems to be outdated ⇝ Ark, Spark"
  with no argument; the judgement is the lecturer's, and the deck offers no comparison.
