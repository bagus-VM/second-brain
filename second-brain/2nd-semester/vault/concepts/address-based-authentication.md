---
title: "Address-Based Authentication"
tags: [concept, advanced-it-security, semester-2, authentication, network-security]
course: "Advanced IT Security"
source_count: 1
status: current
last_updated: 2026-12-04
prerequisites: ["[[authentication]]", "[[security-relationship-model]]"]
---

## One-line Summary

Address-based authentication treats a network location as proof of identity, and it fails whenever
the address can be spoofed or the trust relationship extends further than the administrator
intended.

## Core Intuition

The factor "where you are" is attractive because it is invisible: if a request comes from a trusted
host, accept it. Unix made this concrete with `.rhosts` and `/etc/hosts.equiv`. A user's `.rhosts`
file lists `(host, user)` pairs that may act as that user; `hosts.equiv` lists hosts whose users are
treated as equivalent to local users.

The security argument is only as strong as the network's ability to guarantee the source address
and the administrator's ability to bound the trust relation. Both fail in practice. Addresses can
be spoofed, and trust is transitive in effect even when the configuration looks pairwise: if A
trusts B and B trusts A, compromising one gives the attacker the other; if B also trusts C, the
compromise propagates.

The physical analogy in the lecture is DECT pairing. A handset and base station establish a
relationship through a deliberate local action. The pairing event, not the radio address, is the
root of trust. Virtual location needs the same kind of enrolment step; an IP address alone is not
one.

## Formal Definition / Statement

Address-based authentication is a policy of the form

```
allow(principal p, resource r) if source_address(p) ∈ Trusted(r)
```

where `Trusted(r)` is a set of host identities, optionally refined by user name. The policy is
secure only under three assumptions:

1. **Address integrity:** the claimed source address is the actual origin of the request.
2. **Trust-boundary integrity:** every host in `Trusted(r)` applies the same authentication
   standard as `r`.
3. **Non-transitivity:** trust granted to a host does not silently extend to every host that host
   trusts.

The Unix files instantiate this model. `.rhosts` is per user and names host/user pairs;
`/etc/hosts.equiv` is system-wide and names trusted hosts. Both are consulted by the remote-login
family of services, and neither performs a cryptographic proof of the claimed host identity.

## Key Properties

- **The credential is the address.** Anyone who can make packets appear to come from a trusted
  address inherits the trust.
- **Trust is a relation, not a host property.** A trusts B is a statement about A's policy; it
  says nothing about B's own trust decisions.
- **Compromise propagates along trust edges.** "Break in one, break in all" is the operational
  consequence of a connected trust graph.
- **Mutual trust is especially dangerous.** A trusts B and B trusts A means the security of the
  pair is the security of the weaker member.
- **Physical location can be a real enrolment channel.** DECT pairing uses proximity and a user
  action; the resulting key, not the location, is what authenticates later.
- **Address checks are not user authentication.** A trusted host can have many users, and a
  compromised host can speak for all of them.

## Worked Example

Suppose host `A` lists `B` in `/etc/hosts.equiv`, and `B` lists `A` in its own file. A user on
either host can log into the other without a password. This is convenient until `B` is
compromised: the attacker can now log into `A` as any equivalent user, and `A`'s trust in `B`
makes the login look legitimate. If `C` trusts `B` as well, the attacker reaches `C` without ever
touching `C`'s configuration.

The attack has two independent variants:

- **Compromise propagation:** use `B`'s legitimate trust to enter `A`.
- **Spoofing:** forge `B`'s address in a request to `A`, so no compromise of `B` is needed.

The first defeats the trust-boundary assumption; the second defeats address integrity. The
configuration is identical in both cases, which is why address-based authentication is not a
substitute for a cryptographic proof.

## Common Pitfalls

- **Assuming a private network makes addresses unspoofable.** Insider hosts, compromised routers
  and misconfigured tunnels all break that assumption.
- **Reading `.rhosts` as a local convenience.** It is a delegation of the user's identity to
  another host's authentication decisions.
- **Forgetting the return direction.** Administrators often audit who they trust, not who trusts
  them, so a permissive peer can expose them.
- **Confusing location with identity.** "From the server room" or "from the paired base station"
  is evidence about a channel, not proof of the principal.
- **Leaving trust files after decommissioning.** A stale entry is a live credential for whoever
  acquires the old address.

## Connections

- [[authentication]] — the general frame; "where you are" is the factor this page develops.
- [[password-based-authentication]] — the "what you know" factor, with its own failure modes.
- [[security-relationship-model]] — trust as an explicit relationship between principals.
- [[gsm-security-political-constraints]] — a different setting where location and identity are
  deliberately separated.
- [[advanced-it-security-lecture-7]] — the source of the Unix and DECT examples.

## Open Questions

- **The deck does not name a replacement for `.rhosts`.** SSH host keys and certificate-based
  host authentication are the standard modern answer, but they are not in this lecture's text.
- **DECT pairing is an analogy, not a protocol analysis.** The deck does not describe the DECT
  key-exchange details or its known weaknesses.
- **No threat model is stated for the Unix example.** Whether the attacker is on the same LAN,
  controls a router, or has already compromised a trusted host is left open.