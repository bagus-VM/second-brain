---
title: "Advanced IT Security — Lecture 7: Authentication"
tags: [topic, advanced-it-security, semester-2, authentication, passwords]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-12-05
prerequisites: ["[[advanced-it-security-lecture-6]]", "[[authentication]]", "[[cryptographic-hash-functions]]"]
---

## One-line Summary

Authentication is proof of a claimed identity, and this lecture shows why the proof is usually the
weakest part of a system: human passwords are predictable, host addresses are spoofable, and even
a correct hash or activation protocol can be defeated by a bad implementation.

## Core Map

```text
Authentication (deck file 20261201_3_Authentication.pdf; agenda topic 3, teaching session 7)
├── Identity vs proof
│   ├── identification = presenting an identity
│   └── authentication = proving that the identity is used by its owner
├── The four factor classes
│   ├── what you know: PIN, password
│   ├── what you have: card, token, certificate
│   ├── what you are: physical features, habits
│   └── where you are: physical or virtual location
├── Address-based authentication
│   ├── Unix .rhosts (node, user) and /etc/hosts.equiv (trusted hosts)
│   ├── break one, break all; mutual-trust chains
│   ├── address spoofing
│   └── DECT "pairing" as the physical analogy
├── Password authentication
│   ├── Bell Labs 1979: 3289 passwords, 86% in weak categories
│   ├── storage: hash the password, compare hashes
│   ├── transmission: needs a security protocol
│   ├── dictionary attacks: guess, hash, precompute
│   └── 12-bit salt: 4096 variants of the same password
├── Unix password files
│   ├── /etc/passwd without shadow: hash visible in the account line
│   └── with shadow: '*' points to the separate shadow file
└── Web account activation
    ├── hash(password . username) stored, account inactive
    ├── activation URL carries hash(username . server secret)
    ├── activate.php recomputes and compares
    └── Passport .NET 2003: reset link sent to an attacker-chosen address
```

## Key Concepts at a Glance

| Page | What this lecture contributes |
|---|---|
| [[authentication]] (Semester 1) | The general identity-verification frame; this deck adds the fourth factor class, "where you are", and the identification/authentication distinction. |
| [[password-based-authentication]] | Hash storage, dictionary attacks, salt, shadow files and the web activation pattern. |
| [[address-based-authentication]] | `.rhosts`, `hosts.equiv`, transitive trust, spoofing and the DECT pairing analogy. |
| [[cryptographic-hash-functions]] | The pre-image resistance a password hash needs: the file must not reveal the password. |
| [[asymmetric-encryption]] (Semester 1) | The certificate-based answer to "how do clients know their server?". |
| [[security-relationship-model]] | Trust is a relationship between parties, not a property of a password. |

## Lecture Structure

Slides 1–2 define the problem. Identification presents an identity; authentication proves that the
identity is being used by the entity to which it was issued. Servers authenticate clients with
username/password, PKI certificates, challenge-response or synchronous authentication; clients
authenticate servers with PKI certificates.

Slide 3 gives the factor taxonomy: what you know (PINs, passwords), what you have (cards, tokens,
certificates), what you are (physical features, personal habits), and where you are (physical or
virtual location). Slide 4 is the location case: Unix `.rhosts` stores a node and user name,
`/etc/hosts.equiv` marks trusted hosts, and the threats are transitive trust ("break in one, break
in all", often mutual) and address spoofing. The physical comparison is DECT pairing, where
physical proximity is the enrolment channel.

Slide 5 tabulates the same idea from the U.S. National Computer Security Center TG-017
classification, in three columns and without the location factor slide 3 added: knowledge
(password or PIN, information about the user, secret answers to agreed questions), ownership (key
or certificate, a token that generates one-time passwords, a smart card) and characteristic
(fingerprint or hand geometry, iris pattern, voice). Slide 6 turns to human passwords and reports the Bell Labs study
by Morris and Thompson (1979) over 3289 passwords: 0.5% were a single
ASCII character, 2% two characters, 14% three characters, 14% four alphabetic letters, 21% five
same-case letters, 18% six lowercase letters, 15% dictionary words or names, and 14% "other,
possibly good passwords". The slide's headline is that 86% of users do not choose well.

Slides 7–11 give the standard countermeasures. Passwords must not be stored in clear: hash them
and compare hashes. They must not cross an untrusted network in clear: use a security protocol.
Neither measure helps if the password itself is weak. Dictionary attacks guess likely passwords,
hash them with the public hash function, and compare against the password file; the efficient
version precomputes the dictionary. The cure is policy enforcement plus **salt**. Unix salt is a
12-bit value (0…4095), usually derived from the clock and process ID; the system stores the salt
and `h(password + salt)`, so the same password has 4096 possible stored representations.

Slide 12 is blank in the text layer. Slides 13–15 show a PHP-style web registration flow: store
`hash($password . $username)` with the account inactive, mail an unpredictable activation URL
containing `hash($username . $secret)`, and let `activate.php` recompute the value before setting
`activated = 1`. Slide 17 is the 2003 Passport .NET vulnerability: a password-reset URL accepted
an attacker-supplied `prefem` address, so the reset mail for a victim account could be sent to the
attacker. The failure is not in the cryptography but in the binding between the account, the
reset request and the destination address.

## Exam-Relevant Points

1. **Identification is not authentication.** Presenting `root` is identification; proving that you
   are the entity entitled to use `root` is authentication.
2. **The four factor classes are know / have / are / where.** A certificate is "what you have";
   an IP address or a paired device is "where you are".
3. **Address-based trust fails in three ways:** one compromised trusted host compromises all that
   trust it, mutual trust makes the relation circular, and a source address can be spoofed.
4. **Hash storage protects the file, not the password.** A public hash and a stolen file still
   allow offline dictionary search.
5. **Salt defeats precomputation and hides password equality.** It does not make a weak password
   strong; it forces the attacker to hash each guess separately for each account.
6. **The web activation pattern is a capability check.** The secret must be server-only, the code
   must be unpredictable, and the account must stay inactive until the check succeeds.
7. **The Passport bug is an authorization/binding bug.** A reset token sent to an
   attacker-controlled address hands over the account regardless of how strong the hash is.

## Connections

- [[authentication]] — the Semester-1 concept page; this lecture is the password/location chapter
  it does not cover.
- [[password-based-authentication]] — the storage, salt and activation material in one page.
- [[address-based-authentication]] — the Unix trust files and the location factor.
- [[advanced-it-security-lecture-6]] — certificates and PKI, the answer to server authentication.
- [[advanced-it-security-exercise-7]] — the public-key exercise that follows this lecture.
- [[security-policy-mechanism-assurance]] — why a mechanism (hashing) is not a policy.

## Open Questions

- **Slides 5 and 12 had no text layer.** Slide 5 was read on 2026-12-05 — it is the NSC TG-017
  factor table transcribed above, not an unrecoverable figure. Slide 12 is genuinely empty apart
  from the header bar and footer, i.e. a section divider rather than lost content.
- **The 86% figure is a 1979 study of 3289 Bell Labs passwords.** The deck does not say how the
  categories map to modern password policies. The printed percentages sum to 98.5%, and the
  categories other than "other (possibly good passwords)" sum to 84.5%, not exactly 86%; the
  rounding or category definition behind the headline is not stated.
- **The salt description is historical Unix.** The deck does not discuss modern password hashing
  (bcrypt, scrypt, Argon2) or per-user random salts longer than 12 bits.
- **The PHP example is illustrative, not a recommended design.** It uses a fast hash and a
  deterministic activation code; the deck does not discuss password-hashing cost factors, token
  expiry or replay.