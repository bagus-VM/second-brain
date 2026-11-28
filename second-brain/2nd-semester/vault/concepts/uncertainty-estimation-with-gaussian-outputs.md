---
title: "Uncertainty Estimation with Gaussian (and Laplace) Outputs"
tags: [concept, introduction-to-deep-learning, semester-2, output-functions, probabilistic-modelling]
course: "Introduction to Deep Learning"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[loss-functions-and-empirical-risk]]", "[[activation-functions]]"]
---

## One-line Summary

Let the network predict the *spread* of its own noise as well as its mean — a second output `g_w(x)`
in place of the fixed `σ` — and the negative log-likelihood then trains mean and spread together,
giving a per-input estimate of how noisy that prediction is.

## Core Intuition

A regression head predicts `μ` and is trained against a Gaussian whose `σ` is a constant you never
tune. But the constant is a lie about the data: for some inputs the target is nearly deterministic,
for others it is hopeless. The deck's move is to stop assuming and start predicting — *"We can also
try and model the second parameter `b` of the Laplace Distribution. Allows for estimating the aleatoric
uncertainty. This is done in addition to the standard loss."*

The keyword is **aleatoric**: uncertainty that lives in the data itself (sensor noise, label noise,
ambiguity), not uncertainty about the weights (**epistemic**), which this head does not model. The
network learns to say "here I am usually right to ±0.1" and "here the labels are all over the place",
and it learns that from the same likelihood it already uses for the mean. There is no second loss, no
second optimiser, no extra label.

Why it works at all is the interesting part: the NLL contains `log(scale) + residual²/(2·scale²)` (or
`log(scale) + |residual|/scale`). Inflating the scale shrinks the residual term but is charged for by
the log term, so the network cannot buy a low loss by claiming to be uncertain about everything. The
two terms fight, and their balance point is `scale = |residual|` — derived below.

## Formal Definition / Statement

**Fixed-scale version (the deck's slide 8–10).** With a Gaussian over `y`:

    p(y | x, w) = 1/√(2πσ²) · exp( − (y − f_w(x))² / (2σ²) )

maximising `Σ_i log p(y_i | x_i, w)` over `w` is the same as minimising `Σ_i (f_w(x_i) − y_i)²` — the
`log(2πσ²)` term and the `1/(2σ²)` factor are constants in `w`, so they drop out of the argmax. That
is how the deck gets *"That is a squared loss (L2-loss)!"*. Swapping the Gaussian for a Laplace,

    p(y | x, w) = 1/(2b) · exp( − |y − f_w(x)| / b )

gives the absolute loss, `Σ_i |f_w(x_i) − y_i|`, because the log of a Laplace is `−log(2b) − |r|/b`
and only the `|r|` term depends on `w`. **Reconstructed** from the text layer: the OCR keeps both
densities but flattens the fractions and the exponents, so every formula above is rebuilt from the
surrounding derivation, not transcribed as printed.

**Learned-scale version (slide 13).** Replace `b` by a second network output `g_w(x) > 0`:

    NLL(w) = Σ_i [ log(2 g_w(x_i)) + |f_w(x_i) − y_i| / g_w(x_i) ]

and minimise it. The Gaussian analogue, one line away and standard, is

    NLL(w) = Σ_i [ ½ log(2π g_w(x_i)²) + (f_w(x_i) − y_i)² / (2 g_w(x_i)²) ]

The deck prints only the Laplace form, and on the following "Example Uncertainty Estimation" slide cites
Kendall & Gal (NIPS 2017), whose heteroscedastic regression loss is the Gaussian one — the two differ
only in `|r|` versus `r²`, i.e. in tail weight.

**Where the optimum sits.** For a single shared scale and residuals `r_i`, differentiating
`N log(2b) + (1/b)Σ|r_i|` gives `N/b − Σ|r_i|/b² = 0`, hence

    b* = (1/N) Σ_i |r_i|      (mean absolute residual)

and for a *per-sample* scale the same computation gives `b_i* = |r_i|` exactly.

## Key Properties

- **Two heads, one trunk.** The last layer emits `2` values per target: `f` (linear output, can be
  negative) and `g` (must be positive: `softplus`, `exp`, or squaring). The positivity requirement is
  the same one [[activation-functions]] discusses for output non-linearities.
- **The loss is still a negative log-likelihood**, so nothing about [[backpropagation]] changes; the
  gradient of `log g` is `1/g`, and the gradient of `|r|/g` with respect to `f` is `−sign(r)/g` — an
  *inverse-scale-weighted* L1 (or L2) gradient. Confident examples (small `g`) get large gradients,
  noisy ones get small ones. That is the mechanism, stated in one line.
- **`g` is a statement about the data, not about the model's knowledge.** Extrapolating far outside
  the training distribution gives a confident `g`; the head has no way to say "I have never seen
  this". Epistemic uncertainty needs ensembles, dropout at test time, or a Bayesian treatment.
- **The scale is trained, so it can be gamed.** Because the network controls both `f` and `g`, a
  degenerate solution exists: drive `f` to interpolate and `g` to the residual. **Computed**: at
  `r = 0.5` the per-sample optimum `b = 0.5` gives NLL `1.0000`, and the NLL at that optimum is
  `log(2|r|) + 1`, which → `−∞` as `r → 0`. Exact interpolation is therefore rewarded without bound —
  the known singularity of per-sample learned variance, and the reason implementations clamp `g`.
- **With one shared `g` the estimate is a global noise level**, not a per-input one; the deck's claim
  ("allows for estimating the aleatoric uncertainty") only becomes per-input once `g` is a function of
  `x`, which is what `g_w(x)` in the formula says.
- **The output is not a confidence interval for the mean.** A `±1.96 g` band covers the *next
  observation*, not the true function value; the two differ by the epistemic part.

## Worked Example

Three residuals from a fixed model, `r = (0.5, −1.5, 2.0)`; minimise the Laplace NLL over a shared
scale `b`. **Computed** (`idl-lecture5-numbers.py`, section 1):

| `b` | NLL |
|---|---|
| 0.4000 | 9.3306 |
| 1.0000 | 6.0794 |
| 1.3333 | 5.9425 |
| 2.0000 | 6.1589 |
| 3.0000 | 6.7086 |

`mean |r| = 1.333333`, and the analytic optimum gives `5.942488`, while a grid search on `b` in steps
of 0.02 lands on `1.34` at `5.942525` — the same minimum up to grid resolution. So the learned scale
is literally "average absolute error", which is the sanity check to run on any heteroscedastic
implementation: **fit a shared scale on a toy problem and it must come out as mean |residual|**.

Now the same numbers for a per-sample scale (**computed**, section 2). For `r = 0.5`:

| `b` | 0.10 | 0.25 | 0.50 | 1.00 | 2.00 |
|---|---|---|---|---|---|
| NLL | 3.3906 | 1.3069 | **1.0000** | 1.1931 | 1.6363 |

The minimum is at `b = |r| = 0.5`, and it is genuinely a minimum, not a boundary — but it is shallow on
the right, which is why a network that overestimates its noise loses little, while `b → 0` is punished
hard by the `log` term. For `r = 2.0` the same table shifts to `b = 2` and the optimum NLL is
`2.3863 = log 4 + 1`. The two optima are `log(2|r|) + 1` in both cases, which confirms the closed form.

Read together with [[mixture-density-networks]]: that page's `M` components each carry their own `b_m`,
so a mixture density network is this idea *times M*, plus the weights `π_m`.

## Common Pitfalls

- **Treating `g` as an accuracy score.** It is a predicted standard deviation (or Laplace scale) for
  the target, learned from the training distribution; a low `g` on a shifted input is confidently
  wrong, not informative.
- **Reporting `g` without saying which family it belongs to.** A Laplace `b` and a Gaussian `σ` are not
  interchangeable: the same `g` implies different tail masses, and `b` is not a standard deviation
  (the Laplace variance is `2b²`).
- **Using `g` where the loss expects `g²`, or vice versa.** The two printed forms differ by squaring
  and by a factor 2; mixing them silently rescales the loss and the effective learning rate.
- **The exact-interpolation singularity.** Per-sample learned scales drive the loss to `−∞` when a
  residual hits exactly 0. Clamp `g` (e.g. `max(g, ε)`) or accept it as a known pathology.
- **Expecting the head to fix a wrong mean.** If the mean head is misspecified (a line fitted to a
  parabola), a larger `g` is all the model can do; the uncertainty is a band around a bad fit, not a
  correction to it.
- **Reading the deck's "in addition to the standard loss" as "the loss is now MSE plus a penalty".**
  It is one likelihood; the "standard loss" is what remains when `g` is held constant.

## Connections

- [[loss-functions-and-empirical-risk]] — the maximum-likelihood argument that produces both the L1 and
  L2 losses, which this page extends by making the scale a parameter.
- [[mixture-density-networks]] — several components, each with its own learned scale, i.e. this page
  with `M > 1`.
- [[activation-functions]] — `softplus`/`exp`/square on the scale output; a non-linear output head is
  the only reason a positive scale can be emitted.
- [[binary-cross-entropy]] — the same likelihood trick in the classification setting: a Bernoulli
  output instead of a Gaussian one.
- [[regression-evaluation-metrics]] — MAE/MSE, which the NLL reduces to at fixed scale.
- [[ensemble-learning]] — the standard escape from the epistemic gap this head leaves open.
- [[introduction-to-deep-learning-lecture-5]] — slides 8–14 of the deck.

## Open Questions

- The deck never separates aleatoric from epistemic uncertainty, though the Kendall & Gal paper it cites
  exists precisely to combine them. Whether the exam asks for the distinction is **not stated in the
  ingested material**.
- No slide says how `g` is parameterised in code (softplus, `exp`, or `g²`), and the size of the
  clamp needed in practice is not given.
- The derivation of `b* = mean |r|` is mine, not the deck's: the slide presents the loss and stops. It
  is the check that makes the formula trustworthy, but it is not printed anywhere.
- Whether targets are normalised before the head (which changes what `g` means by a scale factor) is
  not discussed.
