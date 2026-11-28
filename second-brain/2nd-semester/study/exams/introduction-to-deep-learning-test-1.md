---
title: "Introduction to Deep Learning — Test 1 (Winter Term 2026/27), Worked"
tags: [exam, practice, deep-learning, semester-2]
course: "Introduction to Deep Learning"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[introduction-to-deep-learning-lecture-4]]", "[[cross-validation]]", "[[activation-functions]]"]
---

# Test 1 (Winter Term 2026/27) — every question, worked and cross-checked

Sources: `06-test1/test1.pdf` (the test, 21 points, five questions) and `test1-solutions.pdf` (the
professor's official solutions, three pages). Slides referenced below are from
[[introduction-to-deep-learning-lecture-4]] and [[introduction-to-deep-learning-lecture-5]].

**Every number in this note is produced by
`introduction-to-deep-learning-test-1-numbers.py`; the full run is
`output-introduction-to-deep-learning-test-1-numbers.txt`.** Gradients are checked against central
finite differences, so a wrong symbolic derivative cannot pass quietly. PyTorch is not installed here,
so question 5's fix is *not* executed — it is checked line by line against the API instead, and that
is stated where it matters.

The test is arithmetic-heavy and has no derivations: forward pass, MSE plug-in, computation graph, two
gradient steps, one PyTorch bug. That is the course's own description of its tests — "in-class tests do
not affect the final grade; they exist because retrieval practice improves learning" — so read it as a
*style sample* for the exam, not as a syllabus.

## 1. k-fold versus a single split (2 points)

**Question.** One advantage and one disadvantage of k-fold cross-validation compared with a single
train-test split.

**Answer.** *Advantage:* k-fold gives a better estimate of generalisation performance, because every
example is used for validation exactly once and for training k−1 times, so no result depends on which
lucky split was drawn; the k validation scores also average out some of the split-to-split variance.
*Disadvantage:* it costs k trainings instead of one, i.e. k times the compute.

**Official solution:** *"Advantage: better estimate of performance. Disadvantage: more computationally
expensive."* Agrees. The official answer is terse but complete; the only thing worth adding in an exam
is the *reason* (all data used for validation, lower variance), because the point is almost always
awarded for the mechanism rather than the slogan.

Related pages: [[cross-validation]], [[regression-evaluation-metrics]].

## 2. ReLU6 forward pass and MSE (6 points)

**Question.** All neurons use `ReLU6(x) = min(max(0, x), 6)`. Inputs `x1 = −3, x2 = 2, x3 = 4`.
(a) compute the hidden states and the output; (b) compute the MSE for the given predictions and
targets (plug in only), and say what the targets reveal about the network's design.

### 2(a) The weights

The diagram's arrows are images and do not survive the text layer; its **eight weight labels do**. In
extraction order they are `2, −4, 3, 2, −2, 1, 1, 1`, which is only consistent with one arrangement:
`x1 → h1 = 2`, `x1 → h2 = −4`, `x2 → h1 = 2`, `x2 → h2 = −2`, `x3 → h1 = 1`, `x3 → h2 = 1`,
`h1 → y = 3`, `h2 → y = 1`. No biases are printed, and the official solution uses none, so the
reconstruction is pinned by the official solution: its three lines use exactly these eight
coefficients. This is the one place in the test where the diagram had to be reconstructed rather than
read — state it in an exam answer if the weights are ambiguous on your copy.

### 2(b) The forward pass

| unit | weighted terms | pre-activation | `ReLU6` | clipped? |
|---|---|---|---|---|
| `h1` | `2·(−3) + 2·2 + 1·4` = `−6 + 4 + 4` | `+2` | `2` | no |
| `h2` | `−4·(−3) + (−2)·2 + 1·4` = `12 − 4 + 4` | `+12` | `6` | **yes** |
| `y` | `3·2 + 1·6` = `6 + 6` | `+12` | `6` | **yes** |

`h = (2, 6)`, `ŷ = 6`. All values **computed**; the official solution prints the same three lines.

Two things the official solution does not say, both worth a mark in a viva:

- `h2`'s pre-activation is **12**, not 6 — the printed `6` is the clip, and the arithmetic only closes
  because `12 − 4 + 4` is above the ceiling. An answer that "computes" `12 − 4 + 4 = 6` has the right
  number and the wrong reasoning.
- `y` is *also* at the ceiling (`12 → 6`), so **`ReLU6′ = 0` at both clipped units** (computed: the
  local derivative is `1` at `h1` and `0` at `h2` and at `y`). The forward pass is correct, but no
  gradient would flow through this input — the network is at its saturating boundary, which is the
  same "saturation kills gradients" story as the sigmoid, mechanical this time rather than asymptotic.

### 2(c) MSE

The network has one output, so the four entries of `yprediction` are four different samples:

    MSE = (1/4)·[(3−4)² + (5−2)² + (0−(−2))² + (4−4)²]
        = (1/4)·[1 + 9 + 4 + 0] = 14/4 = 3.5          (computed)

Residuals `(−1, 3, 2, 0)`, squares `(1, 9, 4, 0)`. The official solution writes the plug-in form and
stops there — which is exactly what the question asks ("Only plug in the values, no computation is
necessary"), so `3.5` is not missing from it, it is simply not requested.

### 2(d) The design error

`ReLU6` bounds the output to `[0, 6]`. The target vector contains `−2`, so that sample can **never** be
predicted correctly — the model's best possible loss on it is `(0 − (−2))² = 4`. The same argument
applies to any target above 6, though none appears here (computed: the negative targets are `[−2]`, the
targets above 6 are `[]`).

**Official solution:** *"The neural network uses ReLU6 as the activation function for the output neuron,
which means that all predictions will be between 0 and 6. However, some of the targets are negative,
which means they can never be predicted correctly."* Identical, and correctly scoped to the output
neuron — a bounded activation is fine (even desirable) in a hidden layer, and only fatal at the output.

## 3. Computation graph for `f(x,y,z) = (xyz)² + exp(2xyz) + x²z³ + ReLU(xy)` (4 points)

### 3(a) The graph as it should be drawn

Ten nodes, leaves `x, y, z`, reuse where the expression repeats:

| node | operation | reuse |
|---|---|---|
| `t1` | `x·y` | reused by `t2` and by `t9` |
| `t2` | `t1·z` | reused by `t3` and `t4` |
| `t3` | `t2²` | the `(xyz)²` term |
| `t4` | `2·t2` | feeds `t5` |
| `t5` | `exp(t4)` | the `exp(2xyz)` term |
| `t6` | `x²` | reused by `t8` |
| `t7` | `z³` | feeds `t8` |
| `t8` | `t6·t7` | the `x²z³` term |
| `t9` | `ReLU(t1)` | the `ReLU(xy)` term |
| `f` | `t3 + t5 + t8 + t9` | final sum |

`x`, `y`, `z` each feed two nodes; `t1` feeds two; `t2` feeds two; `t6` feeds two. That is the "reuse
nodes when possible" instruction satisfied.

Note the reading of `exp2xyz`: the PDF's superscript is flattened by extraction, and the solution's
`t4 = 2·t2 → t5 = exp(t4)` settles it as `exp(2xyz)`, not `exp(2)·xyz`.

### 3(b) The official graph is wrong at the sum node

The official answer's node set is right — `t1` to `t9` as above, including `t8 = t6·t7` (mislabelled
`z8`) — but its final node reads

    f = t3 + t5 + t6 + t9

i.e. it adds **`t6 = x²`** where the expression needs **`t8 = x²z³`**. `t7 = z³` is therefore computed
and then never used, and `t8` is computed and then never used: the two dangling nodes are the trace of
the slip.

Numbers (**computed** at `x, y, z = 2, −1, 3`):

| quantity | value |
|---|---|
| `t1, t2, t3` | `−2, −6, 36` |
| `t5 = exp(−12)` | `6.14421235 × 10⁻⁶` |
| `t6, t7, t8` | `4, 27, 108` |
| `t9 = ReLU(−2)` | `0` |
| `f(x,y,z)` | `144.000006` |
| official sum `t3+t5+t6+t9` | `40.0000061` |
| corrected sum `t3+t5+t8+t9` | `144.000006` |
| deficit | `104 = 4·27 − 4` |

So the printed graph evaluates to `40.0000061` where the function is `144.000006` — a 104-unit error,
not a rounding effect. At `x, y, z = 1, 1, 1` the two sums coincide at `10.3890561` **(computed)**,
because there `x²z³ = x² = 1`; the error is invisible whenever `z = ±1` or `x = 0`, which is presumably
why it survived review.

**Verdict on Q3: the official solution contains a genuine error.** The graph structure (node order,
reuse, the `2·t2` and `ReLU` nodes) is right; the final sum uses `x²` instead of `x²z³`. A student who
draws `f = t3 + t5 + t8 + t9` is *more* correct than the official answer, and should not be talked out
of it.

## 4. Two gradient-descent steps on `h(x,y,z) = 3xy²z² − 2x² + 6y³ − sin(z) + exp(yz)` (5 points)

Learning rate `α = 0.1`, start `(3, 1, 0)`. "Only plug in the values for the second step."

### 4(a) The gradient

    ∂h/∂x = 3y²z² − 4x
    ∂h/∂y = 6xyz² + 18y² + z·exp(yz)
    ∂h/∂z = 6xy²z − cos(z) + y·exp(yz)

Each term once: `3xy²z²` gives `3y²z²` (differentiate by `x`) and `6xyz²` (by `y`); `−2x²` gives `−4x`;
`6y³` gives `18y²`; `−sin(z)` gives `−cos(z)`; and `exp(yz)` gives `0`, `z·exp(yz)`, `y·exp(yz)` for
`x`, `y`, `z` respectively, by the chain rule on the inner function `yz`.

### 4(b) Step 1, fully

| partial | expression at `(3, 1, 0)` | value |
|---|---|---|
| `∂h/∂x` | `3·1·0 − 4·3` | `−12` |
| `∂h/∂y` | `6·3·1·0 + 18·1 + 0` | `18` |
| `∂h/∂z` | `6·3·1·0 − cos(0) + 1·exp(0)` | `−1 + 1 = 0` |

    (x₁, y₁, z₁) = (3, 1, 0) − 0.1·(−12, 18, 0) = (4.2, −0.8, 0)      (computed)

All three partials match central finite differences at `(3,1,0)` to `1.7 × 10⁻⁹` **(computed)**. The
function value goes `h(3,1,0) = −11.000000 → h(4.2,−0.8,0) = −37.352000` **(computed)**.

### 4(c) Step 2, plugged in, then evaluated

    ∂h/∂x = 3·(−0.8)²·0² − 4·4.2      = 0 − 16.8      = −16.8
    ∂h/∂y = 6·4.2·(−0.8)·0² + 18·(−0.8)² + 0·exp(0)  = 11.52
    ∂h/∂z = 6·4.2·(−0.8)²·0 − cos(0) + (−0.8)·exp(0) = −1 − 0.8 = −1.8

which is exactly the official answer's three lines, `(−4·4.2, 18·(−0.8)², −1 − 0.8)`, with the
`z = 0` terms collapsed. Evaluated: `(−16.8, 11.52, −1.8)`, matching finite differences at
`(4.2, −0.8, 0)` to `1.0 × 10⁻⁹` **(computed)**.

    (x₂, y₂, z₂) = (4.2, −0.8, 0) − 0.1·(−16.8, 11.52, −1.8) = (5.88, −1.952, 0.18)   (computed)

with `h(5.88, −1.952, 0.18) = −111.072654` **(computed)**. The official answer stops at the plug-in
form, as instructed; the evaluated vector is added here because it is the check that the plug-in is
right.

**What to notice.** `z` starts at exactly 0, so the `z`-terms with `z` in them vanish and `∂h/∂z = −1 + y`;
the `−2x²` term makes `∂h/∂x = −4x` once `z = 0`, so `x` increases geometrically (`3 → 4.2 → 5.88`) and
`h` falls without bound — this function has **no minimum** (as `x → ∞` with `y, z` bounded, `−2x²`
dominates and `h → −∞`). The question asks for two steps because that is as far as the arithmetic is
meaningful; a student who reports "converged" fails the point silently.

**Verdict on Q4: the official solution is correct in every line** — partials, both evaluation points,
both updates, and the decision to leave the second update unevaluated. The only thing missing is the
parenthetical that the `z = 0` terms were dropped, which is what makes the printed "18·(−0.8)²" look
unmotivated.

## 5. The PyTorch training loop (4 points)

**Question.** Find the bug and fix it with working code:

```python
train_loader = torch.utils.data.DataLoader(train_set, batch_size=500, shuffle=True)
model = Model()
optimizer = torch.optim.SGD(model.parameters(), lr=5e-3)
loss_func = torch.nn.CrossEntropyLoss()
for x, y in train_loader:
    pred = model(x)
    loss = loss_func(pred, y)
    loss.backward()
    optimizer.step()
```

**The bug.** `optimizer.zero_grad()` is never called, so `.grad` is never cleared. PyTorch **accumulates**
gradients by default: every `backward()` adds the current batch's gradient to whatever is already in
`p.grad`, so by the last batch the step is taken on the sum of all previous batches' gradients. The
effective step size grows with the number of batches, the direction is a sum rather than a minibatch
estimate, and training looks like a diverging or jittering run rather than a decreasing loss.

**The fix.**

```python
for x, y in train_loader:
    optimizer.zero_grad(set_to_none=True)   # clears .grad before the new backward
    pred = model(x)
    loss = loss_func(pred, y)
    loss.backward()
    optimizer.step()
```

Equivalently, `optimizer.zero_grad()` can sit anywhere after `optimizer.step()` and before the next
`loss.backward()` — the end of the loop body and the top of the next iteration are the same point in
time.

**Official solution:** *"They do not use `optimizer.zero_grad()`. … Fixed code would insert a line with
`optimizer.zero_grad()` in any line of the for loop, except between line 13 and 14 as the calculated
gradients for the current batch would be discarded."* Correct, and the placement caveat is exactly
right: zeroing between `loss.backward()` and `optimizer.step()` destroys the step you just computed.
Two refinements: "any line except between 13 and 14" is slightly narrower than the truth (a line after
`optimizer.step()` is also fine, since it is *before the next* `backward()` — the objection only applies
to the region between `backward()` and `step()`), and `set_to_none=True` is the modern default in
PyTorch (it frees the buffers instead of writing zeros) though plain `zero_grad()` is what the exam
expects.

*Not executed:* PyTorch is not installed in this environment, so the fixed loop is verified by API
reading, not by running it. Everything else in this note is executed.

## What the official solutions get right and wrong

| Question | Official answer | Status |
|---|---|---|
| 1 | advantage = better performance estimate; disadvantage = cost | correct, complete for 2 points |
| 2(a) | `h1 = 2`, `h2 = 6`, `y = 6` | correct; the arithmetic reproduces exactly, but the clip at `h2` and `y` is not flagged |
| 2(b) | MSE formula plugged in | correct; leaves `3.5` unevaluated as instructed; design error (bounded output vs negative target) correct |
| 3 | graph with `t1…t9`, `f = t3 + t5 + t6 + t9` | **wrong sum node**: `t6 = x²` where `t8 = x²z³` is needed; `t7` and `t8` left dangling; `z8` typo for `t8`. Structure otherwise correct |
| 4 | partials, step 1, second gradient plugged in, second update plugged in | correct in every line; second update left unevaluated as instructed |
| 5 | missing `optimizer.zero_grad()`; placement caveat | correct; the "any line except 13–14" phrasing is one line narrower than the real rule |

**Printed intermediates that do not reproduce:** exactly one — the final sum node of question 3
(`40.0000061` printed-equivalent vs `144.000006` for the function, at a point where the `z`-terms are
non-trivial). Question 2's three forward-pass lines and question 4's two gradients all reproduce to the
last digit.

## Connections

- [[introduction-to-deep-learning-lecture-4]] — the backpropagation and computation-graph material
  questions 3 and 4 examine; the 2-2-1 worked example there is the same kind of question with gradients.
- [[computation-graphs]] — the node-and-reuse rules question 3 is marked against.
- [[activation-functions]] — ReLU6 is the bounded ReLU variant; question 2 is the "output range decides
  what is predictable" argument in one line.
- [[regression-evaluation-metrics]] — MSE, and why averaging over samples is the convention.
- [[gradient-descent-for-neural-networks]], [[stochastic-gradient-descent]] — question 4's mechanics.
- [[neural-network-training-loop]], [[pytorch-tensors-and-autograd]] — question 5: the loop and why
  `.grad` is an accumulator, not a slot.
- [[cross-validation]] — question 1's home page.
- [[introduction-to-deep-learning-lecture-5]] — the loss/output-head material that question 2(d) is
  really about.

## Open Questions

- **Question 3's official graph is wrong, and nothing in `raw/` corrects it.** Whether the grader
  expected `t6` or `t8` in the sum node is unknowable from the material; the function definition is
  unambiguous, so the graph is what is wrong.
- **No bias values are printed in the question-2 diagram.** The official solution has none either, so
  "no biases" is the intended reading — but the arrows could in principle carry bias terms that the text
  layer dropped along with the arrows themselves.
- **The scoring per sub-question is not given** (2(a) and 2(b) are worth 6 together). Which half carries
  the "design error" mark is **not stated in the ingested material**.
- Whether a second gradient step written *unevaluated* (as the official does) would be accepted if the
  question had not said "only plug in the values" is not testable from one sample; the instruction is
  the only evidence about the expected form of an answer.
- The test does not touch softmax, cross-entropy, or the output-head material of lecture 5 beyond a
  bounded activation, so its syllabus coverage is much narrower than the lecture list — treat it as one
  sample, not as a scope statement.
