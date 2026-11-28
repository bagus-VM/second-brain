"""Introduction to Deep Learning — Test 1: every number in the note, computed.

Run:  python3 introduction-to-deep-learning-test-1-numbers.py
Pure stdlib. No numpy, no torch (neither is installed here).
"""

import math

# ---------------------------------------------------------------- Q2(a) ReLU6 net
# The diagram's arrows are images; its weight labels survive as text. Reading them
# by layer: x1,x2,x3 -> h1 = (2, 2, 1); x1,x2,x3 -> h2 = (-4, -2, 1);
# h1,h2 -> y = (3, 1). No biases are printed.


def relu6(v):
    return min(max(0.0, v), 6.0)


def relu6_grad(v):
    return 1.0 if 0.0 < v < 6.0 else 0.0


x = (-3.0, 2.0, 4.0)
w_h1 = (2.0, 2.0, 1.0)
w_h2 = (-4.0, -2.0, 1.0)
w_y = (3.0, 1.0)

t1 = [w * xi for w, xi in zip(w_h1, x)]
t2 = [w * xi for w, xi in zip(w_h2, x)]
z1, z2 = sum(t1), sum(t2)
h1, h2 = relu6(z1), relu6(z2)
y = relu6(w_y[0] * h1 + w_y[1] * h2)

print("== Q2(a) forward pass ==")
print(f"h1 terms {t1} -> pre-activation {z1:+.1f} -> h1 = {h1:.1f}"
      f"   (clipped: {z1 != h1})")
print(f"h2 terms {t2} -> pre-activation {z2:+.1f} -> h2 = {h2:.1f}"
      f"   (clipped: {z2 != h2})")
print(f"y  terms [{w_y[0] * h1:.1f}, {w_y[1] * h2:.1f}] -> pre-activation "
      f"{w_y[0] * h1 + w_y[1] * h2:+.1f} -> y = {y:.1f}")
print("output-space diameter (max y - min y): %.1f" % (relu6(1e9) - relu6(-1e9)))
print("ReLU6 derivative at both pre-activations: h1 %.0f, h2 %.0f, y %.0f"
      % (relu6_grad(z1), relu6_grad(z2), relu6_grad(w_y[0] * h1 + w_y[1] * h2)))
print("ReLU6 derivative just inside the clip: at 5.9 -> %.0f, at 6.0 -> %.0f"
      % (relu6_grad(5.9), relu6_grad(6.0)))

# ---------------------------------------------------------------- Q2(b) MSE
pred = (3.0, 5.0, 0.0, 4.0)
targ = (4.0, 2.0, -2.0, 4.0)
res = [p - t for p, t in zip(pred, targ)]
mse = sum(r * r for r in res) / len(res)
print("\n== Q2(b) MSE ==")
print(f"residuals {res} squared {[r * r for r in res]} sum {sum(r * r for r in res):.0f}")
print(f"MSE = 1/4 * {sum(r * r for r in res):.0f} = {mse:.4f}")
print("negatives in targets:", [t for t in targ if t < 0],
      "| targets above 6:", [t for t in targ if t > 6])


# ---------------------------------------------------------------- Q3 graph
# f(x,y,z) = (xyz)^2 + exp(2xyz) + x^2 z^3 + ReLU(xy)
def f_true(x, y, z):
    return (x * y * z) ** 2 + math.exp(2 * x * y * z) + x ** 2 * z ** 3 + max(0.0, x * y)


def nodes(x, y, z):
    t1 = x * y
    t2 = t1 * z
    return {
        "t1=xy": t1,
        "t2=t1*z": t2,
        "t3=t2^2": t2 ** 2,
        "t4=2*t2": 2 * t2,
        "t5=exp(t4)": math.exp(2 * t2),
        "t6=x^2": x ** 2,
        "t7=z^3": z ** 3,
        "t8=t6*t7": x ** 2 * z ** 3,
        "t9=ReLU(t1)": max(0.0, t1),
    }


print("\n== Q3 computation graph ==")
for pt in [(2.0, -1.0, 3.0), (1.0, 1.0, 1.0)]:
    n = nodes(*pt)
    printed_sum = n["t3=t2^2"] + n["t5=exp(t4)"] + n["t6=x^2"] + n["t9=ReLU(t1)"]
    fixed_sum = n["t3=t2^2"] + n["t5=exp(t4)"] + n["t8=t6*t7"] + n["t9=ReLU(t1)"]
    print(f"at x,y,z={pt}")
    print("   " + ", ".join(f"{k}={v:.9g}" for k, v in n.items()))
    print(f"   f(x,y,z)                     = {f_true(*pt):.9g}")
    print(f"   graph sum t3+t5+t6+t9 (printed) = {printed_sum:.9g}")
    print(f"   graph sum t3+t5+t8+t9 (fixed)   = {fixed_sum:.9g}")
    print(f"   deficit t6 vs t8 = {n['t6=x^2'] - n['t8=t6*t7']:+.9g}")
print("at z = 1 the two sums agree because x^2 z^3 = x^2:")

# ---------------------------------------------------------------- Q4 gradient descent
def h(x, y, z):
    return 3 * x * y ** 2 * z ** 2 - 2 * x ** 2 + 6 * y ** 3 - math.sin(z) + math.exp(y * z)


def grad(x, y, z):
    return (
        3 * y ** 2 * z ** 2 - 4 * x,
        6 * x * y * z ** 2 + 18 * y ** 2 + z * math.exp(y * z),
        6 * x * y ** 2 * z - math.cos(z) + y * math.exp(y * z),
    )


def num_grad(x, y, z, eps=1e-6):
    return tuple(
        (h(*(v + eps if i == j else v for j, v in enumerate((x, y, z))))
         - h(*(v - eps if i == j else v for j, v in enumerate((x, y, z))))) / (2 * eps)
        for i in range(3)
    )


alpha = 0.1
p = (3.0, 1.0, 0.0)
print("\n== Q4 two gradient-descent steps ==")
print(f"h{p} = {h(*p):.6f}")
for step in (1, 2):
    g = grad(*p)
    gn = num_grad(*p)
    err = max(abs(a - b) for a, b in zip(g, gn))
    new = tuple(pi - alpha * gi for pi, gi in zip(p, g))
    print(f"step {step}: p = {tuple(round(v, 6) for v in p)}")
    print(f"   grad analytic   = ({g[0]:.6f}, {g[1]:.6f}, {g[2]:.6f})")
    print(f"   grad finite-diff= ({gn[0]:.6f}, {gn[1]:.6f}, {gn[2]:.6f})  max|diff| = {err:.2e}")
    print(f"   p - 0.1*grad    = ({new[0]:.6f}, {new[1]:.6f}, {new[2]:.6f})")
    print(f"   h(new)          = {h(*new):.6f}")
    p = new

print("\nsecond-step terms as the printed solution leaves them:")
print("   d/dx = 3*(-0.8)^2*0^2 - 4*4.2 = 0 - 16.8 = -16.8")
print("   d/dy = 6*4.2*(-0.8)*0^2 + 18*(-0.8)^2 + 0*exp(0) = 11.52")
print("   d/dz = 6*4.2*(-0.8)^2*0 - cos(0) + (-0.8)*exp(0) = -1.8")
print("   checks: 18*(-0.8)^2 = %.2f, -1 + (-0.8) = %.1f" % (18 * 0.8 ** 2, -1 - 0.8))
