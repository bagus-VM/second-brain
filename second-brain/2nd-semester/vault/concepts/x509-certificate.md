---
title: "X.509 Certificate Structure"
tags: [concept, advanced-it-security, semester-2, cryptography, pki]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-11-28
prerequisites: ["[[digital-signatures]]", "[[pki]]"]
---

## One-line Summary

An X.509 certificate is a signed data record saying "this public key belongs to this subject", and every field in it exists either to identify who signed it, who it is for, how long it is valid, or what extra semantics an application must enforce.

## Core Intuition

Public-key cryptography has an unsolved dependency: to verify a signature you need the signer's public key, and a public key you received over the network is just bits. The certificate is the packaging that closes the loop — someone you already trust signs the key together with a claim about its owner, so the key arrives with a statement about who it belongs to and who vouches for it.

Kohnfelder's 1978 Bachelor's thesis idea is exactly this: implement the public directory as a set of *digitally signed* records of names and keys, so the directory does not have to be trusted to be available or honest. The deck's modern generalisation is deliberately broader: a certificate binds a *subject* to *other information*, and the subject need not be a person — it can be a key, a name, a device, a role.

Everything else in X.509 is administrivia that has real security consequences: a serial number so the certificate can be named in a revocation list, a validity period so it expires on its own, an issuer name so the verifier knows which key to check the signature with, and extensions so that v3 could add policy without breaking v1 parsers. The version history is the design lesson: v1 (1988) was not extendable, and every later need had to be squeezed into v3 (1997), which is why "X.509 is the standard standard" and why path building became a research topic (RFC 4158).

## Formal Definition / Statement

**Minimal content (deck, slide 54).** A certificate contains at least:

- issuer identification (Distinguished Name)
- subject identification (Distinguished Name)
- subject public key
- issuer digital signature

**Definitions (deck, slide 61).**

- *User certificate* (public key certificate): "the public key of a user, together with some information, rendered unforgeable by encipherment with the secret key of the certification authority which issued it".
- *Attribute certificate*: a set of attributes of a user plus other information, signed under the CA's private key.

**X.509v3 fields (deck, slide 62).**

    version (v3)
    serial number
    signature algorithm id
    issuer name
    validity period
    subject name
    subject public key info
    issuer unique identifier
    subject unique identifier
    extensions

**Extensions.** Each is a triple `extensionID`, `critical: YES/NO`, `extensionValue`. Critical semantics: if a verifier cannot process a critical extension, it *must* reject the certificate. Critical extensions are also the mechanism for standardising policy.

**Standards.** X.509 = ISO/IEC 9594-8; PKIX = RFC 2459; plus PKCS. X.509v1 defined 1988 ("not extendable"), v3 defined 1997 ("superior, extensible"). Path building is specified in RFC 4158, with hierarchical, multi-root, mesh and bridge structures.

## Key Properties

- **Self-describing but not self-trusting.** The certificate names its issuer; it does not prove the issuer is trusted. Trust comes from the verifier's own store.
- **The signature covers everything except itself.** Changing any field invalidates the issuer's signature — which is why revocation cannot be done by editing the certificate and needs a separate channel (CRL/OCSP).
- **Validity is a time interval, not a promise.** `notBefore`/`notAfter` is enforced by the verifier's clock, so a wrong clock is a validation failure.
- **Criticality is fail-closed.** An unknown critical extension must cause rejection; unknown non-critical extensions may be ignored. This is the only forward-compatible extension rule that is also safe.
- **Names are X.500 Distinguished Names.** Sequenced RDNs (`C=DE, O=University of Passau, CN=...`), a legacy of the directory world, not a human-friendly identifier.
- **Attribute certificates carry authorisation, not identity.** Same signature mechanism, different payload: roles and permissions instead of a key.

## Worked Example

Schematic walkthrough (constructed for this page, not a certificate from `raw/`; slide 63's "Example: Certificate" is image-only).

A server presents a chain: leaf `CN=shop.example` issued by `CN=Example Intermediate CA`, whose certificate is issued by `CN=Example Root CA`. The client's trust store contains only the root.

1. **Integrity.** Verify the signature on the leaf with the intermediate's public key, and the signature on the intermediate with the root's key. Both must hold; a single altered byte in `subject public key info` breaks the first check.
2. **Path.** The chain terminates in a self-signed root that is in the store. Under the original X.509 model one trusted root is enough for the whole hierarchical tree; with v3 and cross-signing (mesh/bridges) the builder may have to explore several paths, and loops and dead ends are normal.
3. **Time.** The current time must lie inside both certificates' validity periods. A leaf that expired yesterday fails even with a perfect signature.
4. **Revocation.** Neither certificate may appear on a CRL, or the OCSP responder must answer `good` for both. This is the step that has to happen *before* the other checks are trusted, which is why the deck lists CRL checking as a practical drawback ("CRL check is needed before any verification", "CRL database must be online").
5. **Policy.** If the leaf carries a critical extension the client does not implement, the certificate must be rejected. If the policy requires a specific CP/CPS, the chain must satisfy it.
6. **Entity.** The certificate must have been issued *for* the entity being talked to — a valid `CN` for a different host is a failed check even though steps 1–5 passed.

Step 6 is where real-world breakage lives: the deck cites *The Most Dangerous Code in the World* (validating SSL certificates in non-browser software), i.e. code that did steps 1–3 and skipped 4 and 6.

## Common Pitfalls

- **Confusing "signed by a CA" with "trusted".** Any compromised or careless CA can issue a valid certificate for any name; the deck's DigiNotar and Comodo entries are exactly this failure, not a break of the signature scheme.
- **Ignoring criticality.** Accepting a certificate with an unprocessed critical extension silently disables a security control the issuer considered mandatory.
- **Checking the signature and forgetting the name.** The classic non-browser-software bug: valid chain, wrong host.
- **Treating revocation as optional.** Without CRL or OCSP, a stolen private key works until `notAfter`.
- **Assuming v1 certificates are safe because they are simple.** They cannot carry the constraints (basicConstraints, nameConstraints, EKU) that stop a leaf from acting as a CA.
- **Reading "rendered unforgeable by encipherment" as encryption.** Verification is a signature check, not decryption with the public key — the deck's own "digital signature misconceptions" slide.

## Connections

- [[pki]] — the Semester-1 page for the framework (CA, RA, CRL, OCSP) that this certificate format plugs into.
- [[digital-signatures]] — the primitive that makes the record unforgeable; the certificate is a signature over a structured message.
- [[advanced-it-security-lecture-6]] — slides 54, 61–63 of the deck; slides 51–53 (between the data-structure slide and the problems slide) are absent from both exports.
- [[elliptic-curve-cryptography]] — where the `subjectPublicKeyInfo` contents come from when the key is an EC key.
- [[cryptographic-hash-functions]] — the signature is over a hash of the `tbsCertificate`, so hash collisions become certificate forgeries (the deck's Flame/MD5 entry).

## Open Questions

- Slides 51–53 are missing from both PDF exports (the numbering jumps from 50 to 54), so whatever the deck showed between the CA slide and the certificate data structure is not in the ingested material.
- Slide 63 ("Example: Certificate") is image-only, so the course's own worked certificate is not available — the example above is constructed.
- The deck lists `issuerUniqueID` and `subjectUniqueID` without saying they are deprecated in practice; whether the exam expects them is not stated.
- Whether the course expects the ASN.1/DER encoding or only the field list is not stated in the ingested material.
