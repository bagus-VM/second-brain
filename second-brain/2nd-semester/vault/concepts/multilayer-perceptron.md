---
title: "Multilayer Perceptrons"
tags: [concept, deep-learning, semester-2, neural-networks]
course: "Introduction to Deep Learning"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[perceptron]]", "[[logistic-regression]]", "[[linear-algebra-for-deep-learning]]"]
---

## One-line Summary

A multilayer perceptron (MLP) is a feedforward stack of layers, each applying an affine
transformation a⊤x + b followed by a non-linear activation g, so that the output layer performs
linear or logistic regression on a *learned* re-representation of the input — the smallest change
that escapes the straight-line decision boundary that made XOR unsolvable for a single perceptron.

## Core Intuition

The lecture starts from the model lecture 3 ended on. Logistic regression is ŷ = σ(w⊤x), and its
decision boundary is the set S = w⊤x = 0. In two dimensions that is a straight line — with
S = w0 + w1x1 + w2x2 we can write it explicitly as x2 = −(w0 + w1x1)/w2 — and in k dimensions it is
a hyperplane. Choosing a threshold other than 0.5 does not help: predicting class 1 when σ(S) > t
is equivalent to S > ln(t/(1−t)), so a different threshold only moves the boundary to a *parallel*
line. The classifier's expressive power is exactly "one straight cut".

That one fact decides which Boolean functions are learnable. OR (x1 + x2 > 0.5), AND
(x1 + x2 > 1.5) and NAND (x1 + x2 < 1.5) are each a single straight cut, hence each is a single
perceptron. XOR is not. Its output-1 points (0,1) and (1,0) lie on one diagonal of the unit square
and its output-0 points (0,0) and (1,1) on the other, and no line separates them. "Visually it is
obvious" — the lecture then proves it formally with convexity.

The resolution is not a better classifier, it is a better *representation*. A linear classifier with
non-linear features w⊤ψ(x) > −w0 separates XOR: use ψ(x) = (x1, x2, x1x2) in 3-D, or
ψ(x) = (x, x2) for the 1-D "class 1 for small |x|" example. The catch is that choosing ψ by hand is
hard — "this was the dominant approach until the 2000s (vision, speech, …)". Representation learning
is the shift from choosing the features to *learning* them: the human supplies the function family,
the network supplies the function. XOR is the smallest demonstration:
XOR(x1, x2) = AND(OR(x1, x2), NAND(x1, x2)) — one hidden layer of two perceptrons feeding an output
perceptron, "our first Multi-Layer Perceptron".

## Formal Definition / Statement

**The XOR construction.** With weights wOR = (1,1) and bias wOR,0 = −0.5, wNAND = (−1,−1) and bias
wNAND,0 = +1.5, and wAND = (1,1) with bias wAND,0 = −1.5:

h1 = σ(wOR⊤x + wOR), h2 = σ(wNAND⊤x + wNAND), ŷ = σ(wAND⊤h + wAND), with h = (h1, h2).

Stacking the two hidden neurons into one vector: h = σ(Wx + w), where W has wOR and wNAND as its
rows and w collects the two biases; then ŷ = σ(wAND⊤h + wAND). "Parameters can be learned using
backprop." The map h(x) is a non-linear feature of x, and the lecture names it a hidden layer.

**MLP.** A feedforward neural network links neurons so that each inner cell takes the outputs of
other cells as input — **no feedback connections**; an MLP is the most common kind. Cells are
structured in layers: the input layer takes the features of an instance; one or more hidden layers
use the previous layer's output; the output layer is "the only results that are observed from the
outside". MLPs are typically **fully connected** (every neuron of a layer connects to every neuron of
the next). **Width** = neurons in a layer, **depth** = number of layers. A network is a computation
graph in which every edge carries a weight w.

**Functional form.** Each neuron computes an affine transformation (a⊤x + b) followed by a
non-linear activation g. Each layer i (except the input) is a vector-valued function
h_i = g(A_i h_{i−1} + b_i), and the whole network is the composition
ŷ = f(x) = f4(f3(f2(f1(x)))), with h0 = x.

## Key Properties

**Three readings of the same object — the lecture's "three perspectives".** *Functional:* each
neuron is affine-then-activate, each layer composes, the network is one composite function — and, as
the slides put it, "Neural Network: specifies a computation graph!", which is what makes the gradient
cheap ([[computation-graphs]]). *Representational:* each hidden layer re-represents the input as a
new vector, and the output layer is "just doing simple linear/logistic regression on the last
representation". *Biological:* cells that "fire if they get stimuli", with the deck's caveat that
modern ANNs "differ much from their biological counterpart".

**The two open issues the deck leaves are exactly the next two sections.** "Expressivity" — can one
hidden layer solving XOR generalise to any function? ([[universal-approximation-theorem]]).
"Training" — how to train arbitrary architectures efficiently? ([[backpropagation]]).

**The construction only classifies cleanly after scaling.** The XOR weights sit exactly on their
thresholds, so the sigmoids are soft: with the raw weights the deepest output is 0.4366 and never
crosses 0.5 — all four inputs get the same class (**computed**) — while at c = 10 the outputs are
0.0072, 0.9924, 0.9924, 0.0072 (**computed**). The deck's remark that "weights can be scaled by any
c > 0 (e.g. c = 10) to push σ closer to 0 / 1" is what repairs this.

## Worked Example

Take the deck's XOR MLP and run (x1, x2) = (1, 0). OR fires (1 + 0 > 0.5) and NAND fires
(1 + 0 < 1.5), so h ≈ (0.6225, 0.6225) and the AND gate emits ŷ ≈ 0.4366 with the unscaled weights.
For (0,0): OR off, NAND on, h ≈ (0.3775, 0.8176), ŷ ≈ 0.4244. Both land on the same side of 0.5 —
the marginal failure above — whereas scaling by c = 10 gives h ≈ (0.9933, 0.9933) → 0.9924 for
(1,0) and (0.0067, 1.0) → 0.0072 for (0,0) (**computed**). The XOR table is then reproduced exactly.

## Common Pitfalls

- **Expecting a single non-linear activation to bend the boundary.** A single neuron with any
  monotone activation still thresholds at one value of a⊤x, so it is still linear; the bend comes
  from *stacking* layers, not from the activation alone.
- **Thinking a non-0.5 threshold adds power.** It only shifts the boundary to a parallel line.
- **Believing the XOR weights classify as printed.** As shown above, they need the c-scaling to
  leave the 0/1 saturation zone; the raw network is correct in the limit but marginal in practice.
- **Confusing width and depth.** Width is neurons per layer, depth is the number of layers; the
  expressivity results treat them as separate resources.
- **Reading "hidden" as unobserved in the loss.** Only the output layer is compared to y, which is
  what makes training hidden units a non-trivial problem.

## Connections

- [[perceptron]] — the single linear unit XOR defeats, and the entry point for the OR/AND/NAND gates.
- [[logistic-regression]] — the linear classifier whose decision boundary S = w⊤x = 0 this page
  bends by stacking.
- [[representation-learning]] — the framing the lecture gives to the ψ-features shift: learn the
  transformation instead of choosing it.
- [[computation-graphs]] — the MLP named as a computation graph, which is what makes backprop work.
- [[backpropagation]] — the training method the XOR slide promises ("parameters can be learned
  using backprop"), developed in section 4.4.
- [[universal-approximation-theorem]] — the answer to the deck's "Expressivity" open issue.
- [[introduction-to-deep-learning-lecture-3]] — the single-layer stack this lecture extends.
- [[introduction-to-deep-learning-lecture-4]] — sections 4.1 and 4.2, the source of this page.

## Open Questions

- **What "expressivity" means is deferred to section 4.3**; the deck only poses the question here.
- **How to train the hidden layer is left open** until section 4.4 — the XOR slide says "learned
  using backprop" without showing it.
