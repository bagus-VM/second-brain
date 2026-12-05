---
title: "Semester 2 — Master Index"
tags: [meta, index, semester-2]
status: current
last_updated: 2026-12-05
---

# Semester 2 — Master Index

> Maintained by Professor White. Generated from note frontmatter; re-run `vault/tools/generate_index.py` after an ingest.

**Courses:** 10 registered · **Concept pages:** 201 · **Topic pages:** 96

---

## Courses

| Course | Professor | Exam | Page |
|--------|-----------|------|------|
| [[advanced-it-security]] | Posegga | 11.02.2027 (sheet said 05.04.2027 — retake unresolved) | active |
| [[ai-engineering-lab]] | — | report-based | active |
| [[bitcoin-and-cryptocurrencies-technologies]] | — | 12.02.2027 | active |
| [[dependable-distributed-systems]] | Reiser | 16.02.2027 | active |
| [[introduction-to-deep-learning]] | Lemmerich | 05.02.2027 | active |
| [[mining-software-repositories]] | Herbold | 10.02.2027 / 22.03.2027 (2nd preliminary) | active |
| [[reverse-and-reengineering]] | Hammer | 23.02.2027 (Campus Portal, 90 points / 90 min) | active |
| [[search-based-software-engineering]] | Fraser | 08.02.2027; written or oral depends on participant count | active |
| [[seminar-hardware-security-iot]] | Anagnostopoulos | 04.01.2027 paper / 15.02.2027 talk | active |
| [[virtual-machines-and-runtime-systems]] | Größlinger | 18.02.2027 (sole date) | active |

## Concept Pages by Course

### Search-Based Software Engineering

| Page | Summary | Sources | Status |
|------|---------|---------|--------|
| [[crossover-operators]] | Recombination merges the genetic material of two (or more) parents into offspring; the operator and its rate are design choices tied to t… | 2 | current |
| [[evolutionary-algorithm]] | An evolutionary algorithm keeps a population of candidate solutions and iterates select → recombine → mutate → select, so several regions… | 2 | current |
| [[fitness-landscape]] | A fitness landscape is the search space with a fitness value attached to every solution and a neighbourhood relation between solutions —… | 3 | current |
| [[generational-distance-and-igd]] | Once a run returns a whole front, quality has to be measured against another front: GD asks how close each returned solution is to a refe… | 2 | current |
| [[hill-climbing]] | Hill climbing picks the best neighbour and moves there, repeating until no neighbour is better — cheap, monotone, and therefore certain t… | 3 | current |
| [[memetic-algorithm]] | A memetic algorithm combines global (evolutionary) search with local search: the global search jumps out of local optima and the local se… | 2 | current |
| [[metaheuristics]] | A metaheuristic is an approximation algorithm that gives a good answer in acceptable time without any guarantee of optimality: it makes n… | 2 | current |
| [[multi-objective-optimisation]] | When a problem has several objectives you either squash them into one number with weights or turn all but one into constraints, and both… | 2 | current |
| [[mutation-operators]] | Mutation delivers a new genotype from one parent by a random change, and its randomness — not any sense of direction — is what distinguis… | 2 | current |
| [[nsga-ii]] | NSGA-II runs an ordinary GA whose selection is decided first by which Pareto front a solution sits in and then, inside a tied front, by h… | 2 | current |
| [[parent-selection]] | Selection decides which individuals reproduce (parent selection) and which survive into the next generation (survivor selection); it is r… | 2 | current |
| [[pareto-optimality]] | A solution is Pareto-optimal when nothing else is at least as good in every objective and strictly better in at least one, so the "best"… | 2 | current |
| [[population-topology]] | The population is the evolving unit — a multiset of individuals that may carry a spatial structure (a cellular grid, or islands linked by… | 2 | current |
| [[sbse-paradigm]] | Search-based software engineering treats software-engineering problems as optimisation problems — you define a representation, a fitness… | 2 | current |
| [[search-algorithm-evaluation]] | A randomised algorithm produces a distribution, not a number — so comparing two of them requires repeated independent runs, a significanc… | 3 | current |
| [[simulated-annealing]] | Simulated annealing accepts worsening moves with probability p = min(1, e^(−ΔE/T)) and lowers T over time, so the search roams early and… | 3 | current |
| [[software-module-clustering]] | Software module clustering recovers a system's decomposition by partitioning its module dependency graph so that cohesive nodes share a c… | 2 | current |
| [[tabu-search]] | Tabu search always moves to the best non-forbidden neighbour — even if it is worse than the current solution — and keeps a short-term mem… | 2 | current |

### Introduction to Deep Learning

| Page | Summary | Sources | Status |
|------|---------|---------|--------|
| [[activation-functions]] | An activation function replaces the perceptron's step with a differentiable non-linearity — sigmoid, tanh, ReLU, Leaky ReLU or GELU — whi… | 2 | current |
| [[backpropagation]] | Backpropagation is the efficient computation of ∂L/∂w for an arbitrary network by walking the computation graph backward: each node multi… | 1 | current |
| [[binary-cross-entropy]] | Binary cross-entropy is the negative log-likelihood of a Bernoulli model — L = −y log ŷ − (1−y) log(1−ŷ) — and it is the right loss for a… | 1 | current |
| [[class-imbalance]] | When the positive class is rare, accuracy is a base-rate artefact rather than a result — the classifier that never says "positive" scores… | 1 | current |
| [[classification-metrics]] | Four numbers decide whether a detector is any good, and on security data the most quoted one is the least informative: L2's credit-card m… | 2 | current |
| [[clustering-and-dimensionality-reduction]] | Unsupervised learning works on the features alone, and the lecture names three jobs for it — grouping similar instances, compressing them… | 1 | current |
| [[computation-graphs]] | A computation graph decomposes a loss into atomic assignments over input, parameter and compute nodes; the forward pass evaluates it to g… | 4 | current |
| [[cross-validation]] | One train/test split gives one noisy number; k-fold cross-validation rotates which fold is held out, scores k times, and averages — so th… | 1 | current |
| [[decision-trees]] | Ask one attribute at a time, greedily from the top, and let the leaves carry the class labels — a model you can read out loud, and the ba… | 1 | current |
| [[deep-learning-history-timeline]] | Deep learning is eighty years of slow progress, one long winter, one rebranding in 2006, and a data-and-hardware-driven explosion from 20… | 1 | current |
| [[derivatives-cheat-sheet]] | The course's one-page derivative reference sheet, reproduced here as a lookup table: the differentiation rules needed to differentiate lo… | 2 | current |
| [[double-descent]] | The classical story says validation error is U-shaped in model capacity; double descent is the modern observation that past the point whe… | 1 | current |
| [[ensemble-learning]] | Many models that are wrong in different ways can be combined into one that is wrong less often — bagging by averaging away variance, boos… | 1 | current |
| [[feature-normalization]] | Scaling features to a common range is what stops one large-magnitude column from deciding every distance or every gradient step — and it… | 1 | current |
| [[gradient-descent-for-neural-networks]] | Gradient descent is the general method of approximately minimising a differentiable function by repeatedly stepping against its gradient;… | 1 | current |
| [[gradient-descent-step-mechanics]] | A gradient descent step is three lines of arithmetic — read the gradient where you stand, scale it by alpha, subtract — and the same thre… | 2 | current |
| [[information-leakage]] | Any information from the validation or test set that reaches training inflates the reported score without improving the model — and the l… | 1 | current |
| [[jupyter-notebook-state]] | A notebook cell's stored output is a snapshot of one particular execution, not a property of the code beside it — so editing a definition… | 1 | current |
| [[k-nearest-neighbors]] | KNN classifies a new sample by the majority class of its K closest training samples — no model parameters, no training phase, all the cos… | 1 | current |
| [[linear-algebra-for-deep-learning]] | The demo notebook implements the linear algebra a neural network does internally — dot product, vector addition, normalisation, matrix mu… | 1 | current |
| [[linear-regression]] | Linear regression fits a straight line through feature space by minimising the sum of squared residuals, which has a closed-form solution… | 1 | current |
| [[logistic-regression]] | Logistic regression takes a linear function of the features, squashes it through a sigmoid into a probability, and fits it by minimising… | 1 | current |
| [[loss-functions-and-empirical-risk]] | Training is minimising the average loss over the training data, and the loss you choose decides what the model is actually optimising for… | 1 | current |
| [[mixture-density-networks]] | Instead of predicting one number (or one bell curve) per input, a mixture density network predicts the *weights, locations and widths of… | 1 | current |
| [[ml-data-and-iid-assumption]] | A row is an instance and a column is a feature, and every guarantee the course makes about a model's performance rests on the rows being… | 1 | current |
| [[ml-learning-paradigms]] | L1 splits machine learning two ways: vertically into AI ⊃ ML ⊃ DL, and horizontally into six training paradigms that differ in where the… | 1 | current |
| [[ml-pipeline-scikit-learn]] | L2's credit-card example is the supervised workflow end to end: inspect with pandas, split features from labels, hold out a test set, fit… | 2 | current |
| [[ml-task-taxonomy]] | L1 reduces machine learning to six task families — regression, classification, clustering, association rules, dimensionality reduction, g… | 1 | current |
| [[multiclass-evaluation-and-macro-averaging]] | A classifier choosing among C classes is scored by collapsing the C×C confusion matrix into C one-vs-rest problems — each class against t… | 2 | current |
| [[multilayer-perceptron]] | A multilayer perceptron (MLP) is a feedforward stack of layers, each applying an affine transformation a⊤x + b followed by a non-linear a… | 1 | current |
| [[naive-bayes-text-classification]] | Naive Bayes picks the class maximising P(d\|c)·P(c), and makes that computable by pretending word occurrences are independent given the c… | 1 | current |
| [[neural-network-training-loop]] | Training a neural network is a fixed five-step cycle — forward pass, loss, zero the gradients, backpropagate, step the optimiser — repeat… | 1 | current |
| [[perceptron]] | A perceptron is a linear weighted sum followed by a step function — a binary classifier whose decision boundary is a hyperplane, trained… | 1 | current |
| [[polynomial-regression-and-overfitting]] | Polynomial regression fits a linear model to the powers of the features, so it is linear regression on transformed inputs — and the degre… | 1 | current |
| [[python-environment-management]] | A virtual environment is a per-project box holding one Python interpreter and one exact set of packages; `uv` creates that box, installs… | 2 | current |
| [[python-for-deep-learning]] | Python is the lingua franca of machine learning not because it is fast, but because it is readable, dynamically typed, garbage-collected,… | 1 | current |
| [[pytorch-tensors-and-autograd]] | PyTorch gives you NumPy-style array arithmetic on tensors that remember the function they were produced by, so that gradients of any comp… | 3 | current |
| [[regression-evaluation-metrics]] | MAE reports the average size of the error and MSE squares it before averaging, so MSE treats one large error as worse than several small… | 1 | current |
| [[regularization-for-deep-networks]] | Everything that trades a little training-set accuracy for a lower generalisation error: penalty terms on the weights, early stopping, mod… | 1 | current |
| [[representation-learning]] | Representation learning is machine learning in which the features are not handed over but learned from data; deep learning is the part of… | 1 | current |
| [[roc-curve]] | A ROC curve plots the true-positive rate against the false-positive rate as the decision threshold is swept from 1 down to 0, so it descr… | 1 | current |
| [[soft-classification-and-calibration]] | A hard classifier returns a label and throws the confidence away; a soft classifier returns a probability, which is only useful if it is… | 1 | current |
| [[softmax-and-categorical-cross-entropy]] | For more than two classes the network emits one score per class, softmax turns those scores into a categorical distribution, and cross-en… | 1 | current |
| [[stochastic-gradient-descent]] | Instead of summing the gradient over all n training examples per update, estimate it from one random example (SGD) or a small batch (mini… | 1 | current |
| [[support-vector-machines]] | Of all the hyperplanes that separate two classes, take the one with the widest margin to the closest points — and if no hyperplane can do… | 1 | current |
| [[uncertainty-estimation-with-gaussian-outputs]] | Let the network predict the *spread* of its own noise as well as its mean — a second output `g_w(x)` in place of the fixed `σ` — and the… | 1 | current |
| [[universal-approximation-theorem]] | The universal approximation theorem says a single hidden layer with enough neurons can approximate any continuous function on a compact d… | 1 | current |
| [[vanishing-and-exploding-gradients]] | Vanishing and exploding gradients are the two failure modes of a deep product of Jacobians: when each layer shrinks the gradient, early l… | 2 | current |
| [[weight-initialization]] | Weight initialization chooses the variance of each layer's initial weights so that activations and backpropagated gradients neither vanis… | 3 | current |

### Dependable Distributed Systems

| Page | Summary | Sources | Status |
|------|---------|---------|--------|
| [[atomic-broadcast]] | Atomic broadcast reliably delivers messages in the same total order at every correct process, but choosing that order is difficult when p… | 1 | current |
| [[broadcast-order-semantics]] | Reliable broadcast orders nothing; FIFO, causal and total order are three independent add-ons, and the specification slide assembles them… | 1 | current |
| [[byzantine-consensus]] | Byzantine consensus keeps agreement and termination but has to redefine validity, because a faulty proposer can claim to have proposed an… | 1 | current |
| [[byzantine-reliable-broadcast]] | Bracha reliable broadcast uses echo and ready votes so Byzantine processes cannot make correct processes deliver different values or leav… | 1 | current |
| [[causal-broadcast-history-algorithm]] | Attach to every broadcast the list of messages you delivered since your last one, and deliver a message only after everything in its hist… | 1 | current |
| [[clock-synchronization-problem]] | Physical clocks never agree, they only disagree at different rates — and the first thing that breaks when they disagree is any snapshot o… | 1 | current |
| [[communication-link-models]] | A communication link model states what a channel between two processes is allowed to do to messages — lose them, duplicate them, invent t… | 2 | current |
| [[consensus]] | Consensus lets processes propose values and requires every correct process to decide the same valid value exactly once. | 1 | current |
| [[convergence-algorithm-cnv]] | Every process sets its clock to the average of everyone's clock, replacing readings that differ from its own by more than δ — and the gro… | 1 | current |
| [[dependability-attributes]] | Dependability is measured on three axes — reliability, maintainability, and availability — which describe how long a system works, how fa… | 6 | current |
| [[distributed-system-properties]] | A distributed system is several independent computers joined by a network that run shared protocols so that, to the people using them, th… | 4 | current |
| [[error-detection-and-recovery]] | Fault tolerance has two moving parts — detect the error, then recover from it — and the lecture splits each of them into concrete sub-str… | 7 | current |
| [[failure-detectors]] | A failure detector is a distributed oracle that reports suspicions of crashes; the Chandra&Toueg hierarchy grades detectors by accuracy a… | 1 | current |
| [[failure-models]] | A failure model is an assumption about how a component in a distributed system is allowed to misbehave, ranging from "stops forever" up t… | 3 | current |
| [[fault-error-failure-chain]] | A fault is a broken part, an error is the broken state that part creates, and a failure is what the user finally notices when the service… | 5 | current |
| [[flp-impossibility]] | Fischer, Lynch and Paterson proved that no deterministic algorithm can solve consensus in an asynchronous system where even one process m… | 1 | current |
| [[lamport-logical-clocks]] | A counter per process that answers "which of these two events came first?" correctly whenever one event could have influenced the other —… | 2 | current |
| [[leader-election]] | A failure detector tells you who you suspect; leader election picks one process that is presumed correct, and the strength of the detecto… | 2 | current |
| [[model-accuracy-tractability]] | A model is a simplification you are allowed to argue with — but only if the simplification is both faithful to reality and small enough t… | 1 | current |
| [[network-time-protocol]] | NTP keeps internet hosts close to UTC by timing round trips against a redundant set of servers arranged in strata, filtering bad samples… | 1 | current |
| [[ntp-clock-discipline]] | Once the peers have agreed on an offset, something still has to apply it to a running clock: NTP runs a phase-locked loop to absorb short… | 1 | current |
| [[paxos]] | Paxos fixes the order of client requests by having a leader attach sequence numbers and a majority accept each one, with a preparation ph… | 2 | current |
| [[physical-clock-drift]] | No two physical clocks start at the same reading or run at the same rate, so without synchronisation the difference between them grows wi… | 1 | current |
| [[practical-byzantine-fault-tolerance]] | PBFT is a state-machine-replication protocol that stays safe with up to `f` Byzantine replicas when `\|R\| = 3f+1`, using three all-to-al… | 1 | current |
| [[redundancy-forms]] | Redundancy comes in exactly three flavours — extra copies, extra tries, and extra information — and every dependable technique in the cou… | 2 | current |
| [[reliable-broadcast-and-echo-algorithm]] | Reliable broadcast is best-effort broadcast plus three named properties, and the echo algorithm achieves it with one rule: relay to every… | 1 | current |
| [[resilience-vs-dependability]] | Dependability is the quality of a service you can justifiably rely on, while resilience adds the requirement that this reliability surviv… | 3 | current |
| [[safety-and-liveness-properties]] | Every distributed-systems property is either safety (something bad never happens) or liveness (something good eventually happens), and th… | 1 | current |
| [[state-machine-replication]] | If every replica starts in the same state and executes the same commands in the same order, every replica ends in the same state — so ins… | 1 | current |
| [[synchronous-vs-asynchronous-models]] | An asynchronous system makes no promises about how fast anything happens, while a synchronous system promises bounded speeds and bounded… | 3 | current |
| [[tai-utc-time-scales]] | TAI counts atomic seconds from a definition fixed in 1967, UT1 follows the Earth's actual rotation, and UTC is the atomic scale bent to s… | 1 | current |
| [[time-offset-measurement]] | A one-way message cannot separate the clock offset from the transmission delay, so every practical measurement pays for a round trip and… | 1 | current |
| [[vector-clocks]] | Lamport's counter tells you that one event might have caused another; the vector version tells you exactly which — and what it costs you… | 1 | current |
| [[ways-towards-dependability]] | There are exactly four ways to make a system more dependable: stop faults from happening, keep working despite them, take faults away onc… | 3 | current |

### Virtual Machines and Runtime Systems

| Page | Summary | Sources | Status |
|------|---------|---------|--------|
| [[abstract-machine-semantics]] | An abstract machine is a simplified model used to define computation or a programming language's behavior without tying the semantics to… | 1 | current |
| [[dynamic-linking]] | Static libraries are copied into the binary at link time; dynamic libraries are separate objects mapped into the process's `mmap` area at… | 2 | current |
| [[errno-error-handling]] | C has no exceptions, so functions report failure through their return value and stash the reason in the global `errno` — and the two must… | 1 | current |
| [[exception-handling-implementation]] | Exceptions are implemented so that code which never throws pays nothing: hardware and kernel raise `SIGSEGV`/`SIGFPE`, and the runtime fi… | 1 | current |
| [[garbage-collection]] | Garbage collection frees heap chunks the program can no longer reach, and the three classic algorithms — reference counting, mark and swe… | 1 | current |
| [[interpreter-dispatch-techniques]] | Fetch-decode-execute interpretation, computed-goto threading, direct threading with predecoding, and superinstructions attack different p… | 4 | current |
| [[java-bytecode]] | Java bytecode is the instruction set of a stack machine in which every operation is typed, every operand is named by a constant-pool inde… | 1 | current |
| [[jvm-bytecode-type-inference]] | JVM bytecode type inference is a control-flow analysis that assigns an abstract operand-stack shape and local-variable types to every pro… | 2 | current |
| [[jvm-memory-areas]] | A JVM owns five memory areas — heap, per-thread stacks, method area, runtime constant pool, native method stack — and only the heap and t… | 1 | current |
| [[ld-preload-symbol-interposition]] | `LD_PRELOAD` names shared libraries the loader maps *before* the ones the program asked for, so the symbols they define win the global lo… | 2 | current |
| [[process-memory-layout]] | A process is a program in execution — text plus data, where data splits into data, BSS, heap and stack — laid out in a *virtual* address… | 2 | current |
| [[runtime-system]] | A runtime system is everything a program needs at run time but did not get from the compiler — memory, I/O, threads, error handling — del… | 2 | current |
| [[sbrk-program-break]] | The program break is the end of the process's data segment; `sbrk(delta)` moves it by `delta` bytes and returns the *old* break, which is… | 2 | current |
| [[setjmp-longjmp]] | `setjmp` snapshots the processor registers; `longjmp` restores them — giving C an untyped, uncontrolled non-local goto that works by movi… | 1 | current |
| [[signal-safety-and-async-reentrancy]] | Thread-safe and reentrant are two different guarantees — one about concurrent threads, one about nested activations of the same function… | 2 | current |
| [[thread-emulation-longjmp]] | Threads can be emulated in plain C by keeping one `jmp_buf` per thread and jumping between them — the hard part is not the jump but givin… | 1 | current |
| [[undefined-behavior-in-c]] | Undefined behavior means the C standard imposes no requirements for a program execution, so a compiler may optimize under the assumption… | 1 | current |
| [[unification-and-backtracking]] | Prolog resolves relational goals by unifying terms, then explores alternative clauses and restores earlier variable bindings when a branc… | 1 | current |
| [[unix-signals]] | A signal is an asynchronous message to a process that an event occurred; you ignore it, die from it, or run a handler — and if the handle… | 1 | current |
| [[virtualization-vs-abstraction]] | Abstraction throws away detail; virtualization preserves the guest's state transitions inside the host. A VM is not an abstraction of a m… | 1 | current |
| [[warren-abstract-machine]] | The Warren Abstract Machine (WAM) is a low-level operational model for executing Prolog, with explicit term storage, argument registers,… | 1 | current |

### Advanced IT Security

| Page | Summary | Sources | Status |
|------|---------|---------|--------|
| [[address-based-authentication]] | Address-based authentication treats a network location as proof of identity, and it fails whenever the address can be spoofed or the trus… | 1 | current |
| [[attacker-classification]] | Abraham et al. (1991) sort attackers into three classes by knowledge of the system and equipment they can afford — and that class, not th… | 1 | current |
| [[birthday-bound]] | For an n-bit hash, finding a pre-image costs about 2ⁿ work but finding *a* collision costs only about 2^(n/2) — the birthday paradox — so… | 4 | current |
| [[block-cipher-modes]] | A mode of operation wraps a fixed-block cipher so it can encrypt more than one block, and the mode — not the cipher — fixes the security… | 1 | current |
| [[block-cipher]] | A block cipher is a key-indexed, invertible permutation on fixed-length blocks of 64, 128 or 256 bits; it is designed to resist known att… | 1 | current |
| [[cell-phone-opsec]] | The closing slides argue that a device which is uniquely identified, geo-trackable, a listening device, a secret store, a behaviour monit… | 2 | current |
| [[classical-cipher-cryptanalysis]] | Classical ciphers can have many possible keys yet remain insecure when their transformations preserve patterns that ciphertext analysis c… | 2 | current |
| [[cryptographic-hash-functions]] | A function that compresses an arbitrary-length input to a fixed-length digest, is cheap to compute, and is hard to invert — with three di… | 4 | current |
| [[cryptographic-security-games]] | A cryptographic security game makes a security claim precise by specifying what an attacker knows, what queries it may make, how it wins,… | 2 | current |
| [[data-encryption-standard]] | DES is a Feistel block cipher; because "DES is not a group", applying it several times under different keys (2DES/2, 3DES/2, 3DES/3) stre… | 1 | current |
| [[elliptic-curve-cryptography]] | An elliptic curve is a set of points that you can add together, and multiplying a point by a secret integer is easy while recovering that… | 1 | current |
| [[gsm-security-political-constraints]] | GSM's weak points are not oversights: they are the direct consequence of export-control law and lawful-interception regulation, so a fix… | 1 | current |
| [[integrity-definition-landscape]] | Integrity has at least six competing standard definitions, and they disagree along two axes — property or state, and detection or prevent… | 1 | current |
| [[mdc-vs-mac]] | An MDC is an *unkeyed* digest and can only detect that something changed; a MAC is a *keyed* digest and can additionally attest *who* pro… | 3 | current |
| [[merkle-damgard-construction]] | Hash functions of arbitrary input length are built by iterating a fixed-size compression function over padded input blocks, so hᵢ = f(xᵢ… | 2 | current |
| [[merkle-hellman-knapsack]] | Encrypt a bit string as the sum of a chosen subset of published weights; the subset-sum problem is hard in general but trivial if the wei… | 1 | current |
| [[ml-for-security-domains]] | L1 maps the same three tasks — regression, classification, clustering — onto five security domains, showing that the tasks transfer while… | 1 | current |
| [[one-time-pad]] | A one-time pad encrypts each message bit by XORing it with a uniformly random secret key bit, giving perfect secrecy only when the key is… | 2 | current |
| [[password-based-authentication]] | Password authentication verifies a shared secret, and its security depends less on the hash function than on password entropy, salted sto… | 1 | current |
| [[risk-perception-and-dread-risk]] | People judge risk by feeling, not by statistics — so the numbers that should govern a security decision are systematically the numbers th… | 1 | current |
| [[security-approaches-taxonomy]] | The Basics deck maps security onto five sub-fields of computer science and eleven example approaches from a SIGARCH piece, and Exercise S… | 2 | current |
| [[security-cost-benefit-optimum]] | The optimal security level is the point where the cost of security-enhancing mechanisms and the expected cost of violations cross — and i… | 1 | current |
| [[security-evaluation-and-assurance-levels]] | Security evaluation asks whether a product delivers the security service it promised and states the degree of trust in that claim — and b… | 1 | current |
| [[security-policy-mechanism-assurance]] | A security solution has three parts — a policy that states what must hold, a mechanism that enforces it, and assurance that shows the mec… | 1 | current |
| [[security-properties-beyond-cia]] | The second Basics deck adds four properties beyond the ITSEC triad — data origin authentication, non-repudiation, entity authentication a… | 2 | current |
| [[security-relationship-model]] | The lecture's "Beziehungen" diagram is the causal backbone of risk management: threats exploit vulnerabilities, both raise risk, risk ind… | 1 | current |
| [[security-terminology-and-risk-model]] | "X is secure" is a meaningless sentence. Security is always security *against something*, at *some cost*, with *some residual risk* — and… | 1 | current |
| [[unconditional-vs-conditional-security]] | Unconditional security holds even against an adversary with unbounded computing power and is therefore measured with information theory;… | 2 | current |
| [[wired-equivalent-privacy]] | WEP protects 802.11b WLAN frames by XORing the data with an RC4 keystream seeded by a network-wide shared key and a 24-bit per-frame IV,… | 1 | current |
| [[x509-certificate]] | An X.509 certificate is a signed data record saying "this public key belongs to this subject", and every field in it exists either to ide… | 1 | current |

### Bitcoin and Cryptocurrencies Technologies

| Page | Summary | Sources | Status |
|------|---------|---------|--------|
| [[bitcoin-transaction-script]] | Every Bitcoin output locks its coins with a small stack program, and spending is running the spender's program and then the output's prog… | 2 | current |
| [[bitcoin-utxo-model]] | Bitcoin has no accounts and no stored balance: coins exist only as individual unspent outputs of past transactions, and spending means co… | 2 | current |
| [[blockchain-fork-resolution]] | When two miners produce a block at the same height, nodes do not vote and do not negotiate: each keeps every valid branch and switches to… | 2 | current |
| [[lightning-payment-channel]] | Two parties lock coins in one on-chain 2-of-2 output and then keep re-signing a redistribution of that output off-chain, so a payment is… | 2 | current |
| [[schnorr-signatures-and-musig2]] | Schnorr signatures are linear — keys and signatures add — so several signers can produce one ordinary signature, and MuSig2 is the two-ro… | 2 | current |

### Reverse- and Reengineering

| Page | Summary | Sources | Status |
|------|---------|---------|--------|
| [[architecture-smell]] | An architecture smell is a structural weakness at the level of the software architecture itself, and its remedy is architecture refactori… | 1 | current |
| [[binary-packing]] | A packer compresses or encrypts the program after linking and prepends a stub that reverses the transformation in memory, so the file on… | 1 | current |
| [[binary-reverse-engineering]] | Binary reverse engineering is the analysis of a program when the artefact available is machine code rather than source, spanning the abst… | 2 | current |
| [[class-hierarchy-analysis]] | Class Hierarchy Analysis resolves a virtual call `x.m(a)` by taking every implementation of `m` with the right arity in the part of the c… | 1 | current |
| [[code-obfuscation]] | Obfuscation rewrites a program so it keeps doing exactly the same thing while becoming harder to understand — and since no perfect scheme… | 1 | current |
| [[control-flow-obfuscation]] | Control-flow obfuscation destroys the shape of the program — which block runs next — while leaving the set of instructions alone, so the… | 1 | current |
| [[cubic-constraint-solver]] | A cubic-time solver for constraint systems of the form `t ∈ x` and `t ∈ x ⇒ y ⊆ z`: one DAG node per set variable, one bitvector per node… | 1 | current |
| [[decompilation]] | Decompilation translates machine code into a higher-level representation that explains likely program behavior, but compiler transformati… | 1 | current |
| [[disassembly]] | Disassembly is the reverse of assembly — machine code back into mnemonics — and because x86 instructions have variable length, *where you… | 1 | current |
| [[dynamic-code-rewriting]] | The strongest anti-analysis move is not to hide the code's meaning but to keep the code out of the file entirely: transform it at build t… | 1 | current |
| [[elf-executable-format]] | ELF is the Unix executable container: a header carrying the magic bytes `7f 45 4c 46` plus the machine, word size, endianness and ABI des… | 1 | current |
| [[elf-symbols-and-tables]] | A compiler emits names as well as machine code: each symbol record holds a string-table index, a packed binding-and-type byte and a secti… | 1 | current |
| [[got-plt-lazy-linking]] | A call to an external function goes through a Procedure Linkage Table stub that jumps via a Global Offset Table slot, and the dynamic lin… | 1 | current |
| [[legacy-system-renewal]] | The lecture names three procedures for renewing a legacy system — packing it behind a modern shell, migrating it component by component,… | 1 | current |
| [[legacy-systems]] | A legacy system is an old, poorly documented, often enormous piece of software whose handling and architecture nobody at the company unde… | 1 | current |
| [[pointer-normalization]] | Pointer normalization rewrites every pointer statement into one of six canonical shapes — `X = alloc`, `X = &Y`, `X = Y`, `X = *Y`, `*X =… | 1 | current |
| [[rapid-type-analysis]] | Rapid Type Analysis refines CHA by keeping only the classes that the program actually instantiates with `new`, so a call through an `A` r… | 1 | current |
| [[reengineering-vs-maintenance]] | Maintenance adapts the software to the customer's wishes; reengineering reconstitutes the system so the developer can work on it again —… | 1 | current |
| [[reengineering]] | Reengineering is the examination and alteration of an existing system in order to reconstitute it in a new form — the full round trip fro… | 2 | current |
| [[refactoring-and-code-smells]] | Refactoring is the restructuring of a program's inner shape while keeping its outer behaviour exactly the same, and a code smell is the o… | 1 | current |
| [[reverse-engineering]] | Reverse engineering is the analysis of a system that supports understanding it — identifying its components and artifacts, discovering th… | 2 | current |
| [[software-aging]] | Software aging is the progressive loss of software quality after release, caused by changing requirements and by adaptations that do not… | 1 | current |
| [[structural-analysis-decompilation]] | Structural analysis recovers source-like control flow by matching known patterns in a control-flow graph and collapsing each matched regi… | 1 | current |
| [[tip-language]] | TIP (Tiny Imperative Programming) is a miniature while-language with heap allocation, function calls and function pointers, used througho… | 1 | current |
| [[x86-assembly-and-abi]] | The x86 family is a CISC instruction set whose 16-, 32- and 64-bit generations differ in registers, addressing modes and calling conventi… | 1 | current |

### Mining Software Repositories

| Page | Summary | Sources | Status |
|------|---------|---------|--------|
| [[community-smells]] | Community smells are the social counterparts of code smells: patterns in a community's communication structure that indicate a deeper pro… | 1 | current |
| [[conways-law]] | Conway's law says a system's architecture copies the communication structure of the organisation that built it, and socio-technical congr… | 1 | current |
| [[defect-prediction-cost-model]] | A defect prediction model is worth using only if it saves more quality-assurance money than it costs to run and maintain, and that compar… | 1 | current |
| [[defect-prediction]] | Defect prediction learns from historic defect data to flag which software artifacts are likely defective, and in the just-in-time variant… | 1 | current |
| [[developer-social-networks]] | A developer social network is a graph whose nodes and edges you choose, and every research claim about how developers work depends on tho… | 1 | current |
| [[evidence-based-software-engineering]] | Evidence-based software engineering applies the logic of evidence-based medicine to technical decisions: gather rigorous evidence first,… | 1 | current |
| [[grounded-theory]] | Grounded theory builds a theory out of data by coding it inductively — and the lecture's chosen variant, Straussian grounded theory, work… | 1 | current |
| [[msr-data-noise]] | Heuristic MSR data is never clean: every wrong assumption behind a heuristic becomes noise, and a study's validity depends on measuring t… | 1 | current |
| [[msr-pipeline]] | MSR is a pipeline: take the data a repository already records, collect it in a form you can analyse, analyse it, and end up with either a… | 2 | current |
| [[msr-research-paradigms]] | The paradigm you adopt — positivism, interpretivism or pragmatism — decides how you frame the research question, which methods you reach… | 1 | current |
| [[msr-sampling]] | Sampling decides which data a study looks at, how that data was drawn, and how far the resulting claim may travel — and randomness alone… | 1 | current |
| [[msr-statistical-methods]] | The statistics that make an MSR claim defensible: hypothesis testing to decide whether an observation is likely random, effect sizes to s… | 1 | current |
| [[msr-tool-building]] | Building an MSR tool is a four-step procedure — fix the goal, fix the data, build, then run an experiment — and the evidence you end up w… | 1 | current |
| [[qualitative-coding]] | Coding is the assignment of labels to data by humans, and the machinery that makes such labels trustworthy — multiple raters, agreement s… | 2 | current |
| [[repository-link-enrichment]] | Link enrichment is the task of establishing which commit belongs to which issue, which pull request belongs to which commit — from explic… | 1 | current |
| [[software-metrics]] | A software metric is the operationalization of a measurement: a rule-derived number that represents an attribute of a product or a proces… | 1 | current |
| [[software-repositories]] | A software repository is not one thing but a family of stores — version control, issue trackers, review systems, CI servers, telemetry, a… | 2 | current |
| [[szz-algorithm]] | SZZ identifies bug-fixing commits by linking commit-message numbers to issues, then traces each changed line back through blame to the ch… | 1 | current |
| [[threats-to-validity]] | Validity is not a feeling but a structured assessment: five dimensions of threats, each with a named list, each of which makes a result l… | 1 | current |

## Topic Pages

| Page | Summary | Sources | Status |
|------|---------|---------|--------|
| [[Topics]] | Chapter-level overviews: one page per lecture (or exercise unit), tying that session's concepts together and pointing at the pages it pro… | — | current |
| [[advanced-it-security-exercise-0]] | The only Advanced IT Security material in `raw/` is the exercise introduction: Thursdays from 29.10.2026, English, no credit points, but… | 1 | current |
| [[advanced-it-security-exercise-1]] | The first real exercise sheet: match the security vocabulary, put it in a relation diagram, explain the three elements of a security solu… | 2 | current |
| [[advanced-it-security-exercise-2]] | The first cryptography sheet: name the three-way terminology split, compare the old and the new paradigm and say why a TTP appears, separ… | 3 | current |
| [[advanced-it-security-exercise-3]] | Exercise 3 asks students to explain cryptographic hashes versus CRCs, compare pre-image and birthday collision work, and reason about con… | 2 | current |
| [[advanced-it-security-exercise-4]] | Exercise 4 tests how an attacker's access changes the security question, then makes substitution, Vigenère and transposition ciphers conc… | 2 | current |
| [[advanced-it-security-exercise-5]] | Eleven questions that pin down the difference between block and stream ciphers, the arithmetic of one-time pads (block counts, key length… | 1 | current |
| [[advanced-it-security-exercise-6]] | Five questions that make modes of operation concrete — a 4-bit substitution cipher encrypted in ECB and CBC by hand — and then test the r… | 2 | current |
| [[advanced-it-security-exercise-7]] | Five questions that turn public-key cryptography from a slogan into arithmetic: RSA key generation with `p=11, q=17`, a low-exponent atta… | 1 | current |
| [[advanced-it-security-lecture-0]] | The lecture that fixes the vocabulary: what "secure" means, what a security solution is made of, what risk actually is — and why every on… | 1 | current |
| [[advanced-it-security-lecture-0b]] | The second half of the Basics material: the security properties that sit *beyond* the CIA triad, the three classes of attacker, the catal… | 1 | current |
| [[advanced-it-security-lecture-1]] | The deck that opens cryptography proper: what cryptology is and is not, the old and the new paradigm (mutually trusting parties vs commer… | 2 | current |
| [[advanced-it-security-lecture-2]] | The continuation of the same cryptography deck (slides 18–55): what a checksum is and is not, the birthday bound and brute-force complexi… | 2 | current |
| [[advanced-it-security-lecture-3]] | The lecture formalizes cryptographic security as an adversarial game, then surveys classical substitution and transposition ciphers befor… | 1 | current |
| [[advanced-it-security-lecture-4]] | The lecture covers WLAN security — the WEP design and its keystream-reuse and birthday failures — then turns to block ciphers: product ci… | 1 | current |
| [[advanced-it-security-lecture-5]] | The deck's "Random Numbers" section finally arrives — natural sources, PRNGs, CSPRNGs, linear congruential generators and Blum Blum Shub… | 1 | current |
| [[advanced-it-security-lecture-6]] | The PKI deck moves from "how do we avoid sharing a secret" to the machinery that makes public keys usable: knapsack as the failed attempt… | 2 | current |
| [[advanced-it-security-lecture-7]] | Authentication is proof of a claimed identity, and this lecture shows why the proof is usually the weakest part of a system: human passwo… | 1 | current |
| [[bitcoin-and-cryptocurrencies-technologies-lecture-1]] | One 187-slide deck carries the whole course: fiat money and why Bitcoin exists, the UTXO/script/signature machinery, fork resolution and… | 2 | current |
| [[deep-learning-course-roadmap]] | Fifteen weeks from Python syntax to graph neural networks, where each week's homework is either a pen-and-paper derivation or a coding ta… | 1 | current |
| [[dependable-distributed-systems-exercise-1]] | Six tasks that turn lecture 1 into something you have to argue: pick the right property, pick the right attribute, separate dependability… | 1 | current |
| [[dependable-distributed-systems-exercise-2]] | The sheet where the models become a T/F exercise and the logical clocks become arithmetic: one trick question about synchrony, five T/F i… | 2 | current |
| [[dependable-distributed-systems-exercise-3]] | Four tasks that turn lecture 3 from slides into work: measure an offset two ways and say what the accuracy of each is, break and then rep… | 2 | current |
| [[dependable-distributed-systems-exercise-4]] | Eight tasks that turn lecture 4's broadcast definitions into working pseudo-code: stack the abstractions on top of each other, time the e… | 1 | current |
| [[dependable-distributed-systems-exercise-5]] | Three tasks connect the new consensus and Byzantine-broadcast material: build consensus when nobody fails, prove Bracha's remaining lemma… | 1 | current |
| [[dependable-distributed-systems-exercise-6]] | Five tasks push the FLP material into practice: consensus with an initial crash, consensus under synchrony, four failure-detector model c… | 1 | current |
| [[dependable-distributed-systems-exercise-7]] | Four tasks: pick apart one round of the ⋄S consensus algorithm and prove it correct for `S`, for `⋄S`, and wrong when the two conditions… | 1 | current |
| [[dependable-distributed-systems-exercise-8]] | A reading exercise on what Paxos looks like in production — Chubby, disk corruption, leases, epochs, testing and real outages — followed… | 2 | current |
| [[dependable-distributed-systems-lecture-1]] | The first lecture does two jobs: it establishes what a distributed system is and what it therefore cannot have, then it builds the vocabu… | 1 | current |
| [[dependable-distributed-systems-lecture-2]] | One lecture, three movements: what a model is and why you need one that is both faithful and analysable, the taxonomy of failures and cha… | 1 | current |
| [[dependable-distributed-systems-lecture-3]] | Lecture 2 said physical clocks cannot order events and handed the ordering job to logical clocks; this lecture goes back and makes the ph… | 1 | current |
| [[dependable-distributed-systems-lecture-4]] | The abstraction-building lecture: what safety and liveness mean, then five broadcast abstractions (best-effort, reliable, FIFO, causal, a… | 1 | current |
| [[dependable-distributed-systems-lecture-5]] | The lecture strengthens broadcast against Byzantine senders, surveys ways to impose total order, defines consensus, and shows that atomic… | 1 | current |
| [[dependable-distributed-systems-lecture-6]] | The lecture proves that deterministic consensus is impossible in an asynchronous crash-prone system (FLP), then shows what failure detect… | 1 | current |
| [[dependable-distributed-systems-lecture-7]] | Replication turns one crashing server into an unavailable service and `f+1` servers into a tolerant one; state machine replication does i… | 1 | current |
| [[dependable-distributed-systems-lecture-8]] | Lecture 8 drops the crash-only assumption: it restates consensus validity for Byzantine proposers, gives Bracha's randomized binary agree… | 1 | current |
| [[introduction-to-deep-learning-exercise-1]] | The first session is not deep learning: it is the Python on-ramp the whole course stands on, plus an opinionated toolchain (`uv`, VS Code… | 5 | current |
| [[introduction-to-deep-learning-exercise-2]] | The first week in which the course stops being about Python: PyTorch's tensors and autograd on one side, the fact that a network's loss c… | 3 | current |
| [[introduction-to-deep-learning-exercise-3]] | The session the last one promised: gradient descent in detail, done by hand on paper, and the evaluation metrics — MAE/MSE for regressors… | 3 | current |
| [[introduction-to-deep-learning-exercise-4]] | Exercise 4 turns the chain rule into a reverse traversal of an explicit computation graph, then asks for a small scalar automatic-differe… | 2 | current |
| [[introduction-to-deep-learning-exercise-7]] | A pen-and-paper derivation of why deep networks need their activation and initialization variance chosen together, backed by a notebook t… | 5 | current |
| [[introduction-to-deep-learning-lecture-1]] | The opening lecture: what deep learning is, how the field got here in eighty years, and what is still unsolved — plus the course organisa… | 1 | current |
| [[introduction-to-deep-learning-lecture-2]] | The classical machine-learning course the deep-learning course assumes you already had: what a task is, what training actually minimises,… | 1 | current |
| [[introduction-to-deep-learning-lecture-3]] | One lecture builds the whole single-layer stack in order — linear regression, gradient descent, perceptron, logistic regression, computat… | 2 | current |
| [[introduction-to-deep-learning-lecture-4]] | Lecture 4 breaks the linear decision boundary: it uses XOR to show why a single perceptron cannot solve every Boolean function, stacks pe… | 1 | current |
| [[introduction-to-deep-learning-lecture-5]] | Lecture 5 is the second half of the multilayer story and it is mostly *plumbing*: how the last layer turns hidden features into a predict… | 1 | current |
| [[mining-software-repositories-exercise-1]] | Exercise 1 asks you to build a small mining pipeline by hand: explore Git and Jira as data sources, collect commits with PyDriller and is… | 1 | current |
| [[mining-software-repositories-exercise-2]] | Exercise 2 moves from Git and Jira to the forge: exploring which GitHub tools the Apache Ignite project uses, mining pull requests and is… | 1 | current |
| [[mining-software-repositories-exercise-3]] | The hinge sheet of the course: the tool-building phase ends, and the first investigative-phase task is to harmonize the three disparate s… | 1 | current |
| [[mining-software-repositories-exercise-4]] | The database built in exercise 3 gets three new projects, gets *links* between issues, commits and pull requests, and then gets interroga… | 1 | current |
| [[mining-software-repositories-exercise-5]] | Exercise 5 asks students to implement file-level SZZ, reason about its assumptions on a supplied commit/issue history, and design manual… | 1 | current |
| [[mining-software-repositories-exercise-6]] | Exercise 6 asks how to handle noise you cannot remove (choose two of the five responses and plan them against a fuzzy GitHub-API search),… | 3 | current |
| [[mining-software-repositories-exercise-7]] | Exercise 7 makes you build a developer social network out of pull requests — discussants as nodes pointing at reporters — and then read i… | 1 | current |
| [[mining-software-repositories-exercise-8]] | Build the communication and collaboration graphs of a project, then detect the four community smells on them — with the theory answerable… | 1 | current |
| [[mining-software-repositories-lecture-0]] | The organizational deck fixes the frame for the whole course: two lecturers, a Monday lecture and a Wednesday exercise slot, two prelimin… | 1 | current |
| [[mining-software-repositories-lecture-1]] | Chapter 1 argues that software development is decided by anecdote where it could be decided by evidence, defines what a software reposito… | 1 | current |
| [[mining-software-repositories-lecture-2]] | Chapter 2 is the data-source catalogue: it argues that any tool a developer uses is a potential MSR source, walks each family of sources… | 1 | current |
| [[mining-software-repositories-lecture-3]] | Chapter 3 covers the step between raw collection and analysis: operationalizing raw events into metrics, linking artefacts across reposit… | 1 | current |
| [[mining-software-repositories-lecture-4]] | Chapter 4 turns software development into a graph: it fixes the graph vocabulary, then asks the two questions every network definition mu… | 1 | current |
| [[mining-software-repositories-lecture-5]] | Chapter 5 applies the network machinery twice: detect four community smells from two undirected graphs — silos, lone wolves, black clouds… | 1 | current |
| [[mining-software-repositories-lecture-6]] | Chapter 6 takes defect data seriously: it lays out defect prediction as a pipeline with three checkable questions, shows why just-in-time… | 1 | current |
| [[mining-software-repositories-lecture-7]] | Chapter 7 is the methods chapter: the paradigm decides how a question is framed, sampling decides which data the claim rests on, statisti… | 1 | current |
| [[mining-software-repositories-lecture-8]] | Chapter 8 turns "trust" into a structured assessment: five dimensions of validity, each with named threat lists, and a reporting discipli… | 1 | current |
| [[reverse-and-reengineering-exercise-1]] | Four drawings that turn the lecture's graph vocabulary into practice — an intra-procedural CFG, a dependence graph, two backward slices,… | 1 | current |
| [[reverse-and-reengineering-exercise-2]] | Homework 2 puts the lecture's x86 material to work: recover two functions' arguments and their equivalent C from assembly, then draw the… | 1 | current |
| [[reverse-and-reengineering-exercise-3]] | Homework 3 continues the ladder from homework 2 with two shift-only leaf functions and a three-way `max` whose CFG — intra- and inter-pro… | 1 | current |
| [[reverse-and-reengineering-exercise-4]] | Homework 4 pairs the reading skill with the obfuscation skill: recover a pointer-based swap from a frame-based listing, then take a loop… | 1 | current |
| [[reverse-and-reengineering-exercise-5]] | Homework 5 asks students to trace x86-64 stack arguments and reconstruct structured control flow from a goto-based intermediate program. | 1 | current |
| [[reverse-and-reengineering-exercise-6]] | Homework 6 asks students to normalise identifiers and pointers and to run address-taken and Andersen's points-to analyses on small TIP pr… | 1 | current |
| [[reverse-and-reengineering-exercise-7]] | Homework 7 runs Andersen's and Steensgaard's analyses by hand on three small programs and asks for the efficiency comparison; the sheet i… | 1 | current |
| [[reverse-and-reengineering-exercise-8]] | Three exercises that make the lecture's machinery concrete: a function-pointer CFA solved to a call target, two lattice bound computation… | 1 | current |
| [[reverse-and-reengineering-lecture-1]] | Software ages, reengineering is the response, and control-flow graphs, dependence graphs and slicing are the analysis machinery that make… | 1 | current |
| [[reverse-and-reengineering-lecture-2]] | Lecture 2 gives reverse engineering its definition, its ladder of artefacts, its static and dynamic toolkits, and the x86 instruction set… | 1 | current |
| [[reverse-and-reengineering-lecture-3]] | From *what a binary is* to *what it leaks*: the executable file format as a first-class analysis target, the symbol tables as the analyst… | 2 | current |
| [[reverse-and-reengineering-lecture-4]] | Machine code back to mnemonics — and then the arms race: everything the first three lectures assumed (a readable binary, stable instructi… | 1 | current |
| [[reverse-and-reengineering-lecture-5]] | Decompilation reconstructs a plausible high-level program from machine code by translating instructions to an intermediate representation… | 1 | current |
| [[reverse-and-reengineering-lecture-6]] | Lecture 6 introduces static program analysis, motivates it as a decided over-approximation of undecidable questions, and defines the TIP… | 1 | current |
| [[reverse-and-reengineering-lecture-7]] | Lecture 7 takes the pointer setting from lecture 6 and finishes it: pointers are normalised into six statement forms, Andersen's subset c… | 1 | current |
| [[reverse-and-reengineering-lecture-8]] | Lecture 8 turns the pointer/call-graph machinery of lectures 6–7 into a general dataflow framework: constraints over a CFG, lattices and… | 1 | current |
| [[search-based-software-engineering-lecture-0]] | The organisational deck: Fraser lectures, Feldmeier runs the exercises, four individually-written Java assignments on Artemis plus a writ… | 1 | current |
| [[search-based-software-engineering-lecture-1]] | The first content lecture builds the whole frame: optimisation problems and why they are hard, metaheuristics as smart trial and error, S… | 2 | current |
| [[search-based-software-engineering-lecture-2]] | Three local-search algorithms on one template — hill climbing (always uphill), tabu search (always best non-forbidden), simulated anneali… | 3 | current |
| [[search-based-software-engineering-lecture-3]] | The deck is a biology lecture — Lamarck, Darwin, Mendel, mutation, drift, memetics, and the 1975–1992 timeline of evolutionary computatio… | 2 | current |
| [[search-based-software-engineering-lecture-4]] | Part 2 turns the operators of the first evolutionary-algorithms unit inside out: the slides walk the components of an EA (representation,… | 2 | current |
| [[search-based-software-engineering-lecture-5]] | Part 1 of multi-objective optimisation replaces the single fitness value with a Pareto order, shows why weighted sums and ε-constraints c… | 2 | current |
| [[virtual-machines-and-runtime-systems-exercise-1]] | Two problems that turn lecture 2's slides into running code: observe segment boundaries from inside a program and a library under three l… | 1 | current |
| [[virtual-machines-and-runtime-systems-exercise-2]] | Three problems that turn the runtime-system lectures into running code: a signal-safe counter program, the reentrancy rules that decide w… | 2 | current |
| [[virtual-machines-and-runtime-systems-exercise-3]] | Two halve-less problems: the exception machinery from lecture 2, measured in time complexity (entering a `try`, finding a handler, emulat… | 3 | current |
| [[virtual-machines-and-runtime-systems-exercise-4]] | Three Prolog predicates over Peano numerals and `cons` lists — `leq`, `allleq`, `sorted` — and then the same three written as clauses in… | 2 | current |
| [[virtual-machines-and-runtime-systems-exercise-5]] | Three problems that all sit on the same object: write a real Java bytecode program by hand (a sieve in jasmin), explain why `invokespecia… | 2 | current |
| [[virtual-machines-and-runtime-systems-exercise-6]] | Sheet 6 has two complementary tasks: remove interpreter overhead by implementing computed-goto threading, predecoded direct threading and… | 3 | current |
| [[virtual-machines-and-runtime-systems-lecture-0]] | The seven-slide organizational deck: lecturer, rooms, the exam dates, the lecture's full contents map, the tutorial language policy (C/C+… | 1 | current |
| [[virtual-machines-and-runtime-systems-lecture-1]] | Three definitions that the rest of the course leans on: abstraction (loses detail) versus virtualization (preserves state transitions), e… | 1 | current |
| [[virtual-machines-and-runtime-systems-lecture-2]] | Everything the C runtime system does at run time: process memory layout and the loader, dynamic libraries and `dlopen`, error handling wi… | 3 | current |
| [[virtual-machines-and-runtime-systems-lecture-3]] | The lecture uses abstract machines both to specify C semantics—including undefined behavior—and to explain how Prolog's logic, unificatio… | 1 | current |
| [[virtual-machines-and-runtime-systems-lecture-4]] | A 109-slide deck in three parts: a taxonomy that places every kind of virtual machine on two axes (process vs system, same vs different I… | 1 | current |

## Gaps

- Bitcoin and Cryptocurrencies Technologies (first ingested 2026-11-28): one 187-slide deck plus a 65-question pub quiz. The deck covers UTXO, Script/P2PKH/P2SH, SegWit, Schnorr/Taproot, fork resolution, Lightning, Ark, Spark, stablecoins and MuSig2, and its speaker notes carry the P2PKH stack walkthrough that the slide itself lacks. Professor, exam format, credits and registration are absent from the material; slide 2 promises Ethereum, altcoins and DeFi that the deck never delivers.
- Search-Based Software Engineering (new registration, first ingested 2026-11-07, replacing Energy Informatics 1): organisation deck + L1 introduction + L2 local search + L3/L4 evolutionary algorithms + L5 multi-objective optimisation, each with its lab notebook. Note the file numbering runs one ahead of the teaching units: 6_MultiObjectiveOptimisation is unit 5, as 5_EvolutionaryAlgorithms was unit 4. No assignment sheets are in `raw/`. Registration closed 2026-11-03 and is binding; four Java assignments (Artemis, individual work) and a written-or-oral exam are the assessment.
- Dropped on 2026-11-28: Machine Learning for Cybersecurity — course page, 3 lecture pages, homework folder and 4 raw sources removed (raw was git-tracked, so recoverable). Its 13 concept pages survive under other courses, which cite them.
- Dropped on 2026-11-07: Energy Informatics 1 — course page, 6 concept pages, 1 lecture page, 1 tutorial page and the 4 raw PDFs removed (raw was git-tracked, so recoverable).
- Introduction to Deep Learning: lectures 1-5, exercise sets 1-4 and 7, and Test 1 with the professor's own solutions are ingested. Exercise 7 (arrived 2026-12-04) is activation functions and initialization: ReLU/tanh variance derivations, softmax shift invariance, the sigmoid derivative, and a notebook with the depth table and dead-neuron measurements. The official solution leaves the tanh question unanswered; the notebook was not re-run because PyTorch is not installed. The six blackboard pages are handwritten photographs; they were transcribed on 2026-12-05 and carry the PnP setup and the general Var(w)=1/D_in proof. Lecture 5 (arrived 2026-11-28) is 'Multilayer Feedforward Networks II': regression and uncertainty output heads, mixture density networks, categorical cross-entropy and softmax, then activation functions and the regularisation/optimiser chapters. The official Test-1 solutions contain one real error: question 3's final computation graph node adds x^2 where the expression needs x^2*z^3, so its printed value 40.0000061 should be 144.000006 at the test point; at z = +/-1 the mistake is invisible.
- Dropped on 2026-10-20: Hardware-Oriented Security — all pages and raw sources removed.
- Reverse- and Reengineering was dropped on 2026-10-20 and has since been re-registered; lectures 1-8 and homework 1-8 are ingested (lecture 7 'Pointer Analysis' and homework 7 arrived 2026-11-28; homework 6, 7 and 8 are task notes, the sheets say not for submission). Lecture 7 adds pointer normalisation, the cubic worklist/bitvector solver with cycle collapsing, and Steensgaard's unification-based analysis; the deck's own worked example contradicts its caption on one points-to set ({alloc-1,y,z} vs the recomputed {alloc-1,x,y,z}). Lecture 8 adds OO call resolution (CHA/RTA/VTA), the lattice and monotone framework, sign analysis and the worklist algorithm; its formula text layer is damaged in places. Lecture 6's agenda items (control-flow analysis, interprocedural points-to, null-pointer analysis, flow-sensitive points-to) are still not developed.
- Mining Software Repositories (new registration, ingested 2026-10-22): 9 lecture decks and 8 exercise sheets. Every sheet carries an instruction against AI assistance; the student overruled it for the ungraded sheets on 2026-11-12, so E5-E7 are solved, E8 has its theory answered and its graph tasks blocked, and E1-E4 remain task notes. Exercise 6's two datasets (exercise_06_01.xlsx, exercise_06_02.xlsx) arrived 2026-11-25 and are now coded: two raters, 30 rows, Cohen's kappa = 0.831. Exercise 7's three GitHub-measurement tasks still need a PR export (author and commenter logins per PR) that is not in `raw/`. Exercise 8 (arrived 2026-12-04) needs an issue export, a commit export and the Tamburri paper for its graph construction and detection run; its theory is answered.
- Dropped on 2026-10-21: Scaling Database Systems — all pages and raw sources removed.
- Advanced IT Security: lectures 0, 0b, 1-7 and exercise sheets 0-7 are ingested, with official solutions for sheets 1-6. Sheet 6's official PDF arrived 2026-12-04 and confirms every answer; its header mislabels it Sheet 7. Lecture 7 (Authentication) covers identification vs authentication, the four factor classes, address-based trust, password hashing and salt, shadow passwords, web activation and the 2003 Passport .NET reset flaw. Sheet 7 is RSA and public-key cryptography and has no official solution yet. Lecture 5 (slides 127-146) is the randomness block - natural sources, PRNG/CSPRNG, the LCG, Blum Blum Shub, then keys and key management - and it is image-heavy: 13 of its 18 slides carry no text layer. Lecture 6 is public-key cryptography and PKI (Merkle-Hellman knapsack, elliptic curves, digital and electronic signatures, non-repudiation, certificates, CAs, X.509, the PKI life cycle, revocation and OCSP), delivered as two non-overlapping PDFs (1119 = slides 2-30, 1124 = 32-78); slides 1, 16, 18-29 and 31 are in neither. Remaining gaps: no slide material on key establishment or the later agenda topics.
- Virtual Machines and Runtime Systems: lectures 0-4, the `s02` example programs, and exercise sheets 1-6 are ingested. Sheet 6 (arrived 2026-12-04) is implemented and run on this Linux host: threaded, direct-threaded and two-superinstruction interpreters, with identical FDE/threaded/direct traces and medians 0.339/0.312/0.164/0.126 s. Its JVM type-inference half is hand-derived because no JDK is installed. Lecture 4 (s04, 109 slides) delivers all three agenda parts - VM taxonomy, the JVM (class file, bytecode, frames, method calls), interpretation, and garbage collection (reference counting, mark and sweep, two-space copying, conservative, concurrent, generational), ending on the GC cost model - but never gives JIT a chapter, never gives the verification algorithm, and leaves class loading, exceptions, threads and modern collectors out. Sheet 5's MiniVM cannot be executed here: no JDK or cmake is installed, so its traces are hand-executed against the shipped C++ source. `s00.pdf` was re-downloaded on 2026-11-21 and names two dates for the first exam (11.02.2027 and 18.02.2027); what distinguishes them is not stated.
- Dependable Distributed Systems: lectures 1-8 and exercises 1-8 ingested; official exercise-3 solutions cross-checked (their 3.3(a) arithmetic is wrong: the mean is 04:00, not 05:00). Lecture 7 (arrived 2026-11-28) is 'State machine replication and Paxos' - active replication, replica determinism, atomic broadcast, then Paxos with PREPARE/ACCEPT and VIEW-CHANGE and a table over five variants; three slides (throughput/latency) are figures with no numbers. Lecture 8 (arrived 2026-12-04) is Byzantine Paxos: Byzantine validity variants, Bracha randomized binary agreement, PBFT normal case, checkpoints and view change. Exercise 8 reads Paxos Made Live (the paper is not in `raw/`; the public Google Research copy was used) and adds the Paxos/PBFT fault bounds and Byzantine dissemination quorums. The semester plan is still labelled preliminary, so later planned topics have no slides in `raw/`.
- The first five Mining Software Repositories exercise sheets carry an instruction from their owner against AI assistance; the student overruled it for this course on 2026-11-12 (ungraded), so exercise 5 is solved and 1-4 remain task notes.
- Seminar on Hardware Security Solutions for the Internet of Things (ingested 2026-11-02): no lecture slides exist, only the kick-off deck and Overleaf guide. The deck forbids ChatGPT or any other automatic text generation, twice, and grades significant plagiarism 5,0. Whether the complete draft in `raw/.../paper/` is reused is undecided; the active repo is `projects/Seminar/` (skeleton only).
- Exam formats/dates marked TBD were not in the source material and are not guessed.
