#!/usr/bin/env python3
"""Computations backing the Introduction to Deep Learning lecture-5 concept pages.

Everything numeric that appears on those pages is produced here. Stdlib only.

Run: python3 idl-lecture5-numbers.py
"""

import math

print("== 1. Laplace NLL over a shared scale b ==")
# residuals of a fixed model on three points
r = [0.5, -1.5, 2.0]
n = len(r)
mean_abs = sum(abs(e) for e in r) / n


def laplace_nll(b, rs=r):
    return sum(math.log(2 * b) + abs(e) / b for e in rs)


grid = [round(0.2 + 0.02 * i, 2) for i in range(120)]
best = min(grid, key=laplace_nll)
print(f"residuals {r}, mean |residual| = {mean_abs:.6f}")
print(f"grid-search argmin b = {best:.2f}, NLL = {laplace_nll(best):.6f}")
print(f"NLL at analytic b*   = {laplace_nll(mean_abs):.6f}")
for b in (0.4, 1.0, mean_abs, 2.0, 3.0):
    print(f"   b={b:9.4f}  NLL={laplace_nll(b):8.4f}")

print("\n== 2. Per-sample scale: b_i* = |r_i| ==")
for e in (0.5, 2.0):
    vals = {b: math.log(2 * b) + abs(e) / b for b in (0.1, 0.25, e / 2, e, 2 * e, 4 * e)}
    print(f"   r={e}: " + "  ".join(f"b={b:g}:{v:.4f}" for b, v in vals.items()))
print(f"   at b=|r|=0.5 the NLL is log(1)+1 = {math.log(2 * 0.5) + 0.5 / 0.5:.4f}")

print("\n== 3. Mixture density, M = 2, 1-D ==")
pi = (0.6, 0.4)
mu = (-1.0, 1.5)
b = (0.5, 0.3)


def mdn_pdf(y):
    return sum(p / (2 * s) * math.exp(-abs(y - m) / s) for p, m, s in zip(pi, mu, b))


def mdn_nll(y):
    return -math.log(mdn_pdf(y))


print("   pi = (0.6, 0.4), mu = (-1.0, 1.5), b = (0.5, 0.3)")
for y in (-3.0, -1.0, 0.0, 0.25, 0.5, 1.5, 3.0):
    print(f"   y={y:+5.2f}  p(y)={mdn_pdf(y):.6f}  -log p={mdn_nll(y):.4f}")
print(f"   mixture mean E[y] = {sum(p * m for p, m in zip(pi, mu)):+.4f}"
      f"   p at that y = {mdn_pdf(0.0):.6f}")
print(f"   two nearest-mode-argmax readings: p(-1)={mdn_pdf(-1.0):.4f}, p(1.5)={mdn_pdf(1.5):.4f}")
print(f"   minimum of p over the grid 0..0.5: "
      f"{min(((mdn_pdf(0.25 * k / 10), 0.25 * k / 10) for k in range(11)))[1]:.3f}")

print("\n== 4. L1 vs L2 on the deck's two weight vectors ==")
w1, w2, xv = (0.0, 0.75, 0.0), (0.25, 0.5, 0.25), (1.0, 2.0, 1.0)
for name, w in (("w1", w1), ("w2", w2)):
    print(f"   {name}: w.x = {sum(a * c for a, c in zip(w, xv)):+.4f}"
          f"  ||w||_2^2 = {sum(c * c for c in w):.4f}"
          f"  ||w||_1 = {sum(abs(c) for c in w):.4f}")

print("\n== 5. Sigmoid / tanh saturation ==")
sig = lambda v: 1.0 / (1.0 + math.exp(-v))
for v in (0.0, 1.0, 4.0, 10.0, 20.0):
    print(f"   x={v:5.1f}  sigma={sig(v):.10f}  sigma'={sig(v) * (1 - sig(v)):.3e}"
          f"  tanh={math.tanh(v):.10f}  tanh'={1 - math.tanh(v) ** 2:.3e}")
print(f"   max sigma' = 0.25 at x=0; at x=10 a sigmoid layer passes "
      f"{sig(10) * (1 - sig(10)):.2e} of the gradient")

print("\n== 6. Weight decay factor ==")
for eta, alpha in ((0.1, 0.01), (0.1, 0.1), (0.5, 0.1)):
    print(f"   eta={eta}, alpha={alpha}: 1 - eta*alpha = {1 - eta * alpha:.4f}")
