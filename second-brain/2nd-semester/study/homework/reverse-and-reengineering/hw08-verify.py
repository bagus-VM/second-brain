#!/usr/bin/env python3
"""Homework 8 checks: CFA token sets, lattice bounds, and sign-analysis fixpoint."""
from itertools import product

# --- Q1: control-flow analysis with function pointers -----------------------
# Tokens are function names; every other expression is a set variable.
names = ["f", "g", "main", "y", "z", "x", "a", "C1", "C2", "C3", "xplus1"]
S = {n: set() for n in names}
S["f"] = {"f"}
S["g"] = {"g"}
S["main"] = {"main"}

rounds = 0
while True:
    rounds += 1
    old = {n: set(v) for n, v in S.items()}

    # main: return f(g, f(g, a))
    S["y"] |= S["g"]                 # both direct calls pass g as first argument
    S["z"] |= S["a"] | S["C2"]       # second argument of inner / outer call
    S["C2"] |= S["C1"]               # return of inner f call
    S["C3"] |= S["C1"]               # return of outer f call

    # computed call (y)(z): one conditional constraint per possible callee
    if "f" in S["y"]:
        S["z"] |= S["z"]             # argument to f's z formal (trivial here)
        S["C1"] |= S["C1"]           # f's body returns (y)(z)
    if "g" in S["y"]:
        S["x"] |= S["z"]             # argument to g's x formal
        S["C1"] |= S["xplus1"]       # g returns x+1
    if "main" in S["y"]:
        S["a"] |= S["z"]
        S["C1"] |= S["C3"]

    if S == old:
        break

print("Q1 CFA least solution after", rounds, "rounds")
for n in names:
    print(f"  [[{n}]] = {{{', '.join(sorted(S[n]))}}}")
print("  direct call targets: f, f")
print("  computed (y)(z) targets:", sorted(S["y"]))
assert S["y"] == {"g"}
assert all(S[n] == set() for n in ["z", "x", "a", "C1", "C2", "C3", "xplus1"])

# --- Q2: lattice bounds ------------------------------------------------------
A = {1, 2, 3, 4}
X = {frozenset({1, 2}), frozenset({2, 3})}
join = frozenset().union(*X)
meet = frozenset.intersection(*X)
print("Q2 powerset: join =", sorted(join), "meet =", sorted(meet))
assert join == frozenset({1, 2, 3}) and meet == frozenset({2})
for k in (0, 1, 7):
    vals = [(x, y) for x in range(k + 1) for y in range(k + 1)]
    assert all(max(x, y) in range(k + 1) and min(x, y) in range(k + 1) for x, y in vals)
print("Q2 N_k: x join y = max(x,y), x meet y = min(x,y), bottom 0, top k")

# --- Q3: sign analysis -------------------------------------------------------
BOT = frozenset()                       # no value / unreachable
PLUS = frozenset({"+"})
MINUS = frozenset({"-"})
ZERO = frozenset({"0"})
TOP = frozenset({"+", "-", "0"})

def join(*xs):
    out = frozenset()
    for x in xs:
        out = out | x
    return out

def add(a, b):
    if not a or not b:
        return BOT
    table = {
        ("+", "+"): PLUS, ("+", "0"): PLUS, ("0", "+"): PLUS,
        ("-", "-"): MINUS, ("-", "0"): MINUS, ("0", "-"): MINUS,
        ("0", "0"): ZERO,
        ("+", "-"): TOP, ("-", "+"): TOP,
    }
    out = frozenset()
    for x, y in product(a, b):
        out |= table.get((x, y), TOP)
    return out

def neg(a):
    return frozenset({"+": "-", "-": "+", "0": "0"}[x] for x in a)

def sub(a, b):
    return add(a, neg(b))

def show(state):
    return "(" + ", ".join(f"{v}:{''.join(sorted(state[v])) or '⊥'}" for v in ("x", "y", "i")) + ")"

# Nodes: 1 var, 2 x=2, 3 y=-3, 4 i=-3, 5 loop test, 6 x=x-i,
#        7 y=y+i, 8 i=i+1, 9 exit.
Xn = {n: {"x": BOT, "y": BOT, "i": BOT} for n in range(1, 10)}
dep = {1: {2}, 2: {3}, 3: {4}, 4: {5}, 5: {6, 9}, 6: {7}, 7: {8}, 8: {5}, 9: set()}
W = list(range(1, 10))
iteration = 0
print("Q3 sign-analysis worklist")
while W:
    n = W.pop(0)
    iteration += 1
    old = dict(Xn[n])
    if n == 1:
        new = {"x": BOT, "y": BOT, "i": BOT}
    elif n == 2:
        new = dict(Xn[1]); new["x"] = PLUS
    elif n == 3:
        new = dict(Xn[2]); new["y"] = MINUS
    elif n == 4:
        new = dict(Xn[3]); new["i"] = MINUS
    elif n == 5:
        new = {v: join(Xn[4][v], Xn[8][v]) for v in ("x", "y", "i")}
    elif n == 6:
        new = dict(Xn[5]); new["x"] = sub(Xn[5]["x"], Xn[5]["i"])
    elif n == 7:
        new = dict(Xn[6]); new["y"] = add(Xn[6]["y"], Xn[6]["i"])
    elif n == 8:
        new = dict(Xn[7]); new["i"] = add(Xn[7]["i"], PLUS)
    else:
        new = dict(Xn[5])
    Xn[n] = new
    if new != old:
        for m in sorted(dep[n]):
            if m not in W:
                W.append(m)
    print(f"  step {iteration:2d} node {n}: {show(new)}  worklist {W}")

print("Q3 final states")
for n in range(1, 10):
    print(f"  X{n} = {show(Xn[n])}")
assert Xn[2] == {"x": PLUS, "y": BOT, "i": BOT}
assert Xn[3] == {"x": PLUS, "y": MINUS, "i": BOT}
assert Xn[4] == {"x": PLUS, "y": MINUS, "i": MINUS}
assert Xn[5] == {"x": TOP, "y": TOP, "i": TOP}
assert Xn[9] == {"x": TOP, "y": TOP, "i": TOP}
print("all homework-8 assertions passed")