---
title: "Weight Initialization"
tags: [concept, deep-learning, semester-2, optimization, initialization]
course: "Introduction to Deep Learning"
source_count: 3
status: current
last_updated: 2026-12-05
prerequisites: ["[[multilayer-perceptron]]", "[[activation-functions]]", "[[backpropagation]]"]
---

## One-line Summary

Weight initialization chooses the variance of each layer's initial weights so that activations and
backpropagated gradients neither vanish nor explode: for tanh the Glorot/Xavier rule is
`Var(W) = 2/(D_in + D_out)`, and for ReLU the He rule is `Var(W) = 2/D_in`.

## Core Intuition

A deep network is a product of many Jacobians. If every layer multiplies the signal by a factor
slightly below one, the signal disappears exponentially; slightly above one, it saturates or
overflows. Initialization is the one place where that factor can be set before any data is seen.

The calculation is a variance budget. For a linear layer `z = W h + b`, assume the weights are
independent, zero-mean, and independent of the inputs. Then the variance of a sum of `D_in`
independent products is `D_in` times the variance of one product. If the activation does not change
the scale — tanh near zero has derivative about one — the forward budget is

```
Var(z^l) = D_{l-1} · Var(W^l) · Var(z^{l-1}).
```

Requiring `Var(z^l) = Var(z^{l-1})` forces `D_{l-1}·Var(W^l) = 1`.

The backward pass is the same calculation with the transpose. Since `∂z/∂h = Wᵀ`, the gradient
variance is multiplied by `D_l·Var(W^l)`. Forward and backward therefore ask for different
variances, `1/D_{l-1}` and `1/D_l`; the Glorot compromise is the harmonic mean
`2/(D_{l-1} + D_l)`. For ReLU the derivative is zero on half the inputs, which contributes a factor
`1/2` to both budgets and gives the He rule `2/D_{l-1}`.

## Formal Definition / Statement

For layer `l` with `D_{l-1}` inputs and `D_l` outputs, write `z^l = W^l h^{l-1} + b^l` and
`h^l = g(z^l)`. Assume:

1. `W_ij` are i.i.d. with mean zero and variance `Var(W^l)`, independent of `h^{l-1}`;
2. the components of `h^{l-1}` are independent with a common variance;
3. for tanh, `z^l` is small at initialization, so `g(z) ≈ z` and `g'(z) ≈ 1`; for ReLU,
   `z^l` is symmetric about zero, so `P(g'(z^l) = 1) = P(g'(z^l) = 0) = 1/2`.

Then the forward and backward recurrences are

```
Forward (tanh):   Var[z^l]       = D_{l-1} · Var(W^l) · Var[z^{l-1}]
Backward (tanh):  Var[∂L/∂z^{l-1}] = D_l · Var(W^l) · Var[∂L/∂z^l]

Forward (ReLU):   Var[z^l]       = (D_{l-1}/2) · Var(W^l) · Var[z^{l-1}]
Backward (ReLU):  Var[∂L/∂z^{l-1}] = (D_l/2) · Var(W^l) · Var[∂L/∂z^l].
```

The initialization rules are the solutions of `factor = 1`:

| Activation | Forward-only | Backward-only | Compromise |
|---|---|---|---|
| tanh / linear near 0 | `1/D_{l-1}` | `1/D_l` | `2/(D_{l-1}+D_l)` — Glorot/Xavier |
| ReLU | `2/D_{l-1}` | `2/D_l` | `4/(D_{l-1}+D_l)` — the exercise's ReLU compromise |

Glorot's uniform form samples `W ~ U(-s, s)` with `s = sqrt(6/(D_{l-1}+D_l))`, because a uniform
variable on `[-s, s]` has variance `s²/3`. He initialization for ReLU commonly uses a Gaussian with
variance `2/D_{l-1}`.

## Key Properties

- **The rule is about variance, not the shape of the distribution.** Gaussian and uniform both work
  once the variance is right; the mean must be zero.
- **The `1/2` is specific to ReLU's zero half-line.** A symmetric distribution around zero makes the
  derivative a Bernoulli variable with `E[(g')²] = 1/2`. Sigmoid and tanh do not have this factor;
  sigmoid additionally has maximum derivative `0.25` and saturates.
- **Forward and backward cannot both be exact unless `D_{l-1} = D_l`.** The compromise minimizes the
  damage; it does not make both products exactly one.
- **PyTorch's default is not Glorot.** `nn.Linear` initializes weights and bias from
  `U(-sqrt(k), sqrt(k))` with `k = 1/in_features`, whose variance is `1/(3·in_features)`. Frameworks
  expose `kaiming_*` and `xavier_*` initializers for the rules above.
- **The same mechanism explains the depth table.** A 20-layer sigmoid MLP with default-style small
  weights reaches about 10% test accuracy on FashionMNIST — random chance — while the same
  architecture with ReLU or ELU trains.
- **Constant initialization is not a variance choice at all.** Setting every weight to the same
  constant makes all hidden units in a layer compute the same function and receive the same
  gradient, so the layer never differentiates its features.

## Worked Example

Take a ReLU layer with `D_{l-1} = D_l = 512`. The He rule gives
`Var(W) = 2/512 = 0.00390625`, standard deviation about `0.0625`. The forward factor is
`(512/2)·(2/512) = 1` and the backward factor is the same, so neither activations nor gradients
change scale in this layer.

Now make the layer narrow to wide: `D_{l-1} = 128`, `D_l = 1024`. Forward-only wants
`2/128 = 0.015625`; backward-only wants `2/1024 ≈ 0.001953`. The compromise is
`4/(128+1024) = 0.003472`. Forward multiplies variance by `(128/2)·0.003472 ≈ 0.222`, and backward
by `(1024/2)·0.003472 ≈ 1.778`. The compromise cannot satisfy both directions, but it keeps both
within a factor of about two instead of letting one explode.

For tanh with the same `128 → 1024` shape, Glorot gives `2/1152 ≈ 0.001736`: forward factor
`128·0.001736 ≈ 0.222`, backward factor `1024·0.001736 ≈ 1.778`.

## Common Pitfalls

- **Forgetting the ReLU factor `1/2`.** Using the tanh rule for ReLU halves the effective signal at
  every layer; using the He rule for tanh doubles it.
- **Confusing the compromise with an exact solution.** `4/(D_in+D_out)` for ReLU and
  `2/(D_in+D_out)` for tanh balance the two directions; they do not make both equal to one unless
  the layer is square.
- **Reading the official solution's damaged formula as `D_l + D_{l-1}`.** The text layer of the
  solution PDF drops the numerator and the fraction bar. The derivation gives
  `Var(W) = 4/(D_l + D_{l-1})` for the ReLU compromise, consistent with forward `2/D_{l-1}` and
  backward `2/D_l`.
- **Thinking the default `U(-1/sqrt(n), 1/sqrt(n))` is Xavier.** It has variance `1/(3n)`, which
  matches neither rule exactly. The exercise's 20-layer failure is what happens when the activation
  and the scale are chosen independently.
- **Assuming initialization fixes every deep-training problem.** It controls the initial variance.
  Saturated sigmoid units, dead ReLU units, poor learning rates, and a bad loss scale are separate
  failure modes.

## Connections

- [[activation-functions]] — the derivative that supplies the ReLU factor `1/2` and the sigmoid
  ceiling `0.25`.
- [[vanishing-and-exploding-gradients]] — the failure mode the variance rules prevent.
- [[backpropagation]] — the transpose Jacobian that gives the backward recurrence.
- [[multilayer-perceptron]] — the stack of affine layers and non-linearities being initialized.
- [[neural-network-training-loop]] — where initialization sits relative to the optimizer and data.
- [[introduction-to-deep-learning-exercise-7]] — the derivation, the FashionMNIST depth table and
  the dead-neuron measurements.

## Open Questions

- **The general proof lives on the board, not in the sheet.** Panels 5–6 of
  `07_blackboard_notes.pdf` derive `Var(y) = D_in·Var(x)·Var(w)` once for an arbitrary layer, so
  `Var(w) = 1/D_in` preserves the variance; the sheet's forward/backward split is that same fact
  applied twice. The board was transcribed on 2026-12-05 — the earlier "image-only, unreadable"
  note recorded a limit of the text-only tooling, not of the source.
- **The exercise's compromise is stated without a name.** It matches the usual Glorot-style
  averaging argument, but the sheet does not cite Glorot and Bengio for the ReLU case explicitly
  beyond the tanh question's hint.
- **The notebook's numbers are source-reported.** The FashionMNIST accuracies, dead-neuron counts
  and trained `.pt` checkpoints ship with the exercise, but this host has no PyTorch, so no training
  run was repeated here.
