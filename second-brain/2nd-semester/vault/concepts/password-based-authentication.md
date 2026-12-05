---
title: "Password-Based Authentication"
tags: [concept, advanced-it-security, semester-2, authentication, passwords]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[authentication]]", "[[cryptographic-hash-functions]]"]
---

## One-line Summary

Password authentication verifies a shared secret, and its security depends less on the hash
function than on password entropy, salted storage, and a protocol that never exposes the password
or a reusable reset token.

## Core Intuition

A password is a low-entropy secret that a human can remember. That single fact drives the whole
design. The verifier must store something that lets it check the password but does not let an
attacker recover it; the network must carry a proof without exposing the secret; and the system
must assume that users choose from a small, predictable set.

The 1979 Bell Labs study quoted in the lecture is the empirical basis: of 3289 passwords, the
large majority fell into short or dictionary-based categories. Hashing does not change that. A
fast hash of a weak password is still a weak password, and a stolen hash file turns password
guessing into an offline computation.

Salt is the standard repair for the storage side. The system stores a per-account random value
`s` and `h(password ‖ s)`. Two users with the same password get different stored values, and an
attacker cannot precompute one dictionary and match it against the whole file. The salt is not
secret; its job is to make each guess account-specific.

## Formal Definition / Statement

A password-verification scheme has three operations:

- **Enrolment:** choose a salt `s`, compute `v = h(pw ‖ s)`, store `(account, s, v)`.
- **Verification:** on input `pw'`, recompute `h(pw' ‖ s)` and compare with `v`.
- **Transmission:** send the password only inside a protocol that protects it from eavesdropping
  and replay, or send a challenge-response proof instead.

The hash must be pre-image resistant: given `v` and `s`, finding a password that hashes to `v`
must be as hard as the password entropy allows. The scheme is only as strong as the password
space, because an attacker with the file can always hash guesses offline.

The lecture's historical Unix parameters are a 12-bit salt (0…4095), stored next to the hash, and
`h(password + salt)` as the stored value. With shadow passwords, `/etc/passwd` contains `*` in
the password field and the hash lives in a separately protected file.

## Key Properties

- **Hashing protects storage, not the password choice.** A dictionary attack computes
  `h(guess ‖ s)` for each candidate and compares.
- **Salt defeats precomputation and hides equality.** The same password has 4096 possible stored
  forms under a 12-bit salt; a precomputed table must be rebuilt per salt.
- **Salt is not a secret and not a substitute for entropy.** It raises the attacker's per-account
  cost; it does not make `password` a good password.
- **Transmission needs its own protection.** A perfect hash file does not stop network sniffing or
  replay; that is the job of the security protocol.
- **Fast hashes are the wrong tool for passwords.** The lecture's `h` is abstract; modern systems
  deliberately use expensive, memory-hard password hashes.
- **Reset and activation tokens are credentials.** They must be unpredictable, bound to the
  account, and validated before the account state changes.

## Worked Example

The lecture's web-registration flow stores

```
$encryptedpass = hash($password . $username);
INSERT INTO users (..., activated) VALUES (..., 0);
```

and sends an activation URL containing

```
$actcode = hash($username . $secret);
activate.php?user=$username&code=$actcode
```

`activate.php` looks up the user, rejects an already-active account, recomputes
`hash($user . $secret)`, and sets `activated = 1` only if the code matches. The properties that
make this work are: the account starts inactive, `$secret` is server-only, the code is not
guessable from the username alone, and the comparison happens server-side.

The 2003 Passport .NET failure shows the complementary requirement. A reset URL accepted an
attacker-supplied `prefem` address, so the reset message for a victim account was sent to the
attacker. The hash and the account lookup can both be correct while the **binding** between the
reset request and the destination is wrong.

## Common Pitfalls

- **"We hash passwords, so we are safe."** Against a stolen file this only moves the attack to
  offline guessing; against a weak password it changes almost nothing.
- **Using one global salt or no salt.** Equal passwords remain visibly equal, and one precomputed
  table covers every account.
- **Treating the salt as secret.** It is stored with the hash by design; its value is
  randomness, not confidentiality.
- **Using a fast general-purpose hash.** It lets an attacker test billions of guesses per second.
- **Sending the password itself for verification.** The verifier needs a comparison value, not a
  reusable cleartext credential; challenge-response or a protected channel avoids exposing it.
- **Forgetting the reset path.** A strong login is irrelevant if account recovery sends a valid
  token to an attacker-chosen address.

## Connections

- [[authentication]] — the general identity-verification frame and the know/have/are factor types.
- [[address-based-authentication]] — the location factor, which fails differently but just as
  badly when treated as proof.
- [[cryptographic-hash-functions]] — pre-image resistance, the property the storage scheme needs.
- [[security-policy-mechanism-assurance]] — a hash is a mechanism; password policy and recovery
  policy are separate decisions.
- [[advanced-it-security-lecture-7]] — the lecture's password study, salt and activation example.
- [[advanced-it-security-lecture-6]] — the certificate-based alternative for server and client
  authentication.

## Open Questions

- **The deck's salt is 12 bits.** It does not discuss modern per-user salt lengths or the
  password-hashing cost parameters that dominate real deployments.
- **The activation code is deterministic.** The deck does not discuss expiry, single use, or
  binding the token to the session that requested it.
- **No password policy is specified beyond "comply to policies".** Length, blocklists and rate
  limiting are not in the ingested material.