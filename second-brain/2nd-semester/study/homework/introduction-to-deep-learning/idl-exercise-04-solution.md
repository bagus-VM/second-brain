---
title: "Introduction to Deep Learning — Exercise 4 Solutions"
tags: [homework, deep-learning, semester-2, exercise, autodiff]
course: "Introduction to Deep Learning"
source_count: 2
status: current
last_updated: 2026-11-14
prerequisites: ["[[computation-graphs]]", "[[pytorch-tensors-and-autograd]]"]
---

# Exercise 4 — Computation Graphs and Backpropagation

Sources: `raw/lectures/Introduction to Deep Learning/Ubung/04-sgd-comp-graph/04-homework.pdf` and `04_hw_tasks.ipynb`. The sheet says it is not graded and is for practice. Its PDF text layer garbles the small formulas for 1(a) and 1(b); I checked the rendered pages rather than guessing from the extraction.

## 1. Computation Graphs and Backpropagation

Use `\bar{t}` for `∂A/∂t` or `∂B/∂t`. The output adjoint is seeded with 1, and every local contribution is accumulated at its parent.

### 1(a) `A = (e^a / √b) log(a+b)`

Assume `log` means the natural logarithm; the sheet does not state a base. Define one operation per node and reuse the sum:

```text
t1 = exp(a)
t2 = sqrt(b)
t3 = t1 / t2
t4 = a + b
t5 = log(t4)
A  = t3 * t5
```

Backward pass:

```text
bar(A)  = 1
bar(t3) = t5                 bar(t5) = t3
bar(t1) = bar(t3) / t2       bar(t2) = -bar(t3) * t1 / t2^2
bar(t4) = bar(t5) / t4
```

The two input nodes are reused in both branches, so their contributions add:

```text
∂A/∂a = bar(t1) * t1 + bar(t4)
      = (t5 * t1 / t2) + (t3 / t4)

∂A/∂b = bar(t2) / (2*t2) + bar(t4)
      = -t1*t5 / (2*t2^3) + t3/t4
```

The chain rule is not “differentiate the final expression once.” The `a+b` node feeds the logarithm, while `a` and `b` also affect other branches; the graph makes each path visible.

### 1(b) `B = √(a+b+c²) + log(a+b+c²) + (a+b+c²)/(b c²)`

Let the shared numerator be `t3 = a+b+c²` and the denominator be `t6 = b c²`:

```text
t1 = a + b
t2 = c^2
t3 = t1 + t2
t4 = sqrt(t3)
t5 = log(t3)
t6 = b * t2
t7 = t3 / t6
B  = t4 + t5 + t7
```

Initialize `bar(B)=1`. Addition gives `bar(t4)=bar(t5)=bar(t7)=1`. The local derivatives are:

```text
bar(t3) = 1/(2*t4) + 1/t3 + 1/t6
bar(t6) = -t3/t6^2
bar(t1) = bar(t3)
bar(t2) = bar(t3) + b*bar(t6)
```

Finally:

```text
∂B/∂a = bar(t1) = bar(t3)
∂B/∂b = bar(t1) + t2*bar(t6) = bar(t3) - t3*t2/t6^2
∂B/∂c = 2*c*bar(t2) = 2*c*(bar(t3) - t3*b/t6^2)
```

The denominator node is shared by `b` and `c²`; its gradient must flow to both. The source does not state the domain, so these expressions apply only where `t3 > 0` and `b*c² ≠ 0` (and the real square root/logarithm are defined).

### 1(c) `C = tanh(Wx+b) ⊙ σ(Mx+d)`

The functions act elementwise. Let

```text
z = W*x + b       r = M*x + d
h = tanh(z)       q = σ(r)
C = h ⊙ q
```

Because `C` is a vector, backpropagation needs a scalar objective `L` downstream. For a general upstream vector `v = ∂L/∂C`, the reverse pass is:

```text
bar(h) = v ⊙ q
bar(q) = v ⊙ h
bar(z) = v ⊙ q ⊙ (1 - h ⊙ h)
bar(r) = v ⊙ h ⊙ q ⊙ (1 - q)
```

The activation derivatives used are `tanh'(z)=1−tanh²(z)` and `σ'(r)=σ(r)(1−σ(r))`. For the affine nodes:

```text
∂L/∂W = bar(z) * x^T        ∂L/∂b = bar(z)
∂L/∂M = bar(r) * x^T        ∂L/∂d = bar(r)
∂L/∂x = W^T * bar(z) + M^T * bar(r)
```

The output-to-input dimensions match: `bar(z), bar(r), bar(b), bar(d) ∈ R^m`; `bar(W), bar(M) ∈ R^(m×n)`; and `bar(x) ∈ R^n`. If the full Jacobian `∂C/∂x` is wanted, run the vector-Jacobian product once per basis vector `v`.

I checked the scalar derivatives for 1(a) and 1(b) against central finite differences at `(a,b)=(1.3,2.1)` and `(a,b,c)=(1.3,2.1,1.2)`. For 1(c), the vector-Jacobian formulas were checked against finite differences over `W`, `M`, `x`, `b` and `d`; the maximum absolute error in that check was `5.54 × 10⁻¹¹`.

## 2. Scalar Automatic Differentiation

The completed notebook is `idl-exercise-04-solutions.ipynb`; its real output is in `output-idl-exercise-04.txt`. It implements the supplied `Scalar` abstraction without external packages:

1. Each operation computes its forward value and stores its local derivative(s) in `grad_wrt`.
2. A depth-first traversal visits parent nodes before their children and returns a topological ordering.
3. `backward()` resets the nodes' gradients, seeds the output with 1, then walks the ordering in reverse.
4. Each parent receives `node.grad × local_derivative`, **added** to its current gradient. Addition is essential when a node is used by multiple operations.

The implementation supports `+`, `-`, `*`, `/`, constant numeric powers, unary negation and reflected operations such as `3+x` and `8/x`. A scalar exponent that is itself a `Scalar` remains unsupported, as the notebook specifies.

For the supplied squared-loss check, `y=5`, `y_hat=3`, and `output=(y_hat-y)^2=4`. The derivative is `∂output/∂y_hat = -4` and `∂output/∂y = 4`; the manual and automatic `y_hat` gradients agree. Additional executed assertions cover reflected operators, division, powers, negation, shared-node accumulation (`x*x` and `x*y+x`), same-node subtraction (`x-x`), and repeated `backward()` calls. All pass.

## Connections

- [[introduction-to-deep-learning-exercise-4]] — exercise map and the interpretation of the source.
- [[computation-graphs]] — the graph structure and reverse pass.
- [[pytorch-tensors-and-autograd]] — the framework analogue; this exercise implements a small scalar version directly.
- [[derivatives-cheat-sheet]] — local derivative rules used in task 1.

## Open Questions

- The source never says whether `log` is natural log or another base; the derivations use natural log.
- The vector task gives no scalar objective or upstream gradient; `v` makes the reverse-mode answer general rather than guessing one.
- The PDF does not state domain restrictions; real-valued operations require positive square-root/log inputs and nonzero denominators.
