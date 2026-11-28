---
title: "Universal Approximation Theorem"
tags: [concept, deep-learning, semester-2, neural-networks]
course: "Introduction to Deep Learning"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[multilayer-perceptron]]", "[[activation-functions]]", "[[linear-algebra-for-deep-learning]]"]
---

## One-line Summary

The universal approximation theorem says a single hidden layer with enough neurons can approximate
any continuous function on a compact domain to any accuracy — the catch is that "enough" can mean
an exponential number of neurons, which is why depth buys compactness, not just power.

## Core Intuition

The section starts where [[multilayer-perceptron]] left it: an MLP with one hidden layer solved
XOR. Does one hidden layer solve *everything*? The deck answers with two steps. First it shows that
the non-linearity is doing all the work: if you replace every activation with the identity, a
multi-layer network collapses to a single linear map and can express only linear functions. Then it
states the theorem that says the opposite holds once the activations are genuinely non-linear.

The intuition behind "one layer is enough" is a detector view. On binary inputs, a Boolean function
can be computed by one hidden unit per input pattern that should fire, each tuned to fire for that
one pattern; the output sums the hits. That is universal, but it is grid-like: you need roughly one
unit per pattern, so the network's width explodes. The parity example makes the cost explicit and
is the honest punchline — universality via a wide 2-layer net is real, but it is memorisation, not
generalisation.

## Formal Definition / Statement

**Linear activations make the network linear.** For a two-layer MLP h = g(A1x + b1),
ŷ = g(A2h + b2), and g(x) = x:

ŷ = A2(A1x + b1) + b2 = A2A1x + A2b1 + b2 = Ax + b.

So "with linear activations, a multi-layer network can only express linear functions" — depth adds
nothing without a non-linearity.

**The theorem.** Finite sums of the form

G(x) = Σ_{j=1..N} α_j σ(a_j⊤x + b_j)

are *dense* in the space of continuous functions C(I^n) on the n-dimensional unit cube I^n. In
words: given any continuous f ∈ C(I^n) and any ε > 0, there is such a sum G with
|G(x) − f(x)| < ε for all x ∈ I^n. It "has been proven for various activation functions —
logistic sigmoid, ReLU, …".

**Two-sided form.** In theory one hidden layer suffices "if we have enough hidden nodes in the
layer (proven late 80s)". In practice "limited width and having instead more layers leads to better
results". The dual (arbitrary-depth) result: an infinitely deep MLP with width at least n + 4 per
layer (n = input dimension) can also learn everything (Lu et al., 2017).

## Key Properties

**The theorem is about approximation, not learnability.** Density says a good G *exists*; nothing
here says gradient descent finds it, or that the weights generalise. The deck separates these
immediately in the next slide.

**Universality via width costs exponentials.** The cost slide is blunt: universality of 2-layer
networks "requires exponential width", "leads to an exponential increase in memory and computation
time", and "doesn't lead to generalization → network simply memorizes inputs".

**Depth buys compactness, via a composition prior.** "Deep networks can represent functions more
compactly (with fewer parameters)"; the inductive bias is that "complex functions [are] modeled as
composition of simple functions", giving "more compact models and better generalisation
performance".

**The width bound for the deep case is n + 4.** Unlike the width case (no finite bound), the
depth-direction theorem has a concrete per-layer width; the deck cites it without proof.

## Worked Example

**Plausibility check, binary inputs.** For x ∈ {0,1}^D, one hidden unit per positive pattern p with
f(p) = 1: weights a_j = +1 where p_j = 1 and a_j = −1 where p_j = 0, and bias b = −n_p + 0.5 with
n_p = number of ones in p. The unit computes a⊤x = (# ones of x where p has a 1) − (# ones of x
where p has a 0) ≤ n_p, with equality only when x = p. So [a⊤x + b > 0] = 1 exactly when x = p. The
concrete detector for p = (0,1,1) is a = (−1,1,1)⊤, b = −1.5, which fires only on (0,1,1)
(computed from the slide's eight-row truth table: the unit is the only one with a⊤x + b = 0.5 > 0).
Since at most one detector fires, ŷ = Σ_i h_i = f(x). The price: up to 2^D hidden units.

**Parity function.** f(x1,…,xD) = 1 iff Σ xi is odd, i.e. the XOR of all inputs. Shallow (one hidden
layer) needs one detector per odd pattern → 2^(D−1) hidden units. Deep: a tree of XOR blocks each
being the small MLP from section 4.1, giving D − 1 blocks, size linear in D and depth ≈ log2 D.
The slide's D = 32 headline figures: **computed** — 2^31 = 2147483648 hidden units (the slide writes
231 ≈ 2·10^9), versus 31 XOR blocks at 3 units each = 93 units. That is a factor of roughly
2.3 × 10^7 in units for the same function.

## Common Pitfalls

- **Reading "universal" as "guaranteed to work".** Existence of a network is not existence of a
  training procedure that finds it, nor of generalisation.
- **Forgetting the non-linearity.** The whole result depends on σ being non-linear; with identity
  activations the deep network is just Ax + b.
- **Assuming one hidden layer is the practical answer.** It is enough in theory and disastrous in
  width; the deck recommends limited width plus more layers.
- **Confusing the width theorem with the depth theorem.** The width case has no finite bound on
  neurons; the depth case (Lu et al. 2017) fixes width at n + 4 per layer — different results.
- **Treating the detector construction as a training method.** It is a hand-built existence proof,
  not something gradient descent discovers.

## Connections

- [[multilayer-perceptron]] — the XOR MLP whose expressivity the theorem generalises.
- [[activation-functions]] — non-linearity is the hypothesis of the theorem; σ and ReLU are the named
  cases.
- [[representation-learning]] — the shallow-to-deep shift is the same "learn the features" argument
  seen as a compactness result.
- [[backpropagation]] — the deck's second open issue; correctness of the nets here assumes we can
  train them at all.
- [[introduction-to-deep-learning-lecture-3]] — where the forward/backward machinery the nets need
  was built.
- [[introduction-to-deep-learning-lecture-4]] — section 4.3, the source of this page.

## Open Questions

- **The theorem is stated without proof**; only the binary plausibility case and the parity example
  are worked, and both are special to Boolean inputs.
- **What "dense" and C(I^n) mean** is asserted in one clause; the deck assumes the analysis
  background rather than defining it.
- **The n + 4 depth bound is cited to Lu et al. (2017) with no intuition** for why width n + 4 is the
  threshold.
- **No quantitative trade-off is given** between depth and width beyond the parity example, so how
  compact a real deep net could be is left open.
