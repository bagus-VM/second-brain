---
title: "Advanced IT Security — Lecture 6: Public-Key Cryptography, Signatures and PKI"
tags: [topic, advanced-it-security, semester-2, cryptography, public-key, pki]
course: "Advanced IT Security"
source_count: 2
status: current
last_updated: 2026-11-28
prerequisites: ["[[advanced-it-security-lecture-5]]", "[[digital-signatures]]", "[[pki]]"]
---

## One-line Summary

The PKI deck moves from "how do we avoid sharing a secret" to the machinery that makes public keys usable: knapsack as the failed attempt, elliptic curves as the efficient one, signatures as documents bound to verification keys, and certificates as keys bound to names by a CA — then spends the last third on why that binding keeps failing in practice.

## Source Situation: Two Exports, One Deck

`20261119_2_PKI.pdf` (17 pages) and `20261124_2_PKI.pdf` (44 pages) are **not** two versions of the same material. They are sequential parts of one deck whose slide numbers run 2 → 78:

| File | Slides present | Content |
|---|---|---|
| `20261119_2_PKI.pdf` | an unnumbered agenda slide, then 2–15, 17, 30 | public-key encryption, one-way and trapdoor functions, DLP, RSA (construction, correctness, pitfalls), NIST key-length table |
| `20261124_2_PKI.pdf` | 32–78, minus 51–53 | Merkle-Hellman, elliptic curves, PKI trade-offs, signatures, electronic signatures, certificates, X.509, life cycle, revocation, OCSP, validation, PKI incidents, conclusions |

**Verdict: 1124 does not supersede 1119 — it continues it.** The ranges are disjoint and the later file starts exactly where the earlier one stops (1119 ends on slide 30, 1124 opens on 32). Neither file repeats a slide from the other, so nothing is lost by treating them as one deck — and treating them as one deck is the only way to get the whole lecture, since 1119 alone has no PKI content and 1124 alone has no RSA.

**Extraction defects to read around:** the text layer loses all superscripts, so `x^e` extracts as `xe`, `2^34` as `234` and `φ(n)` as `f(n)`; `∈` extracts as `Î` or `®`; and the OCSP and padding details appear as run-together lines. Formulas quoted below are transcribed from the layout, not from the raw character stream.

**What both files are missing:** slide 1 (title), slide 16 (between the "pitfall" slides 15 and 17), slides 18–29 (a full block between the RSA pitfalls and the key-length summary — most plausibly RSA padding/PKCS#1 detail, but the text does not say), and slide 31 (between the key-length table and Merkle-Hellman). Slides 51–53 also drop out of the 1124 export between slide 50 (Certification Authorities) and 54 (Certificate data structure). Seven slides carry no content text (a page number or a caption only): 34, 38, 39, 60 (a Wikipedia PKI diagram), 63 (an example certificate), 74 (a pastebin URL) and 75 (empty).

## Core Map

```
Public-Key Cryptography (1119, slides 2–17, 30)
├── 2–4 Diffie–Hellman 1976; e_Kp public, d_Ks private
│     └── slide 4: "confidentiality of c relies upon authenticity of Kp"
├── 5–7 one-way functions (x^3 mod n), discrete exponentiation, trapdoors
├── 8–12 RSA: φ(n), Euler, d = e⁻¹ mod φ(n), correctness proof
├── 13–17 realism: PKCS#1, small-x brute force, 64-bit session key meet-in-the-middle,
│     homomorphism + chosen ciphertext
└── 30 NIST key-length equivalence table
PKI (1124, slides 32–78)
├── 32 Merkle–Hellman knapsack → [[merkle-hellman-knapsack]]
├── 33–39 elliptic curves, ECDLP → [[elliptic-curve-cryptography]]
├── 40 trade-offs: n parties need O(n) keys
├── 41–44 signatures; RSA/ElGamal/DSA/DH; reductions
├── 45–48 electronic signatures, misconceptions, non-repudiation
├── 49–58 certificates, CAs, data structure, X.509 → [[x509-certificate]]
├── 59–71 PKI components, life cycle, revocation, OCSP, validation
└── 72–78 trust, incidents, CRL drawbacks, conclusions
```

## Key Concepts at a Glance

| Page | One-line idea |
|------|---------------|
| [[x509-certificate]] | The signed record that binds a key to a subject, and the field-by-field reasons for its structure. |
| [[merkle-hellman-knapsack]] | The public-key scheme that was broken twice, with the bounty paid twice. |
| [[elliptic-curve-cryptography]] | The same hard problem on a different group, for a tenth of the key size. |
| [[pki]] | The Semester-1 framework page: CA, RA, CRL, OCSP, certificate handling at scale. |
| [[digital-signatures]] | The Semester-1 primitive page: KeyGen/Sign/Verify, EUF-CMA. |
| [[asymmetric-encryption]] | The RSA/Diffie–Hellman baseline whose key sizes and pitfalls slides 2–30 establish. |

## Public-Key Cryptography (slides 2–17, 30)

**The move (slides 2–4).** Diffie and Hellman, 1976: each party holds a public encryption key and a private decryption key; computing the private key from the public one must be computationally infeasible; the public key need not be secret "but it is also not necessarily known to everyone". Slide 4 is the sentence worth memorising: **the confidentiality of the ciphertext relies on the authenticity of the public key** — `1.) Kp`, `2.) c`. Confidentiality of the message is only as good as the assurance that the `Kp` you used belongs to the party you think it does. Everything from slide 45 onwards is an answer to that dependency.

**Hard problems (5–7).** A one-way function is easy to compute, infeasible to invert, exemplified by modular cube roots: `p = 48611`, `q = 53993`, `n = pq`, `f(x) = x^3 mod n`, with `f(2489991)` shown as `1981394214`. Both numbers recompute exactly (`n = 2624653723`; `2489991^3 mod n = 1981394214`). A trapdoor function adds the extra information that makes the inverse feasible — here `p` and `q`. Discrete exponentiation `h(x) = g^x mod p` gives the DLP; the deck notes it is "too slow for many applications", which is the same complaint that motivates elliptic curves later.

**RSA (8–12).** The construction: choose primes `p, q`; `n = pq`; random `e` with `1 < e < φ(n)` and `gcd(e, φ(n)) = 1`; `d = e^{-1} mod φ(n)`; `Kp = (n,e)`, `Ks = (n,d)`; encrypt `c = x^e mod n`, decrypt `x = c^d mod n`. Correctness is Euler's theorem: `e·d = k·φ(n) + 1`, so `x^{ed} = x·(x^{φ(n)})^k = x·1 = x mod n`. The deck's Euler example checks out: `φ(7) = 6`, `5^{-1} mod 7 = 5^5 mod 7 = 3`, and `5·3 = 15 = 1 mod 7`.

**Why textbook RSA is not used (13–17).** Four attacks, in increasing order of subtlety:

- *Small plaintext, small `e`.* If `x^e < n` there is no reduction, so the `e`-th root of `c` over the integers is the message.
- *Meet-in-the-middle on a 64-bit session key.* Assuming `x = x_1·x_2` with both factors below `2^34` (deck's probability: about 20%), build a table of `c/x_1^e` for `2^34` values and test `x_2^e` against it — "total attack time << `2^64`".
- *Homomorphism.* `RSA(m_1 m_2) = RSA(m_1)·RSA(m_2) mod n`, so with a decryption oracle that refuses only `c_m` the attacker submits `c_m·RSA(r)`, gets `m·r`, and multiplies by `r^{-1}`.
- *No integrity.* Nothing in the scheme detects modification, which is why real systems use PKCS#1 and, later, OAEP/PSS padding.

**Key lengths (30).** The deck's NIST table maps symmetric 64/80/128/256 bits to RSA 512/1024/3072/15360. Two observations: the slide omits the 112-bit row (RSA 2048) and the 192-bit row (RSA 7680) that NIST SP 800-57 Table 2 contains, and NIST's own table starts at "≤ 80 bits → 1024-bit RSA", so the 64/512 row is not a NIST equivalence (checked against SP 800-57 Pt.1 Rev.5, §5.6.1 — external to the deck).

## Signatures, Electronic Signatures, Non-Repudiation (41–48)

A digital signature protects "authenticity of documents signed by A", defined precisely as *a cryptographic mechanism for associating documents with verification keys*. A has a public verification key and a private signature key; a procedure is required for B to obtain an authentic copy of A's public key; and A must protect the signature key and ensure it is used only as intended. The three requirements map onto the three things that break: the mathematics, the key distribution, the key custody.

Public-key algorithms by purpose (44): encryption RSA, ElGamal; signatures RSA, DSA; key agreement Diffie-Hellman; elliptic-curve variants "for smaller key sizes". The reductions: RSA ≈ factoring, DSA ≈ DLP, DH ≈ DLP.

**Electronic signature vs digital signature (45–46).** A digital signature is mathematical evidence linking a document to a *public key*. An electronic signature is a security service associating documents with *legal persons*: "the link between a public key and a person has to be established by procedural means", and "this link can be recorded in a certificate". The deck's sharpest line: **certificates are not necessary for verifying digital signatures; verification keys are.** The certificate solves the legal-person problem, not the mathematical one. Slide 46 draws the consequence as a chain of four different trust mechanisms around one document: mathematics (signature ↔ verification key), procedures (certificate: key ↔ name/person), secure OS + physical security + procedures (signing device: private key), and procedures again (key container).

**Three misconceptions (47).**

1. *"Verification is decryption with the public key" (as stated in X.509).* The output of decrypt is a message; the output of verify is a Boolean. Conflating them produces implementations that "decrypt" a signature and check for structure.
2. *"A signature binds the signer A to the document."* Verification links the document to the *verification key*, not to a person. The person link is the certificate's job.
3. *"Digital signatures are legally binding."* Even where recognised by law, a signature does not guarantee "there is a court with jurisdiction".

**Non-repudiation (48).** The term exists to distinguish signatures from MACs: with a MAC the verifier holds the key and could have produced the tag, so the verifier cannot prove to a third party who created it. Calling signatures "irrefutable evidence" creates the false impression that they cannot be repudiated in court — and "the legal system does not have the concept of irrefutable evidence".

## Certificates, CAs and X.509 (49–63)

Kohnfelder's 1978 Bachelor's thesis turned the public directory into "a set of digitally signed data records containing a name and a public key" and coined *certificate*. Today's definition is broader: a signed document binding a subject (people, keys, names) to other information. CAs are just issuers; the application decides the technical and procedural trust requirements; TTP is used as a synonym.

The certificate's minimal content is four items (issuer DN, subject DN, subject public key, issuer signature) and the format is standardised so it can interoperate — X.509 (ISO/IEC 9594-8), PKIX (RFC 2459), PKCS. X.509 originally bound public keys — and before them, passwords — to X.500 distinguished names with directory write permissions. v1 (1988) was not extendable; v3 (1997) is. The v3 field list and critical-extension semantics are on [[x509-certificate]].

The certificate problems slide (55) is the honest summary of the whole second half: how do you issue, who issues, why trust the issuer, how do you revoke, how do you check validity, how do you protect the private key. Each of those became a PKI component and, later, an incident.

## PKI: Components, Life Cycle, Revocation, Validation (56–71)

**Components (59).** Certificates; CA; RA; CRLs; directory service (e.g. LDAP); validation service; and policies — Certificate Policy (CP: what participants must do) and Certification Practice Statement (CPS: procedures and controls that meet those requirements), per RFC 3647.

**Life cycle (64–68).** "Key ≠ identity." Three phases: initialization (generation and issuance), active (usage), cancellation. Initialization is registration via RA, identity verification per policy, key-pair generation, certificate creation and delivery. Key-pair generation location is a security decision, not a convenience: RA, CA, owner, or a trusted third party — and **only owner-generation provides non-repudiation**, because a key generated by the CA could have been generated twice. The deck notes this was once forced by weak smart cards and "today, usually no longer a problem". The dual key-pair model separates encryption keys from signature keys, since only the latter need non-repudiation and only the former may need key escrow.

Cancellation splits into natural expiry and **revocation** (termination before expiry), needed when the private key is compromised or when "a fact the certificate vouches for no longer is valid".

**Revocation channels (69–70).** CRLs are distributed periodically or on demand and "make sense if on-line checks are not possible or too expensive". Where online checks are feasible, OCSP answers per-certificate; the German signature infrastructure uses positive lists. The OCSP flow is seven steps: both parties have certificates from Ivan; Alice sends hers with a transaction; Bob builds an OCSP request containing a *fingerprint of Alice's public key* and sends it to Ivan; Ivan's responder looks up the status in the CA database; it returns a signed response; Bob verifies the signature (he has Ivan's key) and checks the response is recent; the transaction completes. Note the two things Bob must check beyond "good": the signature and the freshness — an unsigned or stale "good" is worthless.

**Validation (71), six checks.** Integrity (signature); a valid certification path to a trusted CA; current time within validity; not revoked; use consistent with policy; issued for the right entity. The last two are what non-browser software skips.

## Security Issues with PKIs (72–78)

**Who do you have to trust?** The CA itself, every entity with certifying authority on the verification path, and the software on your own computer — which "might install new CA certificates" and "might manipulate hostname → IP mapping".

**Incidents the deck names.** Erroneous VeriSign-issued certificates (MS01-017); DigiNotar, "now bankrupt"; the Comodo CA hacker's pastebin message; and Flame, which used a chosen-prefix collision on MD5 inside a code-signing certificate.

**The structural problem.** "Mistakes do happen => need mechanism to fix mistakes" — and the fix, the CRL, has three practical drawbacks: a CRL check is needed before any verification, the CRL database must be online, and the CRL is a central point of failure. Every design decision in this area trades a single point of trust for a single point of failure.

**The implementation problem.** The deck cites *The Most Dangerous Code in the World: Validating SSL Certificates in Non-Browser Software* and a report that encryption was found insufficient in many Android apps: the CA system is not the weakest link if the client does not check the chain at all.

**Conclusions (78).** Crypto algorithms are not provably secure — "If it's provably secure, it probably isn't" (Lars Knudsen) — but they are practically very secure, *unless* you invent your own algorithms or implement simplified textbook versions. Crypto gives no more security than the keys used (key management is a frequent source of problems; Robert Morris Sr.: "The Enigma never was broken"), and no more security than the end system it runs on.

## What This Deck Adds Over the Existing Pages

[[pki]] and [[digital-signatures]] (Semester 1) cover the framework and the primitive from an IoT angle. This deck adds:

- **The requirement behind the machinery.** Slide 4's "confidentiality relies on authenticity of `Kp`" and slide 41's "a procedure is required for B to get an authentic copy of A's public key" — the certificate is an answer to a dependency, not a decoration.
- **The digital/electronic distinction and the three misconceptions.** Neither Semester-1 page draws the line between mathematical evidence and legal-person binding, and neither lists the "verification is decryption" error.
- **The n-key argument.** One key pair per principal gives `O(n)` keys instead of the `n(n-1)/2` pairs a symmetric deployment needs — the deck prints the `O(n)` and leaves the comparison to the reader (computed: 6 parties → 6 key pairs vs 15 symmetric keys).
- **The failure history.** VeriSign, DigiNotar, Comodo, Flame as a sequence rather than a warning, plus the CRL's three operational drawbacks.
- **The life-cycle argument that only owner-generated keys give non-repudiation**, which is a legal requirement expressed as an engineering constraint.

## Exam-Relevant Points

1. State the public-key dependency: confidentiality of the ciphertext depends on authenticity of the public key (slide 4).
2. Derive RSA correctness from Euler's theorem, and name the four textbook pitfalls (small `x`, meet-in-the-middle on small keys, homomorphism, no integrity).
3. Explain why `n` parties need `O(n)` keys with public key and `n(n-1)/2` with symmetric keys.
4. Distinguish digital from electronic signatures, and state that certificates are not needed to verify a signature — verification keys are.
5. Refute the three misconceptions, especially "verification is decryption".
6. Define non-repudiation by contrast with MACs: the verifier of a MAC holds the key and could have produced it.
7. List the four minimal certificate fields, the v3 fields, and the critical-extension rule (unprocessable critical ⇒ reject).
8. Give the six validation checks and the seven OCSP steps, including signature and freshness checks on the response.
9. Explain why owner-side key generation is required for non-repudiation, and what the dual key-pair model separates.
10. Quote the CRL drawbacks and explain the trust problem: CA, every entity on the path, and your own software.

## Connections

- [[advanced-it-security-lecture-5]] — the preceding deck: keys, Kerckhoffs, key management, and the observation that symmetric key distribution is the problem this deck solves.
- [[x509-certificate]], [[merkle-hellman-knapsack]], [[elliptic-curve-cryptography]] — the three concept pages built from this deck.
- [[pki]], [[digital-signatures]], [[asymmetric-encryption]] — the Semester-1 pages holding the framework, the primitive and the RSA/DH baseline; see "What This Deck Adds" above for the delta.
- [[key-management-lifecycle]] — where the deck's life-cycle phases (initialization, active, cancellation) sit next to generation, storage and destruction.
- [[cryptographic-hash-functions]] — the Flame incident is a hash-collision attack inside a certificate, so the hash is part of the PKI attack surface.
- [[mdc-vs-mac]] — the MAC-versus-signature distinction that the non-repudiation slide formalises.
- [[random-number-generator]] — RSA primes and signature nonces come from the RNG; a weak generator defeats every reduction in this deck.

## Open Questions

- **Slides 18–29 and 31 are in neither export.** What sat between the RSA pitfalls and the key-length table, and between the key-length table and Merkle-Hellman, is not stated in the ingested material.
- **Slides 51–53 are absent from the 1124 export** — the numbering jumps from 50 (Certification Authorities) to 54 (Certificate data structure), so any CA-hierarchy or trust-anchor detail is missing.
- **Seven slides are image-only:** 34, 38, 39, 60 (PKI diagram from Wikipedia), 63 (example certificate), 74, 75. The curve plots and the worked certificate are therefore unavailable.
- **The key-length table's provenance is unclear.** The slide says "NIST" but its 64/512 row does not appear in NIST SP 800-57 Table 2, and its 112→2048 and 192→7680 rows are missing. Whether the slide predates the current table or was simplified is not stated.
- **No exam-format statement.** The deck gives no indication of whether signature schemes must be described formally (KeyGen/Sign/Verify) or only in the deck's own prose.
