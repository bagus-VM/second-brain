---
title: "Introduction to Deep Learning — Lecture 5 Overview (Multilayer Feedforward Networks II)"
tags: [topic, introduction-to-deep-learning, semester-2, deep-learning]
course: "Introduction to Deep Learning"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[introduction-to-deep-learning-lecture-4]]", "[[softmax-and-categorical-cross-entropy]]"]
---

## One-line Summary

Lecture 5 is the second half of the multilayer story and it is mostly *plumbing*: how the last layer
turns hidden features into a prediction (Gaussian, Laplace, learned-scale, mixture, sigmoid, softmax),
which hidden non-linearity to use, how to initialise and scale the data, which optimiser to run, and
how to stop a model from memorising — the material that decides whether a network trains at all.

## Core Map

```
Lecture 5 — Multilayer Feedforward Networks II
(Geiger, Tübingen DL: L04 Deep Neural Networks II, L05 Regularization, L06 Optimization)
│
├── 5.1 Output layers and loss functions (slides 4–29)
│   ├── output layer = last layer; loss compares ŷ to y; choice depends on the task
│   ├── loss by maximum likelihood: argmax Π p(yᵢ|xᵢ,w) = argmax Σ log p(...)
│   │   ⇒ "removes the burden of manually designing the cost function"
│   │   but "not all (useful, popular) loss functions can be derived" from it
│   ├── output function: linear for μ ∈ ℝ; squashing (ReLU, softplus) for b ∈ ℝ⁺
│   ├── Gaussian → L2   (thin tails, penalises outliers strongly)
│   ├── Laplace → L1    (fatter tails)
│   ├── + second output g_w(x) = learned scale → aleatoric uncertainty
│   ├── BCE recap (sigmoid, 2 classes) → CE for C classes, one-hot y
│   ├── softmax, log-softmax, soft-arg-max, shift invariance, temperature
│   ├── C = 2: 1 output + sigmoid + BCE, or 2 outputs + softmax + CE
│   └── M components with weights π, locations f, scales g → mixture density net
│        -> [[uncertainty-estimation-with-gaussian-outputs]] -> [[mixture-density-networks]]
│
├── 5.2 Activation functions (slides 31–40)
│   ├── sigmoid: (0,1), saturates ⇒ vanishing gradient; not zero-centred; costly
│   ├── tanh: (−1,1), zero-centred, still vanishing; kept for RNNs
│   ├── problem 1: g′(x) ≈ 0 for |x| > 10 ⇒ no learning
│   ├── problem 2: all-positive output ⇒ all local gradients same sign ⇒ zig-zag
│   ├── ReLU, Leaky ReLU, PReLU, ELU; dead-ReLU vs arbitrary 0.01 slope
│   └── rules of thumb: ReLU by default, tanh over sigmoid, trial and error
│       -> [[activation-functions]] (lecture 3's page; this deck answers its open questions)
│
├── 5.3 Preprocessing and initialisation (slides 42–50)
│   ├── zero-centre (x − μ), normalise (÷ σ), decorrelate, whiten
│   ├── constant init ⇒ identical updates ⇒ no learning (any constant, not just 0)
│   ├── σ = 0.01 ⇒ activations → 0 ⇒ gradients → 0
│   ├── σ = 0.2  ⇒ saturation ⇒ local gradients 0
│   └── Xavier σ² = 1/D_in; He σ² = 2/D_in (ReLU halves the variance)
│
├── 5.4 Optimisation algorithms (slides 52–62)
│   ├── SGD: lr too small / 1.01 / 0.99 — three failure pictures
│   ├── one lr for all dimensions is the core problem
│   ├── momentum (β₁ = 0.9), Nesterov look-ahead, RMSProp (β₂), Adam
│   └── Adam is the default; Schmidt et al. 2021: nothing clearly beats it
│
├── 5.5–5.7 Capacity and regularisation (slides 64–92)
│   ├── underfit / overfit / bias-variance / double descent (not understood)
│   ├── L2 penalty ⇒ weight decay (1 − ηα); L1 ⇒ sparsity
│   ├── early stopping, ensembles, dropout (+ inverted scaling), augmentation
│   └── -> [[regularization-for-deep-networks]]
│
└── 5.8–5.9 Monitoring and normalisation (slides 95–101)
    ├── four learning-curve diagnoses: good fit, not converged, overfit, noisy validation
    └── batch norm: standardise per mini-batch, rescale with γ, β; population stats at test time
```

## Key Concepts at a Glance

| Page | Core idea |
|------|-----------|
| [[softmax-and-categorical-cross-entropy]] | C scores → categorical distribution → `−log p_true`; the classification half of §5.1 |
| [[uncertainty-estimation-with-gaussian-outputs]] | predicting the scale as well as the mean turns the NLL into a noise estimate |
| [[mixture-density-networks]] | several components with weights `π` so the output can be multi-modal |
| [[activation-functions]] | the lecture-3 page; §5.2 here supplies the tanh formula, both sigmoid problems, ReLU family, rules of thumb |
| [[regularization-for-deep-networks]] | L1/L2, early stopping, dropout, augmentation, ensembles — §5.5–5.7 |
| [[loss-functions-and-empirical-risk]] | the maximum-likelihood framing every output head in §5.1 uses |
| [[binary-cross-entropy]] | the two-class case the deck recaps before generalising |
| [[stochastic-gradient-descent]] | the base optimiser §5.4 patches |
| [[feature-normalization]] | zero-centring and normalisation, §5.3 |
| [[double-descent]] | the phenomenon that breaks the bias-variance story §5.5 tells |
| [[ensemble-learning]] | the classical form of §5.7's model averaging |
| [[polynomial-regression-and-overfitting]] | the capacity picture §5.5 draws |

## Lecture Structure

1. **5.1 Output layer and loss.** The layer that produces the prediction, and the loss that compares it
   to the target. The deck's spine is maximum likelihood: pick the conditional distribution, maximise
   `Σ_i log p_model(y_i | x_i, w)`, and the loss falls out. A Gaussian gives L2, a Laplace gives L1, and
   the *shape* of the distribution is the design decision ("thin tails … penalizes outliers strongly"
   versus "fatter tails"). Then classification: one sigmoid for two classes with BCE, `C` scores with
   softmax and CE, and the softmax machinery — log-softmax, shift invariance, temperature, soft-arg-max
   — which is already written up on [[softmax-and-categorical-cross-entropy]] and is not repeated here.
   The section ends with two generalisations: a learned scale `g_w(x)` (uncertainty) and `M` weighted
   components (mixture density).
2. **5.2 Activation functions.** The hidden-layer non-linearity `g` in `h_i = g(A_i h_{i−1} + b_i)`,
   applied element-wise, required to be non-linear, allowed to be non-differentiable at isolated points.
   The deck's argument is a sequence of rejections: the sigmoid saturates (gradient dies) and is not
   zero-centred (gradients all share a sign, so updates zig-zag); tanh fixes the centring and not the
   saturation; ReLU fixes saturation and costs dead units; Leaky ReLU/PReLU/ELU trade the dead-unit
   problem for an arbitrary slope or extra parameters.
3. **5.3 Preprocessing and initialisation.** Zero-centre and normalise the inputs (optionally
   decorrelate and whiten); then initialise the weights. The three-picture argument is the useful part:
   constant initialisation makes every unit in a layer identical, `σ = 0.01` shrinks activations to
   zero, `σ = 0.2` saturates them — so the variance has to be chosen per layer, `1/D_in` for zero-centred
   activations and `2/D_in` for ReLU.
4. **5.4 Optimisation.** SGD with mini-batches, and the three learning-rate pathologies. Momentum as a
   moving average of gradients, Nesterov as "compute the gradient where the momentum would take you",
   RMSProp as per-dimension rescaling, Adam as both. The honest ending: *"ADAM remains a strong
   contender"* and no optimiser dominates.
5. **5.5–5.7 Capacity and regularisation.** Overfitting as a capacity problem, the bias-variance
   decomposition, then double descent as the deep-learning exception. The techniques: parameter
   penalties (L2 = weight decay, L1 = sparsity), early stopping, ensembles, dropout, data augmentation.
6. **5.8–5.9 Monitoring and normalisation.** Four learning-curve diagnoses, then batch normalisation as
   a per-batch standardisation with learnable `γ, β`.

## §5.2 against [[activation-functions]]

The lecture-3 page ends with four open questions that this deck answers, so read them together:

- **tanh "shown but never given a formula"** — now given: `tanh(x) = sinh(x)/cosh(x) = (e^x − e^{−x})/(e^x + e^{−x})`,
  range `[−1, 1]`, zero-centred and symmetric, *"today mostly used in specific types of networks
  (Recurrent Neural Networks)"*.
- **"ReLU, Leaky ReLU and GELU are named and plotted without formulas"** — ReLU `g(x) = max(0, x)`,
  Leaky ReLU `g(x) = max(0.01x, x)`, PReLU `g(x) = max(αx, x)` with learned `α`, ELU
  `g(x) = x if x > 0 else α(exp(x) − 1)`. GELU is dropped from this deck entirely — it does not appear.
- **"No guidance on choosing an activation"** — now there is a rules-of-thumb slide: *"Use ReLU by
  default"*, *"Try Leaky ReLU, ELU, … for potential additional gain"*, *"Prefer Tanh over sigmoid"*,
  and the caveat that *"best activations most of the time found by trial-and-error"*.
- **The vanishing-gradient remark** from lecture 4's summary is now quantified twice: the derivative
  chain `∂L/∂x ≈ 0` when `x` is saturated (**computed**: `σ′(10) = 4.54 × 10⁻⁵`, `tanh′(10) = 8.2 × 10⁻⁹`),
  and the sign argument for the second sigmoid problem.

What the lecture-3 page has that this one does not: the derivation `σ′ = σ(1 − σ)` and the
decision-boundary argument. What this deck adds: the two *failure modes named as problems*, the
post-2010 family, and the selection heuristic. For the exam, §5.2 is the version to memorise — it is
the one with the "two problems of the sigmoid" framing that questions are written against.

## Exam-Relevant Points

1. **Loss from likelihood is a derivation, not a definition.** "Assume a Gaussian, maximise the
   log-likelihood, and the constants drop out of the argmax" is the chain to reproduce; the deck does it
   twice (Gaussian → L2 on slide 10, Laplace → L1 on slide 12). A question phrased "show that the
   Gaussian assumption gives squared error" wants exactly those four lines.
2. **Two sigmoid problems, named.** (i) saturation kills the gradient — no learning for `x < −10` or
   `x > 10`; (ii) the output is always positive, so all local gradients in later layers share a sign and
   the update can only move along one diagonal — *"restricts gradient updates and leads to inefficient
   optimization"*, partially rescued by more frequent mini-batch updates.
3. **The initialisation variance argument.** Constant → symmetry never breaks. Too small → activations
   and gradients → 0. Too large → saturation. Xavier `σ² = 1/D_in`, He `σ² = 2/D_in`, with the reason
   for the factor two (ReLU only keeps the positive half, so the variance halves and must be doubled).
4. **The optimiser formulas.** `m_{t+1} = β₁ m_t − η∇L`, `w_{t+1} = w_t + m_{t+1}`; Nesterov's
   look-ahead `w̃_{t+1} = w_t + β₁ m_t` with the gradient evaluated there; RMSProp's division by
   `√(moving average of squared gradients)`; Adam as the combination, `β₁ = 0.9`, `β₂ = 0.999`.
5. **L2 is weight decay.** The update algebra `w ← (1 − ηα)w − η∇L` is one line and is a standard
   question; the same line is why `α` cannot be tuned independently of `η`.
6. **L1 vs L2 on equal predictions** — the `(0, 0.75, 0)` versus `(0.25, 0.5, 0.25)` example with
   `‖w‖₂² = 0.5625` vs `0.375` and `‖w‖₁ = 0.75` vs `1.0` (**computed**). The full table is on
   [[regularization-for-deep-networks]].
7. **Batch normalisation, exactly as printed.** `x̂ = (x − μ_B)/√(σ_B² + ε)` per mini-batch and per
   hidden unit, then `y = γx̂ + β` with learned `γ, β`; population statistics at test time; the `ε` is
   there to keep the square root away from zero.
8. **Learning-curve diagnosis.** Train and validation both falling → good fit; both still falling at the
   end → not converged; train falling while validation rises → overfitting, regularise; validation
   curve noisy → validation set too small.
9. **The output head decides what the loss can express**: a ReLU6 output can never predict a negative
   target, which is exactly the design-error question on Test 1 (see
   [[introduction-to-deep-learning-test-1]]).

## Where the text layer destroyed the mathematics

The PDF's displayed formulas extract as soup. Everything below is **reconstructed** from the surviving
tokens and the surrounding derivation, and marked as such wherever it appears on a concept page:

- **Slide 10 (Gaussian → L2):** the extraction keeps `1/√(2πσ²)` and `exp(−(y−f)²/2σ²)` but flattens
  the fraction; the intermediate `−Σ log(2πσ²)/2 − Σ(f−y)²/(2σ²)` loses its `1/2` grouping, and the
  next line drops the `1/(2σ²)` factor — legitimate inside an `argmax` in `w`, but the printed line no
  longer *equals* the previous one as a function.
- **Slide 12 (Laplace → L1):** same pattern; `1/b` in front of `|f − y|` is separated from the sum.
- **Slide 13 (uncertainty):** the label `b → g_w(x)` is split across two lines by the underbrace
  annotations ("Function for uncertainty" / "Function for prediction"), so the extraction puts `g` and
  `𝒙` in the wrong sub- and superscript positions.
- **Slide 15 (mixture density):** the `(m)` superscripts are detached from `π`, `f` and `g`
  (`𝜋𝑚 (𝑚)` in the extraction), so *which* symbol is indexed by the component cannot be read from the
  text — only from the structure of the formula.
- **Slide 33 (tanh):** `(e^x − e^{−x})/(e^x + e^{−x})` extracts as `𝑒𝑒𝑥 −𝑒 +𝑒−𝑥`, i.e. unreadable;
  restored from `sinh/cosh`.
- **Slide 35 (second sigmoid problem):** the chain `∂L/∂a_i = ∂L/∂g · ∂g/∂x · x_i` extracts with a
  duplicated `∂L/∂g` fragment and the `x_i` missing; the argument (all factors positive ⇒ all gradients
  share a sign) survives in the prose.
- **Slide 46 (small-initialisation gradient):** prints `∂L/∂a_i = ∂L/∂g · ∂g/∂x · x_i = 0` with the
  `x_i` dropped in the extraction, making it look like the derivative of a constant.
- **Slide 100 (batch norm):** `x̂_i^{(k)}` and `√((σ_B^{(k)})² + ε)` arrive as interleaved fragments;
  the reconstruction above is the only reading that makes the dimensions work.

Numbers that survived and are worth trusting because they are text: the MNIST error table on slide 88,
the softmax table on slide 27, the weight-penalty comparison on slide 78 (all four values reproduce —
see [[regularization-for-deep-networks]] and [[softmax-and-categorical-cross-entropy]]).

## Connections

- [[introduction-to-deep-learning-lecture-4]] — part one: the XOR argument, the architecture, the
  expressivity theorem, and backpropagation. This deck is the sequel it promised ("more in lecture 5").
- [[softmax-and-categorical-cross-entropy]] — §5.1's classification half, already written before this
  deck was ingested; this page only points at it.
- [[uncertainty-estimation-with-gaussian-outputs]] and [[mixture-density-networks]] — the two output
  heads that have no other home in the vault.
- [[regularization-for-deep-networks]] — §5.5–5.7 in full.
- [[activation-functions]] — the page this deck's §5.2 extends, with the four open questions it closes.
- [[feature-normalization]], [[double-descent]], [[ensemble-learning]] — the lecture-2 concepts the
  regularisation half reuses.
- [[stochastic-gradient-descent]], [[neural-network-training-loop]] — the optimiser and the loop §5.4
  and Test 1's question 5 are about.
- [[pytorch-tensors-and-autograd]] — where `optimizer.zero_grad()` lives, i.e. exercise 2's material
  that Test 1 examines.
- [[deep-learning-course-roadmap]] — the 15-week schedule this lecture sits in.

## Open Questions

- **The deck has no summary slide.** Lecture 4 ended with one; this deck ends on a batch-norm results
  plot (slide 101) with no recap, and §5.9 is two slides total — one idea, one results figure. Whether
  batch norm is examinable beyond the formula is **not stated in the ingested material**.
- **Slide 93 ("Network Computations as Matrix Operations") sits inside §5.7** with no connection to
  regularisation and no formula. It looks like a leftover from another deck; whether it is examinable
  is unclear.
- **"Not all (useful, popular) loss functions can be derived from the maximum likelihood principle"
  (slide 6) names no example.** Which losses the course considers non-likelihood ones is not stated.
- **Adam is called "current state of the art" and then the quoted benchmark says no optimiser
  dominates.** Both are on adjacent slides; the deck does not reconcile them.
- The activation-function slide says the functions *"must be non-linear"* and that some are *"not
  differentiable everywhere (but still ok for training)"* — no statement of what "ok" means formally
  (subgradients), which matters if a question asks why ReLU still trains.
- **GELU, named in lecture 3, never reappears** here; the vault's [[activation-functions]] page lists it,
  this deck does not, and nothing says which list the exam uses.
- The uncertainty slide cites Kendall & Gal (2017) for a *Gaussian* heteroscedastic loss while printing
  the *Laplace* version — see the open question on
  [[uncertainty-estimation-with-gaussian-outputs]].
