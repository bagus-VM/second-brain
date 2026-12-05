---
title: "Introduction to Deep Learning — Exercise 7: Activation Functions and Initialization"
tags: [topic, deep-learning, semester-2, exercise, activation-functions, initialization]
course: "Introduction to Deep Learning"
source_count: 5
status: current
last_updated: 2026-12-05
prerequisites: ["[[weight-initialization]]", "[[activation-functions]]", "[[backpropagation]]", "[[introduction-to-deep-learning-lecture-5]]"]
---

## One-line Summary

A pen-and-paper derivation of why deep networks need their activation and initialization variance
chosen together, backed by a notebook that watches a 20-layer sigmoid network collapse to random
chance while ReLU and ELU train.

## Core Map

```text
Exercise 7 (ungraded practice)
├── PnP board: why non-linearity, sigmoid's sign issue and the zig-zag path,
│   activation zoo, the general Var(w) = 1/D_in proof, Xavier vs He
├── PnP: backward variance for ReLU
│   ├── ∂z/∂h = Wᵀ
│   ├── E[∂L/∂h^(l−1)] = 0 (zero-mean independent factors)
│   ├── E[(∂L/∂z_i)^2] = ½·Var(∂L/∂h_i)  (ReLU derivative is 0/1)
│   └── Var(∂L/∂h^(l−1)) = D_l·Var(W)·½·Var(∂L/∂h^l)
│       ⇒ backward Var(W) = 2/D_l; forward Var(W) = 2/D_(l−1)
│       ⇒ compromise 4/(D_(l−1)+D_l)
├── Homework: tanh initialization
│   ├── tanh(z) ≈ z near 0 ⇒ forward Var(W) = 1/D_(l−1)
│   ├── tanh' ≈ 1 ⇒ backward Var(W) = 1/D_l
│   └── Glorot/Xavier compromise 2/(D_(l−1)+D_l)
├── Softmax shift invariance
│   └── softmax(x+c) = softmax(x): e^c cancels
├── Activation gradients
│   ├── σ'(x) = σ(1−σ), max 0.25 at x = 0
│   ├── derivative > 1 → exploding gradients
│   └── good property: derivative near 1; keep sigmoid inputs near 0
└── Notebook (source-reported, not re-run)
    ├── depth table: 10×4 >0.8, 10×8 0.57, 10×10 0.47, 10×20 0.10
    ├── 20-layer sigmoid: test accuracy 0.10 in all 5 epochs
    ├── dead-neuron counts for fresh ReLU, trained ReLU, trained ELU
    └── default nn.Linear: U(-sqrt(k), sqrt(k)), k=1/in_features
```

## Key Concepts at a Glance

| Page | What the sheet exercises |
|---|---|
| [[weight-initialization]] | The full forward/backward variance derivation and the Glorot/He rules. |
| [[vanishing-and-exploding-gradients]] | Why repeated Jacobian products destroy deep sigmoid networks. |
| [[activation-functions]] | Sigmoid, tanh, ReLU and ELU, including ReLU's dead-unit failure mode. |
| [[backpropagation]] | The chain rule and transpose Jacobian behind every variance recurrence. |
| [[softmax-and-categorical-cross-entropy]] | The shift-invariance proof and the max-subtraction trick. |
| [[neural-network-training-loop]] | Where initialization and activation choice sit in the training pipeline. |

## Exercise Structure

The PnP part derives the backward rule for ReLU. `∂z/∂h = Wᵀ` gives
`∂L/∂h_i^{l−1} = Σ_j W_{ji} ∂L/∂z_j^l`. Zero-mean independent factors make the expectation zero,
and the cross terms vanish when the square is expanded. ReLU contributes `E[(g')²] = ½`, so the
variance recurrence is `D_l·Var(W)·½·Var(∂L/∂h^l)`. Keeping it constant gives `Var(W) = 2/D_l`;
the forward pass gives `2/D_{l−1}`; the sheet's compromise is `4/(D_{l−1}+D_l)`.

The homework repeats the argument for tanh. Near zero the activation is approximately the
identity, so the `½` disappears: forward wants `1/D_{l−1}`, backward wants `1/D_l`, and the
Glorot/Xavier compromise is `2/(D_{l−1}+D_l)`. The official solution does not print this
derivation, so the solution note supplies it.

The softmax question proves shift invariance, and the activation question shows that the sigmoid
slope is at most `0.25`, attained at `x = 0`. Gradients above one cause the opposite problem —
explosion — and the desirable property is a derivative near one. For a fixed sigmoid network, the
official mitigation is to normalize pre-activations toward zero.

The notebook is the empirical half. Its printed depth table shows accuracy falling as a sigmoid
MLP gets deeper, and the 20-layer run stays at `0.10` test accuracy for all five epochs. It then
measures dead ReLU neurons, compares ReLU with ELU, demonstrates the symmetry problem of constant
initialization, and shows PyTorch's default `U(-sqrt(k), sqrt(k))` initialization. Those numbers
are source-reported: this host has no PyTorch, so the notebook was not re-executed.

## Exam-Relevant Points

1. **The ReLU factor `½` is the difference between He and Glorot.** It comes from the derivative
   being zero on half the input space.
2. **Forward and backward rules differ unless the layer is square.** `2/D_in` and `2/D_out` are
   not the same condition; the compromise balances them.
3. **Sigmoid's maximum slope is `0.25` at zero.** Deep products of such slopes vanish; products
   of slopes above one explode.
4. **Softmax is shift-invariant.** Subtracting the maximum is a numerical implementation of that
   theorem.
5. **Default initialization is not automatically the right initialization.** PyTorch's
   `U(-sqrt(k), sqrt(k))` has variance `1/(3·in_features)`, which matches neither rule exactly.
6. **Constant initialization destroys feature diversity.** Equal weights receive equal gradients,
   so hidden units in a layer stay identical.

## Connections

- [[weight-initialization]] — the derivations and the Glorot/He rules.
- [[vanishing-and-exploding-gradients]] — the failure mode these rules prevent.
- [[activation-functions]] — the activation zoo and the dead-ReLU problem.
- [[introduction-to-deep-learning-lecture-5]] — the lecture that introduces activations,
  preprocessing and initialization.
- [[introduction-to-deep-learning-exercise-4]] — the backpropagation machinery used here.
- `study/homework/introduction-to-deep-learning/idl-exercise-07-solution.md` — the full
  derivations, including the tanh question the official PDF leaves unanswered.

## Open Questions

- **Question 3 has no official printed solution.** The tanh derivation on the solution page is
  supplied here and checked against the Glorot–Bengio rule, not transcribed.
- **The official PDF's formula text is damaged.** The ReLU compromise appears as fragments; the
  derivation gives `4/(D_{l−1}+D_l)`, consistent with forward `2/D_{l−1}` and backward `2/D_l`.
- **The blackboard PDF was read on 2026-12-05.** Six handwritten pages with no text layer; the
  2026-12-04 ingest ran on a text-only model, could not read them, and said so. The transcription
  supplies the PnP setup the sheet assumes — why non-linearity, the sigmoid sign problem, the
  activation zoo, Xavier versus He — and the general `Var(w) = 1/D_in` proof. Argument-carrying
  symbols were re-checked against the derivation the sheet asks for; uncertainty remains only in
  the margin notes.
- **The notebook was not re-run.** The depth table, dead-neuron counts and trained `.pt`
  checkpoints are source artifacts; no PyTorch is installed on this host.
- **No due date is printed on the sheet.** It is weekly ungraded practice; the date is not
  guessed.