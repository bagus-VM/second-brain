#!/usr/bin/env python3
"""Exercise sheet 6, Question 2: a 4-bit block cipher used in ECB and CBC mode.

The "cipher" is the substitution table printed on the sheet; there is no key
schedule. Blocks are 4-bit, so XOR is done on integers mod 16.
"""

# eK from the sheet: 0..15 -> 6,11,0,9,12,3,14,5,8,15,2,13,4,7,10,1
S = [6, 11, 0, 9, 12, 3, 14, 5, 8, 15, 2, 13, 4, 7, 10, 1]
INV = [0] * 16
for x, y in enumerate(S):
    INV[y] = x

PLAINTEXT = [1, 1, 4, 1]
IV = 0


def ecb_encrypt(blocks):
    return [S[b] for b in blocks]


def ecb_decrypt(blocks):
    return [INV[b] for b in blocks]


def cbc_encrypt(blocks, iv=IV, trace=False):
    out, prev = [], iv
    for p in blocks:
        x = p ^ prev
        c = S[x]
        if trace:
            print(f"  P={p:2d} ({p:04b}) XOR C_prev={prev:2d} ({prev:04b})"
                  f" -> x={x:2d} ({x:04b}) -> C={c:2d} ({c:04b})")
        out.append(c)
        prev = c
    return out


def cbc_decrypt(blocks, iv=IV, trace=False):
    out, prev = [], iv
    for c in blocks:
        x = INV[c]
        p = x ^ prev
        if trace:
            print(f"  C={c:2d} ({c:04b}) -> d(C)={x:2d} ({x:04b})"
                  f" XOR C_prev={prev:2d} ({prev:04b}) -> P={p:2d} ({p:04b})")
        out.append(p)
        prev = c
    return out


def show(label, blocks):
    print(f"{label:12s} " + "[" + ", ".join(f"{b:2d} ({b:04b})" for b in blocks) + "]")


print("substitution table eK:")
print("  x        " + " ".join(f"{x:3d}" for x in range(16)))
print("  eK(x)    " + " ".join(f"{y:3d}" for y in S))
assert sorted(S) == list(range(16)), "eK must be a permutation of 0..15"
print(f"eK is a permutation of 0..15: {sorted(S) == list(range(16))}")
print()

print(f"plaintext blocks: {PLAINTEXT}  IV = {IV}")
print()

ecb = ecb_encrypt(PLAINTEXT)
show("ECB ct", ecb)
print(f"ECB decrypt: {ecb_decrypt(ecb)}")
print()

print("CBC encryption:")
cbc = cbc_encrypt(PLAINTEXT, trace=True)
show("CBC ct", cbc)
print()

print("CBC decryption:")
rec = cbc_decrypt(cbc, trace=True)
show("recovered", rec)
print()

# self-check: both modes must round-trip, and CBC must differ from ECB here
assert ecb_decrypt(ecb) == PLAINTEXT
assert rec == PLAINTEXT
assert ecb != cbc
print(f"ECB round-trip ok: {ecb_decrypt(ecb) == PLAINTEXT}")
print(f"CBC round-trip ok: {rec == PLAINTEXT}")
print(f"ECB != CBC:        {ecb != cbc}")

# why ECB leaks: identical plaintext block -> identical ciphertext block
dup = [x for x in set(ecb) if ecb.count(x) > 1]
print(f"repeated ciphertext blocks in ECB: {dup} "
      f"(plaintext has three 1s: {PLAINTEXT.count(1)})")
print(f"repeated ciphertext blocks in CBC: {[x for x in set(cbc) if cbc.count(x) > 1]}")
