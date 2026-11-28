---
title: "Softmax and Categorical Cross-Entropy"
tags: [concept, introduction-to-deep-learning, semester-2, output-functions, loss-functions]
course: "Introduction to Deep Learning"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[logistic-regression]]", "[[binary-cross-entropy]]"]
---

## One-line Summary

For more than two classes the network emits one score per class, softmax turns those scores into a
categorical distribution, and cross-entropy is the negative log-probability the model assigned to
the true class.

## Core Intuition

The slide's framing is the whole idea: a hidden layer to two output units is a binary decision, but
five classes need five numbers, and those five numbers must sum to one and stay non-negative. An
element-wise sigmoid gives you the first property and not the second, so it cannot be the output
non-linearity for a multi-class problem.

Softmax is the repaired version. It exponentiates every score (making all of them positive) and
divides by their sum (making them add up to one). It keeps the *ranking* of the scores and turns
the *differences* between them into probability mass, which is why a shift of the whole score vector
changes nothing.

The name is wrong, and the deck says so: softmax is a differentiable argmax in one-hot
representation, closer to a "soft arg-max" than to a maximum. It does not pick the winner, it
distributes belief over the candidates.

## Formal Definition / Statement

**Softmax.** With score vector `s = (s_1, …, s_C)` produced by the last affine layer:

    softmax(s)_c = exp(s_c) / Σ_k exp(s_k)

**Validity.** Each entry lies in (0, 1) and the entries sum to exactly 1, so the output is a valid
categorical distribution — both requirements the sigmoid-only output fails.

**Categorical cross-entropy.** With a one-hot target `y` (all zeros except `y_c = 1` for the true
class) and `p = softmax(s)`:

    CE = − Σ_c y_c log p_c = − log p_c*   (c* = true class)

It is the negative log-likelihood of the categorical model, `−log ∏_c p_c^{y_c}`, i.e. the same
maximum-likelihood derivation that produced binary cross-entropy, generalised from a Bernoulli to a
Categorical distribution.

**Log-softmax.** Because `p_c = exp(s_c) / Σ_k exp(s_k)`, the log cancels the exponential:

    log p_c = s_c − log Σ_k exp(s_k)

which is the form every numerical implementation uses.

## Key Properties

- **Shift invariance:** `softmax(s) = softmax(s + c)` for any scalar `c`, so the numerically stable
  form is `softmax(s − max_k s_k)`; large scores no longer overflow.
- **Softmax of two classes is the logistic sigmoid.** Fixing `s_2 = 0` gives
  `(σ(s_1), 1 − σ(s_1))`, which is why BCE for two classes and CE for `C = 2` are the same loss.
- **Overparameterised by one degree of freedom:** a Categorical distribution has `C − 1` free
  parameters, so C scores carry one redundant degree of freedom. The deck notes that the
  overparameterised version is what is used in practice, because it is simpler to implement.
- **Cross-entropy reads through the log-softmax.** `−log p_c = log Σ_k exp(s_k) − s_c`, and
  `log Σ_k exp(s_k) ≈ max_k s_k` because the largest score dominates. The first term pushes the
  correct score up, the second pushes all scores down, and the pair cancels when the correct class
  already has the maximum — so a correctly classified example contributes little.
- **Temperature** rescales the scores before the exponential: `s_c / T` with `T > 1` flattens the
  distribution and `T < 1` sharpens it. This is the same knob LLM sampling exposes as
  "randomness".
- **Gradient.** With softmax + cross-entropy the gradient with respect to the scores is
  `p − y` (standard result; not printed in this deck, but the reason the pair is used together).

## Worked Example

The deck's four-sample table, with softmax and CE recomputed here from the scores rather than
transcribed (`C = 4`, so a uniform prediction costs `ln 4 = 1.386`):

| Target | Scores | softmax(scores) | CE (computed) | Slide |
|---|---|---|---|---|
| (1,0,0,0) | (3, 1, −1, −1) | (0.853, 0.116, 0.016, 0.016) | 0.159 | 0.16 |
| (0,1,0,0) | (3, 3, 1, 0) | (0.458, 0.458, 0.062, 0.023) | 0.782 | 0.78 |
| (0,0,1,0) | (1, 1, 1, 1) | (0.25, 0.25, 0.25, 0.25) | 1.386 | 1.39 |
| (0,0,0,1) | (3, 2, 3, −1) | (0.419, 0.154, 0.419, 0.008) | 4.870 | 4.87 |

Sample 4 dominates the batch: the true class has the *lowest* score, so the loss is large while
the other three examples are nearly solved. That is the behaviour BCE has on confidently wrong
predictions, carried over to C classes.

**A printed intermediate that does not reproduce.** The log-softmax slide uses scores
`(2.5, 1, 4, 0)` and prints `log Σ_k exp(s_k) = 4.06`. Computed, that sum is `70.498` and its log is
`4.256`, giving `log p_2 = 1 − 4.256 = −3.256` rather than the slide's `≈ −3`. Every later number on
the slide follows arithmetically from 4.06, so the error is in that one intermediate value, not in
the method; the qualitative point (the log-sum-exp term sits just above the maximum score, 4) is
unaffected.

## Common Pitfalls

- **Applying softmax per neuron.** A sigmoid on each output lets the C outputs sum to anything;
  the "distribution" then cannot be read as probabilities. Sigmoid per class is a multi-label
  design, softmax is a single-label one.
- **Reading raw scores as probabilities.** They are logits — unbounded and negative-friendly. Only
  after softmax (or exponentiation and normalisation) do they carry probability meaning, and even
  then they are not calibrated.
- **Computing `exp(s)` directly.** Without subtracting `max_k s_k`, scores in the tens overflow to
  `inf` and the division yields `NaN`; this is why `log_softmax` exists as a separate function in
  every framework.
- **Using squared error on probabilities for classification.** It is what the softmax+CE pair
  replaces; the log is what makes a confidently wrong output expensive.
- **Assuming the loss is zero when the argmax is right.** With scores (3, 2, 3, −1) the argmax is
  ambiguous between classes 1 and 3 — the CE stays high because the model split its belief.

## Connections

- [[logistic-regression]] — the two-class case, which softmax generalises exactly.
- [[binary-cross-entropy]] — the same maximum-likelihood derivation for a Bernoulli output.
- [[activation-functions]] — softmax as an output non-linearity, contrasted with the hidden-layer
  choices (ReLU, tanh, sigmoid).
- [[loss-functions-and-empirical-risk]] — where CE sits among the losses the course uses.
- [[introduction-to-deep-learning-lecture-5]] — the deck (Multilayer Feedforward Networks II) this
  page summarises; it also covers output layers for regression, uncertainty and mixture-density
  heads.
- [[naive-bayes-text-classification]] — a classifier that produces class posteriors without any of
  this machinery, useful as a contrast for what "probability output" can mean.

## Open Questions

- The deck motivates softmax but does not derive the gradient `p − y`; if the exercise sheet asks
  for it, the derivation has to come from the chain rule on `log Σ exp` by hand.
- Temperature is presented as a knob with no statement of where `T` is fitted (calibration was
  only mentioned qualitatively), and the deck does not say whether the course expects temperature
  scaling on the final project.
- The slide's 4.06 intermediate is unreconciled: either the printed scores or the printed sum is
  wrong, and no erratum is in `raw/`.
