---
title: "Introduction to Deep Learning — Exercise 4: Computation Graphs and Backpropagation"
tags: [topic, deep-learning, semester-2, exercise, autodiff]
course: "Introduction to Deep Learning"
source_count: 2
status: current
last_updated: 2026-11-14
prerequisites: ["[[computation-graphs]]", "[[pytorch-tensors-and-autograd]]", "[[derivatives-cheat-sheet]]"]
---

## One-line Summary

Exercise 4 turns the chain rule into a reverse traversal of an explicit computation graph, then asks for a small scalar automatic-differentiation engine that records local derivatives and accumulates them backward.

## Core Map

```
Introduction to Deep Learning — Exercise 4 (ungraded practice)
├── Task 1: computation graphs and backpropagation
│   ├── (a) scalar expression: exponential / square root × logarithm
│   ├── (b) shared scalar terms: square root + logarithm + rational term
│   └── (c) vector graph: tanh branch ⊙ sigmoid branch
└── Task 2: scalar automatic differentiation
    ├── overloaded arithmetic records each local derivative
    ├── topological order ensures parents are ready
    └── reverse traversal accumulates gradients at shared inputs
```

## Key Concepts at a Glance

| Page | What the exercise adds |
|---|---|
| [[computation-graphs]] | Explicit node-by-node reverse propagation, including gradient accumulation when a node feeds multiple later operations. |
| [[pytorch-tensors-and-autograd]] | A small scalar implementation: values and local derivatives are recorded in the forward pass; gradients are computed in reverse topological order. |
| [[derivatives-cheat-sheet]] | `exp`, `sqrt`, `log`, powers, `tanh` and sigmoid local derivatives used by task 1. |
| [[activation-functions]] | Elementwise derivatives for `tanh` and sigmoid in the vector expression. |

## Exercise Structure

**Task 1 — draw a graph and backpropagate.** Each compute node should be one operation; reuse nodes when possible. The PDF's text layer garbles the small formulas on pages 2–3, so the expressions below were read from the rendered pages. Task 1(a) is `A = (e^a / √b) log(a+b)`. Task 1(b) is `B = √(a+b+c²) + log(a+b+c²) + (a+b+c²)/(b c²)`. Task 1(c) is the vector expression `C = tanh(Wx+b) ⊙ σ(Mx+d)` with `W,M ∈ R^(m×n)`, `x ∈ R^n`, and `b,d ∈ R^m`.

**Task 2 — implement scalar autodiff.** The notebook `04_hw_tasks.ipynb` supplies a `Scalar` class with value, parent nodes and a `grad_wrt` dictionary. The student fills in reflected arithmetic, subtraction, multiplication, division, powers, negation, a recursive topological ordering and reverse gradient propagation. The completed copy is `study/homework/introduction-to-deep-learning/idl-exercise-04-solutions.ipynb`; it runs using only Python's standard library.

The full derivations, vector-Jacobian product and executed notebook output are in [[idl-exercise-04-solution]].

## Exam-Relevant Points

- Seed the output gradient with 1, then move from output to inputs.
- A node with several consumers receives the **sum** of all downstream contributions; assigning instead of accumulating is wrong.
- Store local derivatives during the forward pass. Backpropagation multiplies each local derivative by the node's upstream gradient.
- For the vector output in 1(c), a scalar objective or upstream vector must be specified to produce one reverse-mode pass; the solution writes the general vector-Jacobian product.
- `backward()` computes derivatives. It does not update parameters.

## Connections

- [[introduction-to-deep-learning-exercise-3]] — exercise 3 practised derivatives and evaluation; exercise 4 applies the chain rule to graphs.
- [[introduction-to-deep-learning-lecture-3]] — lecture 3 introduced computation graphs and previewed backpropagation.
- [[computation-graphs]] — the graph and reverse-pass concepts used in both tasks.
- [[pytorch-tensors-and-autograd]] — the full framework version of the small scalar engine.
- [[neural-network-training-loop]] — gradient computation is the backpropagation step; the optimiser update is separate.

The four `04-PnP-*.jpg` files are handwritten study notes, not official solutions. `04-PnP-00.jpg` is marked Exercise 3 and appears misplaced in this folder. Pages 01–03 show chain-rule/graph notes and a partial setup for 1(c); the photographed work leaves the requested vector derivatives blank.

## Open Questions

- The PDF does not define the base of `log`; the worked derivatives assume the natural logarithm, as is standard in this calculus context.
- The sheet does not provide domain restrictions. The expressions are interpreted only where their real square roots, logarithms and denominators are defined.
- Task 1(c) gives a vector output but no scalar loss. The solution uses a generic upstream vector `v = ∂L/∂C`; a full Jacobian can be obtained by choosing basis vectors.
- The sheet states that it is ungraded practice, but gives no discussion date or submission deadline.
