---
title: "Mixture Density Networks"
tags: [concept, introduction-to-deep-learning, semester-2, output-functions, probabilistic-modelling]
course: "Introduction to Deep Learning"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[uncertainty-estimation-with-gaussian-outputs]]", "[[softmax-and-categorical-cross-entropy]]"]
---

## One-line Summary

Instead of predicting one number (or one bell curve) per input, a mixture density network predicts the
*weights, locations and widths of several distributions at once*, so the output can say "it is either
this or that".

## Core Intuition

A regression head answers a question with a single number. Add a second output and it answers with a
bell curve, which is enough when the answer is noisy around one value. Neither survives data that is
genuinely ambiguous: given `x`, the target `y` comes from two equally valid branches, and a single
Gaussian has to sit between them — assigning its highest density to a value that never occurs.

The deck's three slides put it in one line: *"We can even model multi-modal distributions"*, *"It is
either this or that!"*, *"Use multiple components"*. A mixture says the conditional distribution is a
*weighted sum* of simple distributions rather than one of them. Everything the network predicts
describes the mixture, not a single number, so the model never has to choose a branch and then be
wrong about it.

The important conceptual shift: the network no longer outputs a prediction. It outputs the
*parameters of a distribution over predictions*. What you report as "the prediction" is a decision
you make afterwards, and there is no single correct way to make it (see the pitfall on the mean).

## Formal Definition / Statement

For `M` components, the deck's model (Laplace components, `b` reconstructed as the scale):

    p_model(y | x, w) = Σ_{m=1..M}  π_m · (1 / (2 g_w^(m)(x))) · exp(− |y − f_w^(m)(x)| / g_w^(m)(x))

with, for every component `m`, three quantities produced by the network:

- `π_m` — the mixture weight, constrained so `Σ_m π_m = 1` and `π_m ≥ 0`. In practice a softmax over
  `M` scores, exactly the mechanism of [[softmax-and-categorical-cross-entropy]] applied to the
  components instead of the classes.
- `f_w^(m)(x)` — the component's *location* (the `μ_m` of an ordinary regression head).
- `g_w^(m)(x) = b_m` — the component's *scale*, strictly positive, so a `softplus`/`exp` output or a
  squaring of a raw output. The deck reuses `g_w` from the uncertainty slide, where it was the single
  scale of one Laplace density.

Model prediction and training loss are then fixed by the same maximum-likelihood argument as every
other output head: minimise `−Σ_i log p_model(y_i | x_i, w)`. Nothing new is added to the optimiser.
Note what the printed formula leaves unsaid: the deck shows Laplace components, but Gaussian
components are the other standard choice (and are what the Kendall & Gal citation on the preceding
slide actually uses). Both are "mixture density networks"; the choice is the same L1-vs-L2 choice as
in [[loss-functions-and-empirical-risk]].

**Parameter count.** `3M` outputs from the last layer (`M` weights + `M` locations + `M` scales), all
sharing one trunk. A plain heteroscedastic regressor is the case `M = 1`, which is why
[[uncertainty-estimation-with-gaussian-outputs]] is the prerequisite and not a separate topic.

## Key Properties

- **A mixture is not a distribution family of its own** — it inherits the tail behaviour of its
  components. Laplace components give heavier tails than Gaussian ones, which is the same trade the
  deck makes when it swaps L2 for L1.
- **The conditional mean is `Σ_m π_m f^(m)`**, and it need not be a plausible value: for well separated
  components it lands in the trough between them (**computed** below: the mean is `0.0`, where the
  density is `0.086`, versus `0.60` and `0.67` at the two modes). Reporting the mean of a mixture is
  the single most common way to throw the model away.
- **The components are interchangeable.** Relabelling component 1 as 2 and 2 as 1 gives the same
  density, so the loss surface has `M!` equivalent minima — "label switching". The individual `π_m`,
  `f^(m)`, `g^(m)` are not identified; only the sum is.
- **Likelihood, not squared error, is the objective.** The loss already contains a log of a sum, so
  there is no closed-form optimum in the parameters; gradient descent is the only option.
- **It trains by mode coverage, not by mode picking.** With enough components the likelihood pushes
  `π_m → 0` on components that explain nothing and grows the scale of the rest; on ambiguous data it
  keeps mass on both branches, which is the whole point.
- **The weights carry the ambiguity, the scales carry the noise.** If the model puts `π = (0.6, 0.4)`
  somewhere, that is a statement about which branch is more likely; the `b_m` say how spread each
  branch is. Confusing the two is a reasoning error, not a numerical one.

## Worked Example

Two Laplace components, one input, chosen to be checkable by hand: `π = (0.6, 0.4)`,
`f = (−1.0, 1.5)`, `b = (0.5, 0.3)`. Every density below is **computed** by
`study/homework/introduction-to-deep-learning/idl-lecture5-numbers.py`, section 3:

| `y` | `p(y)` | `−log p(y)` | reading |
|---|---|---|---|
| −3.00 | 0.0110 | 4.511 | far from both modes |
| −1.00 | 0.6002 | 0.511 | at mode 1 |
| 0.00 | 0.0857 | 2.457 | the trough |
| 0.25 | 0.0596 | 2.820 | the bottom of the trough |
| 1.50 | 0.6707 | 0.399 | at mode 2 |
| 3.00 | 0.0047 | 5.362 | far from both modes |

Three things to read off it. First, the density is bimodal, and no single Gaussian with a comparable
width can be: a Gaussian fitted to the same three residuals would peak in the middle. Second, the
density *minimum* between the modes is at `y ≈ 0.25`, and the mixture mean (`0.0`) sits where the
density is `0.086` — so a model trained with this head, then summarised by its mean, reports a value
the data never produces. Third, the loss ordering is sane: both modes cost `≈ 0.4–0.5`, the trough
costs `2.8`, and `y = 3` costs `5.36`, because the second component's scale `0.3` makes distance from
its mode expensive.

If you must return one number from this model, the defensible choices are the highest-weight mode
`f^(1) = −1` or a sample; the mean is only defensible under squared-error scoring, which is exactly
the assumption the mixture was introduced to drop.

## Common Pitfalls

- **Reporting `Σ π_m f^(m)` as "the prediction".** Averaging two answers to "left or right" gives
  "straight", which is not one of the answers. The exam-style version of this trap: give a bimodal
  mixture and ask for the prediction — the mean is arithmetically right and semantically wrong.
- **Forgetting the constraints.** Unnormalised `π` makes `p(y)` integrate to something other than 1
  (softmax fixes it), and a negative `g_m` makes the density negative or the log undefined
  (softplus/exp/square fixes it). The formula in the deck assumes both constraints hold.
- **Fitting one component to multi-modal data by letting its scale grow.** One wide component gives a
  finite, plausible-looking likelihood and a useless prediction; more components is the answer, not a
  bigger `b`.
- **Assuming `M` is free.** Each component adds three outputs and, with few data points, the extra
  parameters fit noise: `M` is a capacity knob, so it belongs in the same conversation as
  [[polynomial-regression-and-overfitting]] and [[double-descent]].
- **Reading component `m` as "the m-th thing that can happen".** Components are unordered; after
  training, component 1 may be the left branch on one input and the right branch on another. Any
  analysis that tracks a component across inputs is meaningless.
- **Confusing the mixture weight with uncertainty.** `π` is *which* mode; `b_m` is *how wide*. A
  confidently bimodal model has `π ≈ (0.5, 0.5)` and small `b_m` — maximally uncertain in the first
  sense, maximally precise in the second.

## Connections

- [[uncertainty-estimation-with-gaussian-outputs]] — the `M = 1` special case, and where `g_w(x)`
  comes from.
- [[softmax-and-categorical-cross-entropy]] — the normalisation that makes `π` a distribution, and the
  same `−log p_true` loss read over components.
- [[loss-functions-and-empirical-risk]] — why the objective is maximum likelihood and not a hand-picked
  loss.
- [[activation-functions]] — `softplus`/`exp` on the scale outputs is the reason output heads are
  allowed a non-linearity at all.
- [[introduction-to-deep-learning-lecture-5]] — the deck's section 5.1, slides 14–15.
- [[regression-evaluation-metrics]] — what MSE and MAE measure, i.e. exactly what a mixture head is
  replacing.
- [[introduction-to-deep-learning-lecture-4]] — the multilayer architecture the head is bolted onto.

## Open Questions

- The deck draws the mixture with Laplace components only and says "many other variations also
  plausible" without listing them. Whether the exam expects the Gaussian form (with a `1/√(2πσ²)`
  normaliser) or only the displayed Laplace form is **not stated in the ingested material**.
- The printed formula attaches a superscript `(m)` to `π_m` in the text layer; whether the original
  slide wrote `π_m` or `π_m(x)` (a weight *depending on the input*) cannot be recovered from the
  extraction. Both are used in the literature; the deck's implementation is not shown.
- Nothing in the deck says how many components to use, how to initialise them, or what happens when
  two components collapse onto the same mode — the known failure modes (mode collapse, label
  switching) are not discussed.
- No slide states how to turn a mixture into a single reported prediction, which is the first thing a
  practitioner has to decide.
