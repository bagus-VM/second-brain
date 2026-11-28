---
title: "Regularization for Deep Networks"
tags: [concept, introduction-to-deep-learning, semester-2, training, generalization]
course: "Introduction to Deep Learning"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[polynomial-regression-and-overfitting]]", "[[loss-functions-and-empirical-risk]]"]
---

## One-line Summary

Everything that trades a little training-set accuracy for a lower generalisation error: penalty terms
on the weights, early stopping, model averaging, dropout, and data augmentation, all pulling a
high-capacity model away from the training data it can memorise.

## Core Intuition

The deck opens with the mechanism and then the symptom: *"The more parameters we have, the more
precisely we can fit the training data … too much precision might be bad for generalization"*, and
*"With too many parameters, we can learn the training data by heart."* A model with enough capacity
fits the noise, not just the signal, and noise fitted on Monday is error on Tuesday.

Two regimes are drawn side by side: **underfitting** (capacity too low, training error itself is bad)
and **overfitting** (training error small, test error large). Regularisation is defined as the
operation of moving from the third regime to the middle one — *"Take model from third regime (right) to
second regime (middle)"* — which is why the lecture is about *capacity control*, not about any single
technique.

The idealised picture behind it is the bias-variance decomposition: total error is bias² (wrong model
class) plus variance (parameters not pinned down by the data) plus irreducible noise. Regularisation
deliberately increases bias to cut variance. The deck is careful to add that this picture does **not**
hold for heavily overparameterised networks, where test error can fall again with size (double descent,
[[double-descent]]) — *"Not fully understood yet"*.

## Formal Definition / Statement

**Parameter norm penalty.** With loss `L(X, w)` and penalty `R`:

    L̃(X, w) = L(X, w) + α R(w),        α ≥ 0

`R` quantifies parameter size, `α` sets the strength, and `R` is *"typically applied only to the weights
(not the bias) of the affine layers"*.

- **L2:** `R(w) = ½‖w‖₂²`, giving `L̃ = L + (α/2) wᵀw`.
- **L1:** `R(w) = ‖w‖₁ = Σ_j |w_j|`.

**Why L2 is called weight decay.** For one step of gradient descent on `L̃`:

    w_{t+1} = w_t − η(∇L(w_t) + α w_t) = (1 − ηα) w_t − η∇L(w_t)

so every weight is multiplied by `(1 − ηα)` before the ordinary update. **Computed**: `η = 0.1,
α = 0.01 → 0.9990`; `η = 0.1, α = 0.1 → 0.9900`; `η = 0.5, α = 0.1 → 0.9500`. The decay per step is the
product `ηα`, which is why the same `α` means a different amount of regularisation at a different
learning rate.

**The other techniques, as the deck states them.**

- *Early stopping*: train, monitor validation loss, *"return parameters with lowest validation error"*.
  Training time becomes a hyperparameter, and one run tests all of its values.
- *Ensembles*: train several models, average at inference; *"works best if models are maximally
  uncorrelated"*, and costs `k` forward passes.
- *Dropout*: during training, zero each neuron with probability `p` (e.g. 0.5), re-drawn every
  iteration; at test time use the full network and *"scale the activations by the keep probability"* —
  or, as PyTorch does, scale by `1/(1−p)` during training ("inverted dropout") and leave inference
  untouched.
- *Data augmentation*: synthesise new training examples from existing ones; *"New data must preserve
  semantics."*

## Key Properties

- **L1 zeroes, L2 shrinks.** The L1 penalty's gradient is `sign(w)`, constant, so small weights are
  pushed all the way to zero; L2's gradient `αw` vanishes with the weight, so weights become small but
  rarely exactly zero. Hence L1 as feature selection, L2 as shrinkage. The deck's picture: L2 *"will
  take all information into account"*, L1 *"will focus all the attention to a few key features"*.
- **Equal loss, unequal penalty.** Two weight vectors that make identical predictions are ranked
  differently by the penalty — the worked example below is the whole argument.
- **Dropout is an ensemble in disguise** — *"creates ensemble 'on the fly' from a single network with
  shared parameters"* — which is why it needs only one forward pass at inference, and why it
  *"prevents co-adaptation of features"*: a unit cannot rely on another unit being present.
- **Dropout costs capacity at train time**, so it usually needs a larger model and longer training;
  the deck lists the trade explicitly.
- **Early stopping is nearly free** and is the *"most commonly used form of regularization in deep
  learning"*; its only cost is a periodic validation pass.
- **Augmentation must preserve the label.** The deck's warning is the useful part: if the task is
  predicting the camera lens, blurring the image as augmentation destroys the thing being predicted.
- **These compose.** The dropout paper's MNIST table, reproduced in the deck, ranks L2 at 1.62 % error,
  L2 + L1 at 1.60 %, L2 + KL-sparsity at 1.55 %, max-norm at 1.35 %, dropout + L2 at 1.25 % and
  dropout + max-norm at 1.05 %. Those numbers are the cited authors' experiment, not recomputed here;
  the ordering is the only thing the slide claims.

## Worked Example

Three features, `x = (1, 2, 1)ᵀ`, and two weight vectors that give the same score `wᵀx = 1.5`:
`w1 = (0, 0.75, 0)` ignores two features, `w2 = (0.25, 0.5, 0.25)` uses all three. **Computed**
(`idl-lecture5-numbers.py`, section 4):

| weight vector | `wᵀx` | `‖w‖₂²` | `‖w‖₁` |
|---|---|---|---|
| `w1 = (0, 0.75, 0)` | 1.5000 | 0.5625 | 0.7500 |
| `w2 = (0.25, 0.5, 0.25)` | 1.5000 | **0.3750** | **1.0000** |

L2 prefers `w2` (0.375 < 0.5625), L1 prefers `w1` (0.75 < 1.0). Same predictions, opposite conclusions,
because the penalties measure different geometry: L2 spreads mass (splitting `0.75` into three parts
costs less in squares), L1 concentrates it (`0.75` in one coordinate is as cheap as it gets). That one
table is the entire L1-vs-L2 exam question.

**The instability argument, in numbers.** Two units with weights `(1, 1)` and `(−5, 7)` both compute
`2` when `x1 = x2`, the deck's "nearly identical features" case. Perturb to `x1 = 1.01, x2 = 1` and the
first gives `2.01` while the second gives `1.95` — the same 0.01 change in input moves the output by
0.05 instead of 0.01, five times as far, from a network with the same loss. The large-but-cancelling
weights generalise worse, and the penalty is what pushes training towards the small ones.

## Common Pitfalls

- **Penalising the biases.** `R` is applied to weights only; shrinking a bias shifts every activation
  and buys nothing.
- **Setting `α` independently of `η`.** The effective decay per step is `ηα`; doubling the learning
  rate doubles the weight decay for free.
- **Reading `α` as an absolute strength.** It is relative to the loss magnitude, so it must be re-tuned
  when the loss is rescaled (e.g. from sum to mean over the batch).
- **Forgetting the inference-mode switch for dropout.** Leaving dropout active at test time adds noise
  to predictions and makes them non-reproducible; forgetting the scaling changes their magnitude.
- **Augmenting in a way that changes the label** — blur for lens prediction, horizontal flip for
  distinguishing "left" from "right", word shuffle for sentiment.
- **Believing more regularisation is always safer.** Past a point it is underfitting: the same knob
  that fixes a validation curve rising at epoch 30 destroys it at epoch 5.
- **Using a penalty as a substitute for more data.** The deck's own framing is that more data is the
  cleaner fix, and that augmentation is "fake" data standing in for it.

## Connections

- [[polynomial-regression-and-overfitting]] — the capacity curve, the concrete failure the penalties act on.
- [[double-descent]] — where the bias-variance trade-off that motivates all of this breaks down.
- [[ensemble-learning]] — the classical version of the deck's "average several models" idea.
- [[feature-normalization]] — preprocessing, the other half of the same "make optimisation well-behaved"
  argument in the same lecture.
- [[loss-functions-and-empirical-risk]] — the loss the penalty is added to, and why `α` is a
  regularisation hyperparameter rather than a parameter.
- [[stochastic-gradient-descent]] — the update rule that turns L2 into weight decay.
- [[introduction-to-deep-learning-lecture-5]] — sections 5.5–5.7 of the deck.
- [[softmax-and-categorical-cross-entropy]] — the classification loss these penalties are usually
  combined with.

## Open Questions

- The deck gives no rule for choosing `α` for L1/L2, and no comparison of the two on a real task; the
  only evidence offered is the dropout paper's MNIST table, which mixes penalty and other techniques.
- **Dropout's scaling convention is stated twice, in two different ways** (scale at test time versus
  inverted dropout at train time), with no statement about which the course expects. They are
  mathematically equivalent only if applied consistently.
- Boosted ensembles are mentioned as *"not popular in Deep Learning"* without a reason; bagging is
  described but not compared quantitatively.
- No slide discusses early-stopping patience or how to break ties on the validation curve, and nothing
  says whether the model should be restored from the best epoch or from the last.
- The double-descent slide states the phenomenon and admits it is not understood, but does not say how
  it changes the regularisation advice — whether to regularise less when overparameterised is **not
  stated in the ingested material**.
