#!/usr/bin/env python3
"""Advanced IT Security, exercise 7: RSA arithmetic and the low-exponent attack."""
from math import gcd

# Q2(b): f(x) = x^3 mod 33
for x in (4, 5):
    print(f"f({x}) = {x}^3 mod 33 = {x**3} mod 33 = {pow(x, 3, 33)}")
assert pow(4, 3, 33) == 31
assert pow(5, 3, 33) == 26

# Q3: textbook RSA with p=11, q=17, e=7, m=42
p, q, e, m = 11, 17, 7, 42
n = p * q
phi = (p - 1) * (q - 1)
assert gcd(e, phi) == 1
d = pow(e, -1, phi)
c = pow(m, e, n)
recovered = pow(c, d, n)
print(f"n = {n}, phi = {phi}, d = {d}, e*d mod phi = {e*d % phi}")
print(f"public key = ({n}, {e}), private key = ({n}, {d})")
print(f"c = {m}^{e} mod {n} = {c}")
print(f"m' = {c}^{d} mod {n} = {recovered}")
assert (n, phi, d, c, recovered) == (187, 160, 23, 15, 42)

# Q5: n=187, e=3, c=27, with m^3 < n
n2, e2, c2 = 187, 3, 27
root = next(r for r in range(c2 + 1) if r ** 3 == c2)
assert root ** 3 < n2
print(f"m^3 = {c2}, m = {root}; no private key needed")
assert root == 3

# Official sheet-6 cross-check: classroom LCGs and both ECB/CBC instances.
for a, b, mod, expected in [
    (5, 3, 16, [13, 4, 7, 6, 1, 8, 11, 10]),
    (3, 5, 16, [11, 6, 7, 10, 3, 14, 15, 2]),
    (3, 5, 17, [11, 4, 0, 5, 3, 14, 13, 10]),
]:
    x, seq = 2, []
    for _ in range(8):
        x = (a * x + b) % mod
        seq.append(x)
    print(f"LCG ({a}x+{b}) mod {mod}: {seq}")
    assert seq == expected

perm = [6, 11, 0, 9, 12, 3, 14, 5, 8, 15, 2, 13, 4, 7, 10, 1]
inv = {v: k for k, v in enumerate(perm)}
def ecb(blocks):
    return [perm[b] for b in blocks]
def cbc(blocks, iv):
    out, prev = [], iv
    for b in blocks:
        prev = perm[b ^ prev]
        out.append(prev)
    return out
def cbc_dec(blocks, iv):
    out, prev = [], iv
    for c in blocks:
        out.append(inv[c] ^ prev)
        prev = c
    return out
for blocks, iv, expected_ecb, expected_cbc in [
    ([1, 1, 4, 1], 0, [11, 11, 12, 11], [11, 2, 14, 1]),
    ([2, 2, 5, 2], 3, [0, 0, 3, 0], [11, 15, 2, 6]),
]:
    got_ecb, got_cbc = ecb(blocks), cbc(blocks, iv)
    print(f"blocks={blocks} IV={iv}: ECB={got_ecb} CBC={got_cbc} dec={cbc_dec(got_cbc, iv)}")
    assert got_ecb == expected_ecb and got_cbc == expected_cbc
    assert cbc_dec(got_cbc, iv) == blocks
print("all exercise-7 and official-sheet-6 checks passed")