---
title: "Vanishing and Exploding Gradients"
tags: [concept, deep-learning, semester-2, optimization, backpropagation]
course: "Introduction to Deep Learning"
source_count: 2
status: current
last_updated: 2026-12-04
prerequisites: ["[[backpropagation]]", "[[activation-functions]]", "[[weight-initialization]]"]
---

## One-line Summary

Vanishing and exploding gradients are the two failure modes of a deep product of Jacobians: when
each layer shrinks the gradient, early layers stop learning; when each layer amplifies it, training
becomes unstable or overflows.

## Core Intuition

Backpropagation multiplies derivatives. For a chain of layers, the gradient at an early layer is a
product of one Jacobian per later layer. If a typical factor is below one, the product shrinks
exponentially with depth; if it is above one, the product grows exponentially. Depth is the
exponent, so even a small per-layer imbalance becomes decisive in a 20-layer network.

Sigmoid makes the shrinking case concrete. Its derivative is `σ(1−σ)`, whose maximum is `0.25`.
A stack of sigmoid layers therefore multiplies the gradient by at most `0.25` per layer, and
usually by much less once units saturate. The early layers receive almost no learning signal,
which is why the exercise's 20-layer sigmoid MLP stays at 10% accuracy on FashionMNIST — random
chance for ten classes.

ReLU changes the factor to `1` for active units, which is why it trains deep networks. It has its
own pathology: a unit that is always on the negative side has derivative zero forever, so it is a
"dead neuron" that consumes memory and compute without contributing. ELU and other ReLU variants
keep a non-zero negative branch to avoid that.

## Formal Definition / Statement

For a network with layers `l = 1…L`, write the layer Jacobian as
`J_l = ∂h^l/∂h^{l-1}`. The gradient with respect to an early activation is

```
∂L/∂h^1 = J_1ᵀ J_2ᵀ … J_Lᵀ · ∂L/∂h^L.
```

If the relevant norm of each Jacobian is bounded by `ρ < 1`, the gradient norm is bounded by
`ρ^{L−1}` and vanishes geometrically. If the factors are bounded below by `ρ > 1`, it grows
geometrically. The variance recurrences of [[weight-initialization]] are the same statement for
random weights: the per-layer multiplier is `D·Var(W)·E[(g')²]`.

For sigmoid, `E[(g')²] ≤ 0.25² = 0.0625` at the maximum and is smaller elsewhere. For ReLU with
symmetric pre-activations, `E[(g')²] = ½`, which is exactly why the He rule uses `Var(W) = 2/D`.

## Key Properties

- **Depth turns a small bias into an exponential.** A factor of `0.9` per layer is `0.12` after
  20 layers; `1.1` per layer is `6.7`.
- **Saturation is the sigmoid/tanh problem.** Far from zero, the derivative is nearly zero, so
  even a well-scaled initialization can stop learning once activations drift.
- **Explosion is not fixed by clipping alone.** Clipping bounds the update, but the underlying
  Jacobian product is still ill-conditioned.
- **ReLU avoids vanishing for active units but can kill units.** Dead neurons are the mirror-image
  failure: a zero gradient is stable, not informative.
- **Initialization controls the initial factor, not the whole trajectory.** Learning rate,
  normalization and architecture decide whether the factor stays near one.
- **The remedy is structural as well as numerical.** Residual connections give gradients a short
  path; normalization keeps pre-activations in a useful range.

## Worked Example

The exercise's depth table is the clean demonstration. With ten hidden units and sigmoid
activations, four layers reach better than 80% test accuracy, eight layers reach 57%, ten layers
47%, and twenty layers 10% — chance. The 20-layer, 50-unit run prints test accuracy `0.10` after
every one of five epochs.

Now change only the activation and the initialization story changes with it. ReLU's active half
has derivative one, so the gradient survives depth; the notebook measures the cost by counting
neurons whose activation is zero on every training example. ELU keeps a non-zero negative branch
and is the comparison model.

The arithmetic behind the remedy is the He rule: with `Var(W) = 2/D_in`, the forward multiplier is
`(D_in/2)·(2/D_in) = 1`, and for a square layer the backward multiplier is also one. The product
no longer has a built-in exponential trend.

## Common Pitfalls

- **"Deeper is always better."** Without a gradient path and a suitable activation, extra layers
  make optimization worse, not just slower.
- **Confusing vanishing with a small learning rate.** A small step size scales every gradient;
  vanishing gradients specifically shrink the early-layer signal relative to later layers.
- **Assuming ReLU solves everything.** Dead units, unbounded activations and a bad learning rate
  can still stop training.
- **Using sigmoid's maximum `0.25` as if it were typical.** Saturation makes the actual derivative
  much smaller for most units, so the real product is worse than the bound.
- **Treating gradient clipping as a cure for vanishing.** Clipping only acts on large gradients;
  it does nothing for a signal that has already disappeared.

## Connections

- [[weight-initialization]] — the variance rules that keep the per-layer factor near one.
- [[activation-functions]] — the derivatives that determine the factor.
- [[backpropagation]] — the product of Jacobians that creates the problem.
- [[multilayer-perceptron]] — the architecture whose depth exposes it.
- [[neural-network-training-loop]] — where clipping, normalization and optimizer choices act.
- [[introduction-to-deep-learning-exercise-7]] — the depth table and the dead-neuron
  measurements.

## Open Questions

- **The notebook was not re-run here.** The accuracy table and dead-neuron counts are the
  exercise's printed output; this host has no PyTorch.
- **The sheet does not discuss residual connections or normalization layers.** They are standard
  remedies and are named as such, but they are not part of this exercise's required answer.
- **The exact dead-neuron counts are not in the extracted text output.** The notebook prints them
  at run time; the `.pt` checkpoints needed to reproduce them are present, but no inference was
  run.