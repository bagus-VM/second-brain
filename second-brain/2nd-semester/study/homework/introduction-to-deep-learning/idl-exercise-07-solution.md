---
title: "Introduction to Deep Learning — Exercise 7 Solution"
tags: [homework, deep-learning, semester-2, exercise, initialization, activation-functions]
course: "Introduction to Deep Learning"
source_count: 5
status: current
last_updated: 2026-12-05
prerequisites: ["[[weight-initialization]]", "[[activation-functions]]", "[[backpropagation]]", "[[multilayer-perceptron]]"]
---

# Exercise Sheet 7 — Worked Solution

The sheet is ungraded practice. Sources: `07_homeworkw.pdf`, the official
`07_homework_solutions.pdf`, `07_demo.ipynb`, and the three `.pt` checkpoints. The official
solution answers questions 1, 2, 4 and 5 but **leaves question 3 (tanh) without a printed
solution**, so that derivation is supplied here. The notebook was not re-executed: this host has
no PyTorch. Its printed outputs are reported as source output, not as a run performed here.

The six pages of `07_blackboard_notes.pdf` are photographs of handwriting. `tesseract` turns them
into noise; they were transcribed on 2026-12-05 with a vision model, and the result is summarized
in the board section below. Every symbol that carries an argument was re-checked against the
derivation the sheet asks for.

---

## 1 — The Jacobian of `z = W h + b`

Let `W ∈ R^{m×n}`, `h ∈ R^n`, `b,z ∈ R^m`, so `z_i = Σ_k W_{ik} h_k + b_i`. Then

```
∂z_i/∂h_j = W_{ij},   hence   ∂z/∂h = Wᵀ.
```

The transpose matters for dimensions: `Wᵀ ∈ R^{n×m}` maps an `m`-vector back to an `n`-vector.

## 2 — Backward variance for a ReLU network

Write `h^l = g(z^l)`, `z^l = W^l h^{l-1} + b^l`. By the chain rule and question 1,

```
∂L/∂h^{l-1} = (W^l)ᵀ ∂L/∂z^l,
(∂L/∂h_i^{l-1}) = Σ_j W_{ji}^l · ∂L/∂z_j^l.        (1)
```

### (a) The mean is zero

`W_{ji}` and `∂L/∂z_j^l` are independent and both zero-mean, so

```
E[∂L/∂h_i^{l-1}] = Σ_j E[W_{ji}^l] · E[∂L/∂z_j^l] = Σ_j 0·0 = 0.
```

### (b) The ReLU factor `1/2`

For one element,

```
E[(∂L/∂z_i^l)²]
  = E[(∂h_i^l/∂z_i^l · ∂L/∂h_i^l)²]
  = E[(∂h_i^l/∂z_i^l)²] · E[(∂L/∂h_i^l)²]        (independence)
  = E[(g'(z_i^l))²] · Var(∂L/∂h_i^l)              (mean zero from (a)).
```

For ReLU, `g'` is `1` on the positive half-line and `0` on the negative half-line. With `z_i^l`
symmetric about zero, `E[(g')²] = ½·1 + ½·0 = ½`, so

```
E[(∂L/∂z_i^l)²] = ½ · Var(∂L/∂h_i^l).
```

### (c) The variance recurrence and the initialization rule

Square (1), take expectations, and use independence to drop the cross terms:

```
Var(∂L/∂h_i^{l-1})
  = Σ_j E[(W_{ji}^l)²] · E[(∂L/∂z_j^l)²]
  = D_l · Var(W^l) · ½ · Var(∂L/∂h_i^l).
```

To keep the gradient variance constant, `D_l · Var(W^l) · ½ = 1`, i.e.

```
Var(W^l) = 2/D_l.                         (backward rule)
```

The forward pass gives the complementary rule. Since `Var(h^l) = ½ Var(z^l)` for ReLU,

```
Var(z^l) = D_{l-1} · Var(W^l) · ½ · Var(z^{l-1})
  ⇒  Var(W^l) = 2/D_{l-1}.                (forward rule)
```

The official solution's compromise is the average denominator:

```
Var(W^l) = 4/(D_{l-1} + D_l).
```

For a square layer this is `2/D`, exactly the He rule. For a rectangular layer it balances the
forward and backward factors instead of satisfying one and violating the other.

## 3 — Tanh initialization (not answered in the official PDF)

Near zero, `tanh(z) ≈ z` and `tanh'(z) ≈ 1`. The activation therefore does not change the scale
at initialization.

### (a) Forward variance

With zero-mean independent weights and activations,

```
Var(z^l) = Var(Σ_j W_{ij}^l h_j^{l-1})
         = Σ_j E[(W_{ij}^l)²] · E[(h_j^{l-1})²]
         = D_{l-1} · Var(W^l) · Var(h^{l-1})
         ≈ D_{l-1} · Var(W^l) · Var(z^{l-1}).
```

Keeping the activation variance constant requires `Var(W^l) = 1/D_{l-1}`.

### (b) Backward variance

Because `∂h^l/∂z^l ≈ 1`, the same chain rule as in 2(c) gives

```
Var(∂L/∂z^{l-1}) = D_l · Var(W^l) · Var(∂L/∂z^l),
```

so the backward rule is `Var(W^l) = 1/D_l`. The Glorot/Xavier compromise is

```
Var(W^l) = 2/(D_{l-1} + D_l),
```

which for a uniform initializer `U(-s,s)` means `s = sqrt(6/(D_{l-1}+D_l))`, since `Var = s²/3`.

## 4 — Softmax is shift-invariant

For any `c ∈ R`,

```
softmax_i(x + c) = e^{x_i+c} / Σ_j e^{x_j+c}
                 = e^c e^{x_i} / (e^c Σ_j e^{x_j})
                 = e^{x_i} / Σ_j e^{x_j}
                 = softmax_i(x).
```

The factor `e^c` is common to every class and cancels. This is why implementations subtract
`max_i x_i` before exponentiating: the mathematical result is unchanged and overflow is avoided.

## 5 — Gradients of activation functions

### (a) Sigmoid's maximum slope

`σ(x) = 1/(1+e^{-x})` satisfies `σ' = σ(1−σ)`. Differentiating again,

```
σ'' = σ'(1−σ) + σ(−σ') = σ(1−σ)(1−2σ).
```

Since `0 < σ < 1`, the first two factors are non-zero, so the only stationary point is
`σ = 1/2`, i.e. `x = 0`. There `σ'(0) = ½·½ = 0.25`. The derivative is smaller everywhere else,
so the global maximum is **0.25 at `x = 0`**.

### (b) What gradients larger than one do

Repeated multiplication by a factor above one makes gradients grow exponentially with depth —
**exploding gradients**. Early layers then receive huge updates, training can diverge, and
floating-point overflow becomes possible. Gradient clipping limits the damage but does not fix the
cause. A useful activation has a derivative close to one over the range where it operates, which
is why ReLU (`g' = 1` for active units) trains deep networks better than sigmoid.

### (c) Keeping sigmoid but reducing vanishing gradients

The official answer is to **normalize the inputs to each sigmoid so its pre-activation stays near
zero**, where the derivative is largest. Other standard remedies are careful initialization, skip
or residual connections, and replacing sigmoid in hidden layers. Batch normalization and LSTM-style
gating address the same problem in other architectures; they are beyond what this sheet asks.

---

## The PnP board — what the handwriting adds

Six photographed panels, in the order they were written. The board does not repeat the sheet's
algebra; it sets up the intuition and closes with the general variance proof.

**Panel 1 — why an activation at all** (a question left over from last week). Hidden units need
non-linear activations, otherwise the stack collapses into one linear map. The output layer is a
separate decision: one sigmoid for two classes (the second class is implicit, `1 − x`), two values
plus softmax for more, cross-entropy as the loss. The hidden-layer form written on the board is
`h_i = g(A_i·h_{i−1} + b_i)`. The signal travels forward *and* backward, and once a sigmoid's input
is far from zero its derivative is approximately zero.

**Panel 2 — the sign problem, which the sheet never mentions.** Walking one scalar through the
chain, `ŷ = g(Σ a_i x_i + b)`, the factors `∂L/∂ŷ × ∂ŷ/∂z` are written out to show where each
multiplication enters the backward pass. Because a sigmoid's output is always positive, every
gradient reaching a unit carries the same sign, so a 2-D update is confined to an allowed quadrant
— the board draws the resulting zig-zag path beside the direct "optimal update" arrow. The recap
names two distinct defects: gradients that become zero, and gradients whose sign is restricted.

**Panel 3 — tanh and ReLU.**
- `tanh(x) = 2/(1 + e^{−2x}) − 1`, range `[−1, 1]`, zero-centred, so it removes the sign problem —
  but not saturation, which still kills the gradient.
- `ReLU(x) = max(0, x)` is not capped above (for `x > 0` the output is `x`, so no saturation), is
  cheap, and is not differentiable at 0 (add `ε`). Below zero the unit is dead. The mitigation
  attempted on the board is to initialise the bias above zero.

**Panel 4 — the ReLU family and the rule of thumb.** `Leaky ReLU = max(0.01x, x)` restores a slope
below zero and keeps outputs close to zero-centred; the board asks itself "why 0.01?" and answers by
parameterising it, `max(α·x, x)` with a learned `α`. ELU and Maxout are named as further variants;
the choice is problem-specific. The stated objective is good gradient flow, and the rule of thumb
is ReLU with a small learning rate as the default and `tanh` over sigmoid, the latter being what
RNNs use.

**Panel 5 — initialization.** Constant init (e.g. all zeros) fails because every weight has the
same influence in the forward pass and every unit receives the same signal in the backward pass, so
all units learn the same thing. Small random values give vanishing gradients — the activation scale
shrinks exponentially with depth; large values saturate a sigmoid around `−1..1`, driving the
gradient to zero and the network to no learning. Xavier adapts the magnitude to the layer's input
dimension, `Var = 1/D_in`, under the explicit assumption of a zero-centred activation, hence `tanh`
rather than ReLU. He doubles it, `Var = 2/D_in`, and works with ReLU. Both remain task-specific.

**Panel 6 — the general proof, which is the sheet's question 3(a) done once for any layer.** Let
`y = g(Wᵀx)` with `x_i`, `w_i` i.i.d. and zero-mean, and `g'(0) = 1` (true for tanh near zero and
for ReLU on its active side), so `Var(y) ≈ Var(Wᵀx)`. Then

```text
Var(y) = D_in · Var(x_i w_i)
       = D_in ( E[x_i²]E[w_i²] − E[x_i]²E[w_i]² )
       = D_in · E[x_i²] · E[w_i²]            (both E[x_i]² and E[w_i]² are zero)
       = D_in · Var(x_i) · Var(w_i).
```

Setting `Var(w_i) = 1/D_in` therefore gives `Var(y) = Var(x_i)`: the variance is preserved across
layers, which is the stability the sheet's per-layer recurrence is after. The board closes by
noting the proof assumes a zero-centred activation, so it does not carry over to ReLU — hence He.

---

## Notebook cross-check — what the shipped outputs show

The notebook is the practical half of the same lesson. Its printed outputs, not re-run here:

| Experiment | Printed result |
|---|---|
| Sigmoid MLP, 10 hidden units, 4 layers | `> 0.80` test accuracy in 5 epochs |
| Same, 8 layers | `0.57` |
| Same, 10 layers | `0.47` |
| 50 hidden units, 10 layers | `0.54` (`0.79` after 11 epochs) |
| 10 hidden units, 20 layers | `0.10` — random chance |
| 50 hidden units, 20 layers, sigmoid, seed 123 | test accuracy `0.10` in every one of 5 epochs |
| Default `nn.Linear` init | `U(-sqrt(k), sqrt(k))`, `k = 1/in_features` |
| Constant init | every hidden unit in a layer gets identical updates |
| Dead-neuron measurement | counts printed for fresh ReLU, trained ReLU (`20layers_relu.pt`) and trained ELU (`20layers_elu.pt`) |

The variance of the default uniform initializer is

```
Var(U(-sqrt(k), sqrt(k))) = (2 sqrt(k))² / 12 = k/3 = 1/(3·in_features),
```

which is neither the tanh rule `1/D_in` nor the ReLU rule `2/D_in`. That mismatch is the point of
the exercise: a deep stack needs the activation and the initialization variance chosen together.

The three `.pt` files are valid PyTorch zip archives (`archive/data.pkl` plus 41 tensor blobs
each). They are the trained ReLU, ELU and tanh models the notebook loads; no inference was run on
them here.