---
title: "Elliptic Curve Cryptography"
tags: [concept, advanced-it-security, semester-2, cryptography, public-key]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[asymmetric-encryption]]", "[[merkle-hellman-knapsack]]"]
---

## One-line Summary

An elliptic curve is a set of points that you can add together, and multiplying a point by a secret integer is easy while recovering that integer from the product is hard — so the same public-key designs as RSA and Diffie-Hellman get rebuilt on a much smaller number of bits.

## Core Intuition

RSA buys security with a big modulus: to get 128 bits of strength you need a 3072-bit `n`. Elliptic curves buy the same 128 bits from a 256-bit point. The reason is the shape of the hard problem. Factoring and ordinary discrete logarithms admit sub-exponential attacks (index calculus, number field sieve), so the key has to grow much faster than the security level. The elliptic-curve discrete logarithm has no comparable algorithm — the best generic attack, Pollard's rho, costs about `sqrt(n)` group operations, which is exponential in the bit length. No shortcut means no wasted bits.

The mechanism is deliberately boring: take a group, replace modular multiplication with point addition, and every protocol you already have (Diffie-Hellman, ElGamal, DSA) transfers mechanically. The deck states this as "cryptographic algorithms based on the discrete logarithm problem can be transformed into elliptic curve algorithms". ECC is not a new kind of cryptography; it is the old kind on a different group.

What makes the group work is the geometry. A line through two points of the curve meets it a third time; reflect that third point across the x-axis and you have the sum. Three points on a line therefore sum to zero, which is the deck's `P + Q + R = 0`. Addition is closed, associative, has an identity (the extra point at infinity, called `0`) and every point has an inverse (its mirror image) — exactly the group axioms, obtained for free from the picture.

## Formal Definition / Statement

**Curve.** Over a field `K`, an elliptic curve is the set of solutions of

    y^2 = x^3 + a x + b

together with a distinguished point at infinity `O` (the deck calls it `0`). For cryptography `K` is a finite field `F_p` (the deck's example is `y^2 = x^3 - x` over `F_89`, i.e. `a = -1`, `b = 0`).

**Group law (deck's formulation).** For `P = (x_P, y_P)` and `Q = (x_Q, y_Q)` with `x_P != x_Q`, let

    s := (y_P - y_Q) / (x_P - x_Q)

then `R = P + Q = (x_R, -y_R)` with

    x_R = s^2 - x_P - x_Q
    -y_R = y_P + s (x_R - x_P)

**Notation trap.** The deck writes the result as `(x_R, -y_R)` and then computes `-y_R`, not `y_R`. Read literally, the second coordinate of the sum is the negated value that appears on the right-hand side; it equals the textbook `y_R = s (x_P - x_R) - y_P`, because `y_P + s(x_R - x_P) = -[y_P + s(x_P - x_R)]`. Both readings give the same point; only the label differs.

**Scalar multiplication.** `2P = P + P`, `3P = P + P + P`, and in general `kP` by double-and-add. Doubling uses the same formula with `s := (3 x_P^2 + a) / (2 y_P)`.

**ECDLP.** Given `G` and `Y = kG`, find `k`. That is the whole security assumption.

**Provenance.** Proposed independently by Victor Miller and Neal Koblitz in the mid-1980s (Miller, *Use of elliptic curves in cryptography*, CRYPTO 85; Koblitz, *Elliptic curve cryptosystems*, Mathematics of Computation 48, 1987, pp. 203–209).

## Key Properties

- **Small keys, equal strength.** From NIST SP 800-57 Table 2 (not from the deck, quoted for the comparison): 128-bit security is a 3072-bit RSA modulus or a 256–383-bit curve; 256-bit security is 15360-bit RSA or a 512-bit curve.
- **Group order matters.** `kP` wraps around after the order of `P`; the order of the curve must be known and must have a large prime factor, or the log falls to Pohlig-Hellman on small subgroups.
- **Every DLP protocol transfers.** ECDH, ECDSA, ECMQV are the curve variants of DH, DSA, MQV. The deck's slide 44 lists ECC simply as "elliptic curve algorithms for smaller key sizes".
- **Addition is cheap, inversion is expensive.** One point addition costs a handful of field multiplications and one inversion; scalar multiplication costs `O(log k)` additions.
- **Curve choice is a trust decision.** The parameters `(p, a, b, G, order)` are part of the key; a curve with a hidden structure can leak the discrete log, the same failure mode as a backdoored RNG.
- **Quantum exposure.** Shor's algorithm solves ECDLP in polynomial time on a quantum computer, so ECC shares RSA's post-quantum problem — the deck only hints at this elsewhere ("algorithms based on the discrete logarithm problem").

## Worked Example

Computed here on the standard textbook curve `y^2 = x^3 + 2x + 2` over `F_17` (`a = 2`, `b = 2`), starting from `P = (5, 1)`, which is on the curve since `1 = 125 + 10 + 2 = 137 = 1 mod 17`.

**Doubling, `2P`.** Slope with the doubling rule:

    s = (3*5^2 + 2) / (2*1) = 77 / 2 = 9 * 9 = 81 = 13  (mod 17)

since `2^-1 = 9 mod 17`. Then

    x_R = 13^2 - 5 - 5 = 169 - 10 = 159 = 6  (mod 17)
    y_R = 13*(5 - 6) - 1 = -14 = 3  (mod 17)

so `2P = (6, 3)`. Check: `6^3 + 2*6 + 2 = 230 = 9 mod 17` and `3^2 = 9`. Correct.

**Addition, `3P = 2P + P`.** With `P = (5,1)` and `Q = (6,3)`, `s = (1 - 3)/(5 - 6) = 2`, so

    x_R = 4 - 5 - 6 = -7 = 10  (mod 17)
    y_R = 2*(5 - 10) - 1 = -11 = 6  (mod 17)

`3P = (10, 6)`, and `10^3 + 2*10 + 2 = 1022 = 2 mod 17`, `6^2 = 36 = 2 mod 17`. Correct.

Ascending the ladder costs one addition per step; descending from `(10, 6)` back to `k = 3` is the ECDLP, and on a real curve with a 256-bit `k` it is not available.

## Common Pitfalls

- **Sign error in the group law.** Using `y_R` where the deck's `-y_R` belongs mirrors the point and breaks every subsequent sum; the mirror is the group inverse, not the identity.
- **Using the addition formula where `x_P = x_Q`.** The slope divides by zero; that case is doubling (or `P + (-P) = O` if `y_P = -y_Q`).
- **Forgetting the point at infinity.** It is the identity, and it appears in real computations (e.g. `P + (-P)`), so implementations must carry it as a case.
- **Treating curve size as security size.** A 256-bit curve gives about 128-bit security because the best attack is `sqrt`-time. Writing "256-bit ECC = 256-bit security" is wrong by a factor of `2^128`.
- **Ignoring invalid-curve attacks.** If a peer sends a point not on your curve and you do arithmetic with it, the result leaks the private scalar one residue at a time. Validate that received points satisfy the curve equation.

## Connections

- [[merkle-hellman-knapsack]] — the previous public-key attempt in the same deck; both show that a hard problem alone is not enough, the *specific* problem must resist structure.
- [[asymmetric-encryption]] — the RSA/DH/DSA baseline whose key sizes ECC replaces.
- [[digital-signatures]] — ECDSA is DSA with point arithmetic, and its nonce requirement is what makes a weak RNG fatal.
- [[random-number-generator]] — the private scalar `k` and ECDSA's per-signature nonce both come from the RNG.
- [[advanced-it-security-lecture-6]] — the deck (slides 33–39) this page is built from.
- [[x509-certificate]] — where an ECDSA public key ends up, inside a certificate's `subjectPublicKeyInfo`.

## Open Questions

- The deck prints the group law but never the doubling case (`s = (3x^2 + a)/(2y)`); is it expected knowledge or was it on one of the image-only slides 38–39?
- Slides 38 and 39 are image-only (page numbers only, no text). Whatever they showed — likely curve parameter tables or key-size comparisons — is not in the ingested material.
- The deck gives no curve names (secp256r1, Curve25519, brainpool). Whether the exam asks for a specific recommended curve is not stated.
- Whether the course treats "ECC gives smaller keys" as sufficient justification, or expects the sub-exponential-versus-`sqrt` argument, is not stated in the material.
