---
title: "Backpropagation"
tags: [concept, deep-learning, semester-2, neural-networks]
course: "Introduction to Deep Learning"
source_count: 1
status: current
last_updated: 2026-11-21
prerequisites: ["[[computation-graphs]]", "[[binary-cross-entropy]]", "the chain rule"]
---

## One-line Summary

Backpropagation is the efficient computation of ∂L/∂w for an arbitrary network by walking the
computation graph backward: each node multiplies the upstream gradient by its own local derivative,
gradients from multiple paths are summed (the multivariate chain rule), and the stored forward
values make one pass cost the same order as one forward evaluation.

## Core Intuition

The mini-batch SGD loop from lecture 3 needs one ingredient the lecture has not yet supplied:
∇wL(ŷ,y) "for arbitrary networks". The loop itself is unchanged — draw a mini-batch, do a forward
and backward pass per point, average the per-point gradients, step. The question is only *how* to
get those gradients cheaply, and backpropagation is the answer: differentiate the program, not the
formula.

Two things make it work. First, the chain rule composes local derivatives; a node never needs to
know anything about the rest of the graph. Second, when a value fans out to several consumers, the
contributions come back and are summed — that is the multivariate chain rule, and it is the only
rule the algorithm needs beyond elementwise products. The result is that gradients cost about one
forward pass, which is what makes arbitrarily deep networks trainable at all.

## Formal Definition / Statement

**The training loop (mini-batch SGD), as printed.**

```
1  Input: training data D, learning rate α, mini-batch size |B|
2  initialize all weights w_ij randomly
3  repeat
4      draw a random mini-batch B ⊂ D
5      for each (x, y) ∈ B: compute ∇_w L(ŷ, y)         ▷ forward + backward pass
6      w_ij ← w_ij − (α/|B|) Σ_{(x,y)∈B} ∂L(ŷ,y)/∂w_ij   for all i, j
7  until max. number of iterations reached or error on validation data does not improve
```

Free parameters are "all weights w_ij of all layers (incl. biases)".

**Goal.** Compute the gradient of the negative log-likelihood ∇w Σ_i −log p_model(yi | xi, w), or
more generally ∇w L(y, X, w) = Σ_i ∇w L(yi, xi, w); by linearity of the sum, one works per data
point and sums.

**Chain rules.** Uni-variate: d/dx f(g(x)) = (df/dg)(dg/dx). Multivariate:
d/dx f(g1(x),…,gM(x)) = Σ_{i=1..M} (∂f/∂gi)(dgi/dx).

## Key Properties

**The deck's worked chain-rule example is arithmetically correct.** With
f(t) = t^6 + 3t^2 log(t)^2, rewritten as f = x^3 + 3xy^2 with x = t^2, y = log(t), and dx/dt = 2t,
dy/dt = 1/t:

df/dt = (3x^2 + 3y^2)·2t + (6xy)·(1/t) = (3t^4 + 3log(t)^2)·2t + 6t^2log(t)/t
      = 6t^5 + 6t log(t)^2 + 6t log(t).

**computed** — a central finite-difference check of d/dt[t^6 + 3t^2 ln(t)^2] at t = 0.5, 1, 2, 3, 5
reproduces this expression to six decimals (e.g. 206.083202 at t = 2, 1499.500 at t = 3), so the
slide's printed derivative stands as written.

**Fan-out: all incoming gradients are summed.** For L(u(y(x)), v(y(x))):

∂L/∂y = (∂L/∂u)(∂u/∂y) + (∂L/∂v)(∂v/∂y).

"All incoming gradients must be summed up!" — the single most testable line in the section.

**Modularity.** "Each node must only 'know' how to compute gradients w.r.t. its own arguments", so
the same backward routine composes any graph built from nodes it understands.

**The signal shrinks going backward through sigmoids.** σ′(z) = σ(z)(1 − σ(z)) ≤ 0.25, so each
sigmoid layer attenuates the error signal by at most a quarter — the lecture flags "more in
lecture 5" (see Open Questions).

## Worked Example

**Computation graph, L = 2x².** Forward (1) y = x², (2) L = 2y. Backward: ∂L/∂y = 2 (local), then
∂L/∂x = (∂L/∂y)(∂y/∂x) = 2·2x = 4x. At x = 2 that is ∂L/∂x = 8, and `torch`/autograd reproduces it.

**Logistic regression, 1-D input.** u = w0 + w1x, ŷ = σ(u), L = BCE(ŷ,y). The BCE-plus-sigmoid
collapse gives ∂L/∂ŷ = (ŷ − y)/(ŷ(1 − ŷ)), ∂ŷ/∂u = ŷ(1 − ŷ), so ∂L/∂u = ŷ − y; then
∂L/∂w0 = ŷ − y and ∂L/∂w1 = (ŷ − y)·x. The sigmoid's local derivative cancels exactly against BCE,
which is why the BCE gradient never vanishes on confident wrong predictions — the same collapse as
on [[binary-cross-entropy]].

**Full 2-2-1 MLP.** Setup: x = (1,2)⊤, y = 1, W = `[[1,−0.5],[0.5,0.25]]`, b = 0, v = (2,−1)⊤,
c = 0, sigmoid activations, BCE loss; z = Wx + b, h = σ(z), u = v⊤h + c, ŷ = σ(u), L = BCE.

*Forward* (**computed**): z = (0,1), h = (0.5, 0.731059), u = 0.268941, ŷ = 0.566833, L = −log ŷ
= 0.567691 (y = 1).

*Backward* (**computed**): dL/du = ŷ − y = −0.433167; ∇vL = dL/du·h = (−0.216583, −0.316670);
dL/dc = −0.433167; dL/dh = dL/du·v = (−0.866334, 0.433167); dL/dz = dL/dh ⊙ h ⊙ (1 − h)
= (−0.216583, 0.085166); ∇WL = dL/dz·x⊤ = `[[−0.216583,−0.433167],[0.085166,0.170332]]`;
∇bL = dL/dz = (−0.216583, 0.085166).

*Vector form.* δu = ŷ − y; ∇vL = δu h, ∇cL = δu; δz = (v δu) ⊙ h ⊙ (1 − h);
∇WL = δz x⊤, ∇bL = δz — with ⊙ the element-wise product. Deeper nets repeat the hidden-layer step
once per layer, replacing δz by W⊤δ.

*One step, α = 1* (**computed**): W ← `[[1.216583, −0.066833],[0.414834, 0.079668]]`,
v ← (2.216583, −0.683330), b ← (0.216583, −0.085166), c ← 0.433167, and the new prediction rises
ŷ = 0.566833 → 0.852113 (target y = 1).

**PyTorch check.** Autograd on the same tensors prints W.grad = `[[−0.2166,−0.4332],[0.0852,0.1703]]`
and v.grad = (−0.2166,−0.3167) — the by-hand numbers, matching to the printed precision.

## Common Pitfalls

- **Forgetting the fan-out sum.** If a node feeds two consumers, dropping one path loses half the
  gradient — the multivariate chain rule's sum is not optional.
- **Not storing forward values.** The backward pass needs z, h, ŷ; recomputing instead costs the
  dynamic-programming saving.
- **Applying the sigmoid derivative twice.** In the BCE + sigmoid case the ŷ(1 − ŷ) term cancels
  through; keeping it leaves an extra factor.
- **Mixing up the local vs propagated factor.** Each node supplies only ∂(its output)/∂(its input);
  the rest comes from upstream — sign errors here are the classic backprop bug.
- **Forgetting biases.** b and c receive δz and δu directly; a layer trained without them cannot
  shift its boundary.
- **Assuming a layer's gradient is symmetric.** ∇WL = δz x⊤ scales each row by the corresponding
  input, so w11 and w12 receive different updates.

## Connections

- [[computation-graphs]] — the forward/backward machinery this page runs on a real network.
- [[binary-cross-entropy]] — its (ŷ − y) gradient is what simplifies the output layer here.
- [[activation-functions]] — σ′(z) ≤ 0.25 is the local derivative behind the shrinking signal.
- [[stochastic-gradient-descent]] — the mini-batch loop the gradients feed.
- [[gradient-descent-for-neural-networks]] — the update rule w ← w − α∇L.
- [[pytorch-tensors-and-autograd]] — the autograd implementation that reproduces the by-hand numbers.
- [[multilayer-perceptron]] — the architecture being trained.
- [[introduction-to-deep-learning-lecture-4]] — section 4.4, the source of this page.

## Open Questions

- **The OO view closes it, but the backward recursion is described, not coded.** "Each node of the
  computation graph [is] an object node"; the forward pass computes node.value, the backward pass
  node.grad, "recursively … beginning at the loss/output" — the deck gives the idea, not the loop.
- **The vanishing-gradient remark points forward and stops.** σ′(z) ≤ 0.25 means "the signal shrinks
  in each layer (more in lecture 5)" — the consequence for deep nets is promised here and delivered in
  [[introduction-to-deep-learning-lecture-5]], §5.2.
- **No complexity statement is given** for backprop beyond "one fw/bw pass per data point"; the
  saving over numerical differentiation is asserted implicitly.
