---
title: "Introduction to Deep Learning — Lecture 4 Overview (Multilayer Perceptrons / Feedforward Networks I)"
tags: [topic, introduction-to-deep-learning, semester-2, deep-learning]
course: "Introduction to Deep Learning"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[introduction-to-deep-learning-lecture-3]]"]
---

## One-line Summary

Lecture 4 breaks the linear decision boundary: it uses XOR to show why a single perceptron cannot
solve every Boolean function, stacks perceptrons into a hidden layer to fix it, states how far one
hidden layer can go (universal approximation, at an exponential width), and supplies the algorithm
that trains the whole thing — backpropagation.

## Core Map

```
Lecture 4 — Multilayer Perceptrons / Feedforward Networks I
(adapted from Geiger, Tübingen DL — L03 Deep Neural Networks, L02 Computation Graphs)
│
├── 4.1 The XOR problem
│   ├── logistic regression ŷ = σ(w⊤x); boundary S = w⊤x = 0 is a line/hyperplane
│   ├── 2D boundary x2 = −(w0 + w1x1)/w2; other thresholds t → parallel lines (S > ln(t/(1−t)))
│   ├── OR / AND / NAND are single perceptrons; XOR has no line
│   ├── convexity proof: both classes are convex, the segment must lie in both half-spaces — contradiction
│   ├── non-linear features ψ(x) = (x, x²) or (x1, x2, x1x2) → linearly separable
│   ├── representation learning: choose the function family, learn the function
│   └── XOR = AND(OR, NAND) as a 2-neuron hidden layer — "our first MLP"
│        -> [[multilayer-perceptron]] -> [[representation-learning]]
│
├── 4.2 Multilayer perceptrons
│   ├── feedforward, no feedback; input / hidden / output layers; typically fully connected
│   ├── width = neurons per layer, depth = number of layers
│   ├── functional: neuron = affine a⊤x + b then activation g; layer h_i = g(A_i h_{i−1} + b_i)
│   ├── representational: each hidden layer re-represents; output layer = linear/logistic regression
│   ├── biological — with the deck's own caveat
│   └── open issues: expressivity, efficient training
│        -> [[multilayer-perceptron]] -> [[computation-graphs]]
│
├── 4.3 Expressivity of MLP
│   ├── linear activations → multi-layer collapses to Ax + b
│   ├── universal approximation: Σ αj σ(aj⊤x + bj) dense in C(Iⁿ); σ = sigmoid, ReLU, …
│   ├── one hidden layer is enough (enough width, late 80s); dual depth case width n+4 (Lu 2017)
│   ├── binary plausibility: one detector per positive pattern, cost up to 2^D units
│   ├── width vs depth: exponential width + no generalisation, vs compact compositions
│   └── parity: 2^(D−1) shallow vs a tree of D−1 XOR blocks
│        -> [[universal-approximation-theorem]]
│
└── 4.4 Training MLPs: backpropagation
    ├── mini-batch SGD loop (same as lecture 3); free params = all weights + biases
    ├── chain rules; worked example f(t) = t⁶ + 3t²log(t)²
    ├── computation graph forward/backward; fan-out sums all incoming gradients
    ├── modularity: a node only knows gradients w.r.t. its own arguments
    ├── logistic regression 1D: ∂L/∂u = ŷ − y; ∂L/∂w1 = (ŷ − y)x
    ├── full 2-2-1 MLP worked example → PyTorch autograd check
    └── OO view: node.value forward, node.grad backward
         -> [[backpropagation]] -> [[stochastic-gradient-descent]]
```

## Key Concepts at a Glance

| Page | Core idea |
|------|-----------|
| [[multilayer-perceptron]] | XOR defeats any line; stacking perceptrons into a hidden layer fixes it |
| [[universal-approximation-theorem]] | One hidden layer approximates any continuous function — at exponential width |
| [[backpropagation]] | Gradients by the chain rule over the computation graph; fan-out sums |
| [[perceptron]] | The single linear unit and its XOR limit (lecture 3) |
| [[logistic-regression]] | The linear classifier whose boundary section 4.1 bends by stacking |
| [[computation-graphs]] | The forward/backward machinery backprop runs on (lecture 3) |
| [[binary-cross-entropy]] | The loss whose ŷ − y gradient simplifies the output layer |
| [[activation-functions]] | Non-linearity is why a deep net is not just Ax + b |

## Lecture Structure

1. **4.1 The XOR problem** — logistic regression's decision boundary as a line/hyperplane; the
   explicit 2-D boundary and the threshold remark; OR/AND/NAND as single perceptrons against XOR's
   missing line; the convexity proof; non-linear features ψ and representation learning; XOR as
   AND(OR, NAND) written as h = σ(Wx + w), ŷ = σ(wAND⊤h + wAND) — the first MLP, "learned using
   backprop".
2. **4.2 Multilayer perceptrons** — feedforward networks and their layer structure; width and depth;
   the three perspectives (functional, representational, biological); the two open issues
   (expressivity, efficient training).
3. **4.3 Expressivity of MLP** — linear activations collapse to Ax + b; the universal approximation
   theorem and its variants (sigmoid, ReLU, the n + 4 depth result); the binary-input plausibility
   construction; width vs depth and the non-generalisation caveat; the parity function's
   2^(D−1) vs D − 1 blow-up.
4. **4.4 Training MLPs: backpropagation** — the mini-batch SGD loop; the gradient of the negative
   log-likelihood; uni- and multivariate chain rules with the worked derivative; computation-graph
   forward/backward; the fan-out summation; logistic regression with 1-D input; the full 2-2-1 MLP
   worked example in scalar and vector form, one gradient step, and the PyTorch check; the
   object-oriented node.value/node.grad view.
5. **Summary** — expressions are computation graphs; values forward, gradients backward; multiple
   incoming gradients are summed; modularity; one forward/backward pass per data point.

## Exam-Relevant Points

1. **XOR's non-separability and its convexity proof** are the section's argument: one class's points
   are a convex set, both positive examples force the segment between them into the positive
   half-space, both negative examples force it into the negative half-space, and the intersection
   cannot be in both — contradiction.
2. **The XOR-as-MLP construction** — weights (1,1) / (−1,−1) / (1,1) with biases −0.5 / +1.5 / −1.5
   — and the fact that the weights must be scaled (c = 10) for the soft sigmoids to classify cleanly
   (**computed**: raw outputs cap at 0.4366, scaled give 0.0072 / 0.9924).
3. **Linear activations give a linear network**: ŷ = A2(A1x + b1) + b2 = Ax + b.
4. **The universal approximation theorem statement** — G(x) = Σ αj σ(aj⊤x + bj) is dense in C(Iⁿ)
   — plus its cost: exponential width, exponential memory/time, no generalisation.
5. **The parity numbers** (**computed**): D = 32 shallow needs 2^31 = 2147483648 hidden units, versus
   31 XOR blocks of 3 units = 93 units — the depth-versus-width argument in one line.
6. **The chain-rule worked derivative** 6t⁵ + 6t log(t)² + 6t log(t) (verified numerically).
7. **The fan-out rule** ∂L/∂y = ∂L/∂u·∂u/∂y + ∂L/∂v·∂v/∂y — "all incoming gradients must be summed
   up".
8. **The 2-2-1 MLP example** end to end: forward z = (0,1), h = (0.5, 0.731), ŷ = 0.567, L = 0.568;
   backward ∇vL = (−0.217,−0.317), ∇WL = `[[−0.217,−0.433],[0.085,0.170]]`; one α = 1 step lifts
   ŷ to 0.852.
9. **σ′(z) = σ(z)(1 − σ(z)) ≤ 0.25** — the shrinking-signal bound.

## Connections

- [[introduction-to-deep-learning-lecture-3]] — the single-layer stack (linear regression, gradient
  descent, perceptron, logistic regression, computation graphs) this lecture extends; its linear
  classifier is exactly what XOR defeats.
- [[multilayer-perceptron]] — sections 4.1 and 4.2.
- [[universal-approximation-theorem]] — section 4.3.
- [[backpropagation]] — section 4.4.
- [[computation-graphs]], [[pytorch-tensors-and-autograd]] — the forward/backward machinery the MLP
  example and the autograd check reuse.
- [[binary-cross-entropy]], [[activation-functions]], [[logistic-regression]] — the pieces the MLP
  example assembles.
- [[stochastic-gradient-descent]], [[gradient-descent-for-neural-networks]] — the training loop the
  gradients feed.
- The deck is explicitly the *first* part ("04_multi_layer_nns_1"), so a continuation is expected but
  has no source in `raw/`.

## Open Questions

- **The deck announces a continuation it does not deliver.** On the hidden-layer gradient it remarks
  that σ′(z) = σ(z)(1 − σ(z)) ≤ 0.25 so "the signal shrinks in each layer (more in lecture 5)", and
  the deck then stops at the summary. That continuation has since arrived: lecture 5's §5.2 names the
  two sigmoid problems explicitly and quantifies the saturation
  ([[introduction-to-deep-learning-lecture-5]]).
- **The whole deck is marked as part one only** ("04_multi_layer_nns_1"). The `..._2` deck is now
  ingested as [[introduction-to-deep-learning-lecture-5]]; it does not continue the expressivity
  argument, it turns to output heads, activations, initialisation and regularisation, so "part two" is
  a different subject rather than the second half of §4.3.
- **The vanishing-gradient remark is the only forward pointer**, and no slide names the vanishing/
  exploding-gradient problem explicitly.
- **The universal approximation theorem and the Lu et al. (2017) depth result are cited without
  proof**; only the binary-input plausibility case is worked.
- **No regularisation, dropout, or initialisation is discussed**, so the training section stops at
  the SGD loop.
- **The biological perspective is stated then qualified** ("modern Artificial Neural Networks differ
  much from their biological counterpart") with no further development.
