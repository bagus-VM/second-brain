---
title: "Blockchain Fork Resolution"
tags: [concept, bitcoin-and-cryptocurrencies-technologies, semester-2, consensus, proof-of-work]
course: "Bitcoin and Cryptocurrencies Technologies"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[bitcoin-utxo-model]]"]
---

## One-line Summary

When two miners produce a block at the same height, nodes do not vote and do not negotiate: each keeps
every valid branch and switches to whichever branch has the most accumulated proof-of-work.

## Core Intuition

Proof-of-work makes history expensive to write, and that expense is the only tie-breaker Bitcoin has.
Two blocks found at nearly the same moment are both valid; nothing in either block says which miner
"meant" it. So a node holds both, keeps extending whichever it hears about first, and the moment one
branch gets a second block the other branch loses its claim to be the head of the chain. The losing
block was never invalid — it was simply outspent. Its transactions, if they are not in the winner,
go back to being unconfirmed.

The deck's phrasing is "the winner takes it all" (slide 48): a branch either becomes the main chain or
its work is discarded, including the block rewards in it. There is no partial credit and no merge.
Real settlement therefore has two tiers — inclusion in a block, and depth of blocks on top — which is
why "wait for confirmations" is the actual protocol-level advice, not a wallet superstition (slide 51).

This is also why forks are the mechanism of protocol change, not only of accidents. A soft fork makes
rules stricter so old nodes still accept new blocks; a hard fork makes them incompatible, so old and new
nodes reject each other's blocks and the network splits unless everyone upgrades (slide 50).

## Formal Definition / Statement

**Chain selection rule.** Each node maintains one or more candidate chains. Among *valid* chains it
adopts the one with the **greatest cumulative proof-of-work** — slide 46 states this as "consensus by
selecting the greatest-cumulative-work valid chain", slide 48 as "most cumulative PoW always wins".
Cumulative work is the sum of the per-block work implied by each block's difficulty target, so "most
work" coincides with "longest" only while difficulty is constant.

**Reorg.** A node that abandons chain `A` of height `h` for chain `B` of height `h' > h` (in work)
must undo the state changes of `A`'s blocks above the fork point and re-apply `B`'s. Transactions in the
abandoned blocks are not invalidated; they lose their confirmation and typically return to mempools.

**Orphan / stale block.** A valid block that is not part of the chain the network follows. Slide 48's
diagram labels exactly this: a miner broadcasts a new block, another node's main chain already holds a
competing one, and the new block is orphaned. Confirmed transactions can become unconfirmed again.

**Soft fork.** The new rules are a strict subset: transactions that were valid may become invalid, old
nodes still accept blocks built under the new rules. Examples on the slide: SegWit, Taproot.
**Hard fork.** Not backward compatible: old nodes reject new blocks and new nodes reject old ones,
which forces a minority to upgrade or stay on a minority chain, "potentially creating competing
systems" (slide 50).

**Accidental fork frequency (the deck's own estimates, slide 48).** Two blocks mined within 1 s — a
one-block tie — occurs roughly every 4 days; a tie that survives to three blocks roughly every 5 years.
These are stated as approximations, not derived in the deck.

## Key Properties

- **Eventual consistency, not instant consistency.** Different nodes can briefly disagree about the head;
  the rule converges them without any coordinator. Slide 48 calls the view "eventually consistent".
- **Depth makes reversal expensive, not impossible.** Each additional block on top multiplies the work an
  attacker must redo. The pub quiz's arithmetic (Q26) uses `p = 0.01` per height and three consecutive
  heights: `0.01^3 = 10^-6`, i.e. one in a million — its point is that accidental ties die fast.
- **The first transaction mined wins a UTXO race.** Two conflicting transactions referencing one output
  can both be valid; whichever is included in the chain the network follows makes the other permanently
  invalid, because its input is now spent (slide 29, pub quiz Q16).
- **Confirmations are depth, and depth is a business decision.** One confirmation is a policy, six is a
  convention for exchanges; the deck's advice is at least one, more for larger value (slides 51, 53).
- **Not every fork is an attack or an accident.** The 2013 event was a database-behaviour disagreement
  between Bitcoin Core 0.7 and 0.8; the fix was to roll back to the 0.7 chain and discard the 0.8 branch
  — 24 blocks deep (slide 48).
- **Rule changes have a history.** Slide 50 lists accepted changes: 2010 `OP_NOP` additions, 2013 the
  BerkeleyDB → LevelDB migration, 2018 a security fix for Bitcoin 0.15's double-spend bug, plus the
  SegWit soft fork and the Bitcoin Cash / Bitcoin Satoshi Vision hard forks out of the 2015–2017 block
  size war.

## Worked Example

**A two-block race, reconstructed from slides 48–49.** Block `N` is agreed. Two miners find `N+1a` and
`N+1b` within a second of each other, both valid, both spending the same UTXO differently:

    height N     : agreed head, UTXO X unspent
    N+1a         : tx1 spends X → Alice      (miner A)
    N+1b         : tx2 spends X → Karel      (miner B)
    step 1: nodes that hear N+1a first build on it; nodes that hear N+1b first build on it.
            Both branches are valid; the network has two heads.
    step 2: a miner extends N+1b with N+2b.
            Branch a now has less cumulative work ⇒ every node switches to b.
    step 3: N+1a is orphaned. tx1 is not invalid — X is simply spent by tx2 in the adopted
            chain, so tx1 can never confirm. If tx1 were unrelated to tx2, it would return
            to the mempool and be mined again later.
    step 4: Alice's payment is confirmed only when a block containing it is buried under
            enough subsequent work.

That is the "already confirmed txs can be unconfirmed" arrow on slide 48, and the reason pub quiz Q19
answers "block 101 and every later block": changing one transaction changes the Merkle root, hence the
header hash of 101, hence the `prev_block_hash` stored in 102, and so on to the tip. Rewriting the past
means rewriting the whole future, and redoing all of its proof-of-work.

**The 2013 case, in the deck's numbers.** Core 0.7 and 0.8 disagreed about a database limit, the network
split at a block height, and the resolution was to declare the 0.8 chain invalid and roll back **24
blocks** (slide 48, dated 11 March 2013 on the slide). Consensus was restored by coordinated downgrade,
not by work — a useful counterexample to "the rule always resolves it alone".

## Common Pitfalls

- **Saying "the longest chain wins".** It is the most *work*; at equal difficulty the two coincide, which
  is why the shorthand survives, but an exam answer that omits cumulative work is incomplete.
- **Treating a confirmation as final.** Confirmation means "in a block of the current best chain". One
  confirmation plus a competing block is exactly the scenario the quiz drills (Q18).
- **Thinking nodes vote, or that the sender's timestamp decides.** They do not; there is no trusted
  timestamp in a transaction, and nodes only choose among valid chains (pub quiz Q16).
- **Confusing orphaned with invalid.** An orphan was valid when it was mined; it lost a work race.
- **Mixing up soft and hard forks.** "Old nodes still accept new blocks" is the test for a soft fork; the
  reverse answer is the classic exam trap.
- **Believing a 51 % attacker can steal or mint.** A majority can reorg recent blocks, double-spend its
  own coins and censor, but cannot spend others' coins or create coins beyond the subsidy, because
  signatures and full-node validation still apply (slide 52, pub quiz Q35).
- **Forgetting policy versus consensus.** Mempool behaviour (first-seen, RBF replacement, minimum relay
  fee) is local policy; the fork rule is consensus (slide 51).

## Connections

- [[bitcoin-utxo-model]] — "spent" is relative to a chain, so a reorg can un-spend an output.
- [[lightning-payment-channel]] — channels pre-sign transactions precisely because confirmation depth is
  slow; a reorg during a force close is the scenario watchtowers are built for.
- [[consensus]] — Semester 2's abstract consensus problem; Bitcoin buys agreement with work instead of
  rounds, and gives up instant finality.
- [[safety-and-liveness-properties]] — Bitcoin's chain rule is eventual agreement (liveness) with
  probabilistic, not absolute, safety.
- [[bitcoin-and-cryptocurrencies-technologies-lecture-1]] — the deck, slides 46–53.

## Open Questions

- The deck's "≈ 4 days" and "≈ 5 years" tie frequencies are asserted without a derivation, and no stale
  rate is given; a Poisson calculation would have to be supplied to defend the numbers.
- Slide 49 is titled "Fork Resolution" with a diagram only, so the visual argument for the rule is not
  recoverable from the text extraction.
- The security-budget discussion (slides 52–53) treats declining subsidy as an open economic problem;
  the exam slide (154) puts such consequences out of scope, so how much of it is examinable is unclear.
