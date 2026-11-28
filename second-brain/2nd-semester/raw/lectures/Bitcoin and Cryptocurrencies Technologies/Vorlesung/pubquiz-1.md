# Blockchain Lecture Quiz: Bitcoin basics

---

## Part A: Warm-up

### Q1. The pizza transaction
- Type: numeric (CZK)
- Time: 2 min
- Picture: optional, a photo of two pizzas with the caption "22 May 2010"

On 22 May 2010, a programmer paid 10,000 BTC for two pizzas ("Bitcoin Pizza Day"). How much would those 10,000 BTC be worth in CZK today?

Answer: 10,000 x (live BTC price in CZK at the time of the quiz, e.g. from mempool.space or any exchange). Suggested tolerance: +/- 10 %.

Key message: Bitcoin has a market price that changes all the time, and its purchasing power has changed hugely since the early days. The protocol fixes the supply, not the price.

Source: Not in the slides or notes (general knowledge). Related: Slide 7 (fixed supply, hard money)

### Q2. Bitcoin and satoshi

- Type: single choice
- Time: 1 min
- Picture: none

How many satoshis (sat) make up 1 BTC?

- [ ] 1,000,000 sat
- [ ] 10,000,000 sat
- [x] 100,000,000 sat
- [ ] 1,000,000,000 sat

Key message: The satoshi is the base unit of the protocol (one hundred millionth of a BTC). All amounts are integers in satoshis, which avoids floating point rounding errors.

Source: 

### Q3. Total supply

- Type: single choice
- Time: 1 min
- Picture: none

What is the maximum number of bitcoins that can ever exist?

- [ ] about 210 thousand
- [ ] about 2.1 million
- [x] about 21 million
- [ ] about 210 million

Key message: The issuance schedule is fixed by the protocol rules: the subsidy started at 50 BTC and halves every 210,000 blocks. Because rounding happens in whole satoshis, the real total is slightly below 21 million. The order of magnitude matters, not the exact number.

Source: Slide 7 (hard cap: 21 million); Slide 16 (halving)

### Q4. Bitcoins mined so far

- Type: single choice
- Time: 2 min
- Picture: optional, a chart of the bitcoin supply over time (a curve rising steeply at first and flattening towards 21 million, with a step at each halving)

Roughly how many bitcoins have been mined so far (out of total 21 million)?

- [ ] about 200 thousand
- [ ] about 2 million
- [x] about 20 million
- [ ] about 200 million

Answer note: about 19.7 million BTC existed at the April 2024 halving, and roughly 20 million in 2026 (more than 95 % of the maximum supply).

Key message: Almost all bitcoins already exist, even though issuance continues until about 2140. Because of halving, most coins were issued in the first years and new issuance now adds very little to the supply.

Source: Slide 16 (each block emits new bitcoins, halving);

### Q5. Why do miners mine?

- Type: single choice
- Time: 2 min
- Picture: none

Miners spend a lot of money on hardware and electricity. What is their main incentive to do it, and to follow the rules while doing it?

- [ ] They are paid a fixed salary by the Bitcoin developers.
- [ ] They mine voluntarily to support the network and get nothing in return.
- [x] The block reward (subsidy plus fees), paid only if nodes accept their block.
- [ ] They earn interest on the bitcoins they already hold.

Key message: Mining is a business driven by self-interest. The miner pays themselves the reward (subsidy plus fees) in the coinbase transaction, the first transaction of the block: the subsidy creates new coins, the fees move existing coins from users to the miner. Every node checks the block, so a miner who breaks the rules gets a rejected block, loses the reward and has wasted the electricity. The most profitable strategy is to play honestly.

Source: Slide 14 (coinbase tx: reward for the winning miner, block fee + sum of tx fees); Slide 16;

### Q6. Current block subsidy

- Type: single choice
- Time: 1 min
- Picture: none

How many new bitcoins does the block subsidy create in each block today (since the 2024 halving)?

- [ ] about 0.03 BTC
- [ ] about 0.3 BTC
- [x] about 3 BTC (3.125 BTC)
- [ ] about 30 BTC

Key message: The subsidy started at 50 BTC in 2009 and has halved four times: 50, 25, 12.5, 6.25, 3.125 BTC. Every halving cuts the new supply, and fees become relatively more important for miners.

Source: Slide 16 (each block, new bitcoins emitted, halving);

### Q7. How often does the subsidy halve?

- Type: single choice
- Time: 1 min
- Picture: none

How often is the block subsidy halved?

- [ ] Every 2,016 blocks (about 2 weeks)
- [ ] Every 21,000 blocks (about 5 months)
- [x] Every 210,000 blocks (about 4 years)
- [ ] Every 2,100,000 blocks (about 40 years)

Key message: Halving is defined in blocks, not in calendar time; "4 years" is only an approximation from the 10-minute average. Do not confuse it with the difficulty adjustment, which happens every 2,016 blocks.

Source: Slide 16 (halving, retargeting every 2016 blocks);

### Q8. When is the last bitcoin mined?

- Type: single choice
- Time: 1 min
- Picture: none

Roughly when will the last new bitcoin (the last non-zero block subsidy) be mined?

- [ ] around 2040
- [ ] around 2100
- [x] around 2140
- [ ] around 2200
- [ ] around 2400
- [ ] never, new bitcoins will be created forever

Key message: After the subsidy ends, miners are still paid through transaction fees. The end of the subsidy does not mean the end of block production.

Source: Slide 7 (until 2140);

### Q9. The whitepaper

- Type: single choice
- Time: 1 min
- Picture: none

In which year was the Bitcoin whitepaper "Bitcoin: A Peer-to-Peer Electronic Cash System" by Satoshi Nakamoto published?

- [ ] 1998
- [x] 2008
- [ ] 2013
- [ ] 2017

Key message: Bitcoin combined building blocks that already existed (hash functions, digital signatures, Merkle trees, proof of work) into one payment system with a publicly verifiable history.

Source: Slide 10;

---

## Part B: Transactions, UTXO and blocks

### Q10. UTXO, transaction and block

- Type: single choice
- Time: 2 min
- Picture: yes. Three transactions drawn as boxes with inputs on the left and outputs on the right. Arrows go from an output of one transaction to an input of a later one. Unspent outputs are highlighted as UTXOs. The transactions sit inside a block rectangle.

Which statement correctly describes the relationship between a UTXO, a transaction and a block?

- [ ] A UTXO is a group of transactions, and a block is the account balance of one user.
- [ ] A transaction contains blocks, and each block holds one UTXO.
- [x] A block contains transactions; a transaction spends UTXOs and creates new ones.
- [ ] A UTXO is an account that stores the balance of one address.

Key message: Bitcoin has no accounts, only outputs. A UTXO is an unspent output of an earlier transaction, with a value and a spending condition. A transaction spends existing UTXOs as its inputs and creates new UTXOs as its outputs, and blocks put transactions into an agreed order. The wallet balance is just the sum of UTXOs the wallet can spend.

Source: Slide 11 (no account balance, only txs recorded into the blockchain); Slide 12 (UTXO); Slide 14 (inputs and outputs);

### Q11. Two signed transactions spending the same coin

- Type: single choice
- Time: 2 min
- Picture: none

Alice signs two transactions that spend the same UTXO: one pays Bob and the other pays Karel. Which statement is true?

- [ ] The second signature is automatically invalid.
- [x] Both signatures can be valid, but at most one transaction gets confirmed.
- [ ] Both transactions get confirmed and the value is split between Bob and Karel.
- [ ] The transaction broadcast to more nodes wins permanently.

Key message: A signature proves authorization, but it does not prevent double spending. Both signatures can be valid, but a UTXO can be spent only once, so at most one of the transactions can be part of a valid blockchain history. Double spending is prevented by the validation rules together with consensus on a single history.

Source: Slide 12;

### Q12. Computing the change

- Type: numeric (satoshi)
- Time: 2 min
- Picture: optional, a diagram of one transaction with 2 inputs (40,000 and 30,000 sat) on the left and 2 outputs (Bob 50,000, change "?") on the right, with the fee shown as the difference

Alice's wallet has two UTXOs worth 40,000 sat and 30,000 sat. They want to pay Bob 50,000 sat with a fee of 1,000 sat and use both UTXOs as inputs. How many satoshis must the change output contain?

Answer: 19,000 sat

Key message: A UTXO is spent as a whole. The change must be returned as an explicit new output, and fee = sum of inputs - sum of outputs.

Source: Slide 12 (change returned as tx output); Slide 14;

### Q13. Forgotten change output

- Type: single choice
- Time: 2 min
- Picture: none

Same situation as in the previous question, but the wallet has a bug and creates only the output for Bob (50,000 sat), with no change output. What happens if the transaction is confirmed?
(Previously: Alice's wallet has two UTXOs worth 40,000 sat and 30,000 sat. She wants to pay Bob 50,000 sat with a fee of 1,000 sat and uses both UTXOs as inputs).

- [ ] The network notices the mistake and returns 19,000 sat to Alice.
- [ ] The transaction is invalid because there is no change output.
- [x] The miner can collect 20,000 sat as the fee.
- [ ] Bob receives the remaining 20,000 sat.

Key message: The protocol does not know about "change". Whatever is not assigned to an output becomes the fee.

Source: 

### Q14. A new address offline

- Type: single choice
- Time: 2 min
- Picture: none

You are hiking in the mountains without internet. You generate a new receiving address in your mobile wallet and give it to a friend. Can the friend send bitcoins to it?

- [ ] No, the address must first be registered on the blockchain.
- [ ] No, a node must approve the new address first.
- [x] Yes, the address is computed locally and needs no registration.
- [ ] Only after the next block confirms the new address.

Key message: An address is not an account. It is an encoding of a spending condition that your wallet derives from your keys locally, without contacting the network and before anyone has sent funds to it.

Source: Slide 17;

### Q15. Still offline: can your friend spend the same bitcoins twice?

- Type: single choice
- Time: 2 min
- Picture: optional, a timeline with you offline in the mountains. Your friend broadcasts transaction 1 (to you) and later transaction 2 (to another friend), both spending the same UTXO.

You are still offline in the mountains. Your friend sends bitcoins to your new address and tells you it is done. Shortly afterwards, they sign another transaction that sends the same bitcoins (the same UTXO) to another friend. Can this happen?

- [ ] No, once they send the bitcoins, the bitcoins are stored in your address, so your friend cannot use them again.
- [ ] No, your wallet must be online to accept a payment, so the first transaction does not exist yet.
- [ ] Yes, and both you and the other friend receive the bitcoins.
- [x] Yes, they can broadcast both, but only one can be confirmed in the blockchain.

Key message: You do not need to be online to receive a payment, but you need the network to verify it. Your friend can sign and broadcast both transactions, and double spending is not prevented by the recipient or by the signature. It is prevented by consensus: in one valid history, a UTXO can be spent only once, and the first transaction mined wins. While offline you cannot tell which one, so you are safe only when you see your payment confirmed, ideally several blocks deep.

Source: Slide 29 (the first tx mined wins); Slide 51 (always wait for at least 1 confirmation);

### Q16. Two conflicting transactions: who picks the winner?

- Type: single choice
- Time: 2 min
- Picture: optional, one UTXO with two arrows: transaction 1 (to you) and transaction 2 (to another friend). Both are marked "valid signature". A question mark points to the next block.

Your friend's wallet has a bug (or your friend is cheating). It creates two transactions that spend the same UTXO: transaction 1 pays you and transaction 2 pays another friend. Both are correctly signed and broadcast at about the same time. Who decides which one is the "correct" one?

- [ ] The sender, because the transaction they signed first (with the earlier timestamp) is the correct one.
- [ ] The recipient who sees their transaction first and accepts it.
- [ ] The nodes, by a majority vote on which transaction arrived first.
- [x] Nobody in advance: the one a miner includes in a block wins.

Key message: Bitcoin does not know who "meant" what. A transaction has no trusted timestamp and both signatures are equally valid. Nodes may keep different versions in their mempools (usually the first one they saw, or a replacement with a higher fee). The conflict is resolved only by the block: the transaction a miner includes first (in the chain the network follows) wins, and the other becomes invalid because its input is already spent. Even that is final only after enough confirmations, because a competing chain could still include the other one.

Source: Slide 29 (the first tx mined wins); Slide 12; Slide 51 (wait for confirmations);

### Q17. You are the buyer: should you wait for confirmations?

- Type: single choice
- Time: 2 min
- Picture: optional, a cartoon of you riding the bike down the mountain while your phone shows "0 confirmations".

A friend sells you their old bike. They hand you the bike and you send them the bitcoins from your wallet. Do you need to wait for confirmations before you ride away?

- [ ] Yes, you must wait for 6 confirmations, otherwise the bike is not legally yours.
- [ ] Yes, otherwise the network can take the bitcoins back from you.
- [x] Not really. You already have the bike, so the risk is on the seller.
- [ ] Yes, you must stay online until the seller's wallet has downloaded the transaction.

Key message: Confirmations protect the one who receives the payment, not the one who sends it. The risk that the payment does not end up in the blockchain is on the seller. Each side has a different motivation: an honest buyer only wants the payment to confirm eventually (for example, with a high enough fee), while a dishonest buyer would like to reverse it. The protocol does not know who is honest, so the seller has to protect themselves by waiting.

Source: Slide 51 (always wait for at least 1 confirmation);

### Q18. You are the seller: is one confirmation enough?

- Type: single choice
- Time: 3 min
- Picture: yes. Block N with two child blocks side by side: N+1a contains transaction 1 (to you), N+1b contains transaction 2 (the same UTXO, back to the buyer's other address). Then block N+2 extends N+1b, and N+1a is greyed out as "stale". Transaction 1 is marked "invalid, input already spent".

Now it is the other way round. You are selling your bike in the mountains and you need the money for the cable car down. The buyer's wallet is "a bit buggy" (or the buyer is not as honest as they look), and it may also have signed a second transaction that spends the same UTXO. You finally get online and see that a freshly mined block contains your transaction: 1 confirmation. The buyer is in a hurry. Do you hand over the bike?

- [ ] Yes, a transaction that has been in a block once is confirmed forever.
- [ ] Yes, if the other transaction were ever confirmed, both of you would keep the bitcoins.
- [x] No, better wait for a few more blocks, a competing block may still win.
- [ ] It does not matter. If there is a double spend, the nodes reject both transactions.

Key message: A confirmation means "in a block of the current best chain", not "final". Another miner may have found a competing block at the same time, containing the other transaction. If the next block is built on that one, the network switches to that chain, your block becomes stale and your payment is invalid. Each further block on top of yours makes such a reversal much less likely. How long to wait depends on the value at risk: a few blocks for a bike, more for a car (exchanges typically wait for 6).

Source: Slides 48 and 49 (forks, the chain with the most work wins); Slide 51 (always wait for at least 1 confirmation); Slide 53 (exchanges require more confirmations);

### Q19. Changing one old transaction

- Type: single choice
- Time: 3 min
- Picture: yes. Four blocks (1, ..., 100, 101, 102, 103) drawn left to right, block 103 being the newest. 
An arrow points from each prev_block_hash to the previous block. In block 101 one transaction is marked "changed". Do not show any other consequences in the picture.

Facts: each block header contains the hash of the previous block header (prev_block_hash) and the Merkle root, a hash computed from all transactions in the block. The block's ID is the hash of its header.

Someone changes one transaction in block 101. Which blocks must also be changed so that the whole chain is consistent again?

- [ ] Only block 101.
- [ ] Block 101 and five previous blocks (six in total).
- [x] Block 101 and every later block, up to the newest one.
- [ ] All blocks from the very first block onward.

Key message: Changing a transaction changes the Merkle root, so the header and the hash of block 101 change. Block 102 stores the old hash, so it must be changed too, which changes its own hash, and the change ripples forward to the newest block. Changing the past means rewriting the whole future. The newest block's hash therefore commits to the entire history, and proof of work makes rewriting all those blocks expensive.

Source: Slide 15 (ordered back-linked list of blocks, block id = SHA256(SHA256(block_header)), Merkle tree);

---

## Part C: Consensus in decentralized network (additional filtered)

### Q23. Half of the miners switch off

- Type: numeric (minutes)
- Time: 2 min
- Picture: none

Real-world scenario: in 2021, China banned bitcoin mining and a large share of the network's hashrate went offline within weeks. Assume the hashrate suddenly drops to exactly half and the difficulty has not been adjusted yet. What is the average time between blocks until the next difficulty adjustment?

Answer: 20 minutes

Key message: Difficulty is recalculated only every 2016 blocks (about 2 weeks). Until then, half the hashrate means blocks take twice as long. After the adjustment, the interval returns to about 10 minutes.

Source: Slide 16 (retargeting every 2016 blocks);

### Q26. How likely is a long accidental fork?

- Type: numeric (probability)
- Time: 3 min
- Picture: optional, two parallel branches of 3 blocks each (N+1a, N+2a, N+3a and N+1b, N+2b, N+3b) growing from the same block N.

Assume that the probability that two miners find a block at the same height at almost the same time (an accidental fork) is p = 0.01, i.e. 1 % per block. What is the probability that this happens at 3 consecutive heights, so that the two branches stay tied for 3 blocks in a row? Assume the events are independent.

Answer: p^3 = 0.01^3 = 0.000001 (one in a million). Accept any equivalent form (10^-6, 0.0001 %).

Answer note: 1 % is a rough, easy number. The real stale-block rate was around this level in the early years and is much lower today, because blocks spread through the network faster.

Key message: Accidental forks happen, but a fork that lasts several blocks is exponentially unlikely: each extra block multiplies the probability by p. This is why natural forks almost always resolve after one block, and why waiting for a few confirmations is enough against bad luck. A deliberate attacker with a lot of hashrate is a different story (see the 51 % question).

Source: Slides 48 and 49 (fork resolution);


### Q35. What can a 51 % attacker do?

- Type: multiple choice
- Time: 2 min
- Picture: none

An attacker controls the majority of the hashrate. What can they do?

- [x] Reorganize recent blocks.
- [x] Double-spend their own coins.
- [x] Censor selected transactions or addresses.
- [ ] Spend other people's coins without their keys.
- [ ] Create new coins beyond the subsidy, accepted by full nodes.

Key message: A hashrate majority gives control over the order of valid transactions, not the right to break the rules. Signatures and full node validation still protect funds.

Source: Slide 52 (51 % attack);

### Q41. Wallets and backups

- Type: multiple choice
- Time: 3 min
- Picture: none

Which statements are true?

- [ ] A hardware wallet stores the bitcoins themselves.
- [x] An attacker with your seed does not need your device's PIN.
- [x] With a 3-of-5 Shamir backup, any 3 of the 5 shares are enough to recover.
- [ ] You should choose 12 memorable words yourself as your seed.
- [ ] Losing the hardware device always means losing the funds.

Key message: Wallets store keys, not coins. Whoever can produce valid signatures controls the funds, so protecting the backup matters as much as protecting the device.

Source: Slides 17 and 55 (wallets store keys, not coins; HD wallet; seed backup; Shamir 3-of-5);

### Q49. Bitcoin throughput
 
- Type: single choice
- Time: 1 min
- Picture: A narrow single-lane road next to a wide highway, no labels.
Roughly how many transactions per second can the Bitcoin base layer process?
 
- [ ] About 0.1 transactions per second
- [x] About 7 transactions per second
- [ ] About 4,000 transactions per second
- [ ] About 20,000 transactions per second
Key message: Bitcoin's base layer handles about 7 tx/s, compared to VISA's thousands. Three confirmations take about 30 minutes and fees vary a lot. This is the blockchain trilemma: decentralization, security and scalability cannot all be maximised. Scaling is left to L2 protocols such as Lightning.
 
Source: Slide 63 (scalability ~7 tx/s, VISA 4000 ↗ 20000 tx/s, blockchain trilemma, ⇝ L2 protocols)