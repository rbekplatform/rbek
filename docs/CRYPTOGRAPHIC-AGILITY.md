# RBEK cryptographic agility and post-quantum readiness

**Execution authority should outlive any single cryptographic algorithm.**

RBEK is developing an independent execution authority for AI agents, autonomous workflows and software. Its cryptographic agility program addresses the integrity and authenticity of governed execution evidence as cryptographic requirements evolve.

This document describes the public architectural direction and the scope of reported internal validation as of 15 December 2026. It is not a public cryptographic API specification, a production readiness declaration or an independent security certification.

## 1. Why cryptographic agility matters

Long-lived execution systems may need to change signature algorithms, key-management policies and trust profiles during their operational lifetime. Evidence created under earlier policies may also need to remain interpretable.

RBEK's design objective is to separate the semantics of execution authority from the choice of a particular cryptographic provider. An algorithm transition should not require a redesign or rebuild of the execution kernel, provided the supported interfaces and invariants remain compatible. Provider changes can still require integration, deployment changes and renewed validation.

This direction is consistent with the general concept of crypto agility described in [NIST CSWP 39upd1](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final). This reference is architectural guidance, not an endorsement or validation of RBEK.

## 2. Logical separation

```mermaid
flowchart TD
    A["Governed execution decision and outcome"] --> B["Evidence semantics"]
    B --> C["Applicable versioned cryptographic profile"]
    C --> D["Supported signature provider"]
    D --> E["Cryptographic evidence"]
    E --> F["Evidence verification"]
    T["Applicable trust and key lifecycle policy"] --> C
    T --> F
```

The diagram represents logical responsibilities, not the private kernel, a wire format or an operational deployment.

| Responsibility | Architectural objective |
| --- | --- |
| Execution authority | Preserve the distinction between intent, authorization and outcome |
| Evidence semantics | Preserve the meaning of the decision and execution evidence |
| Cryptographic profile | Associate evidence with a defined set of signature and verification requirements |
| Versioned provider | Support controlled replacement or evolution of cryptographic mechanisms |
| Trust lifecycle | Manage applicable trust, rotation and revocation requirements |
| Verification | Evaluate evidence using the corresponding profile and trust context |

The design separates a cryptographic proof from the business meaning of the action it represents. A provider does not become an execution authority simply because it can produce a signature.

## 3. Classical and post-quantum signature profiles

| Profile | Purpose | Status |
| --- | --- | --- |
| Ed25519 | Classical digital signatures | Reported internal functional validation |
| ML-DSA-65 | Post-quantum digital signatures | Reported internal functional validation |
| Ed25519 + ML-DSA-65 | Hybrid evidence signing and verification | Reported internal validation in an isolated composition |

Ed25519 is an EdDSA instantiation specified in [RFC 8032](https://www.rfc-editor.org/rfc/rfc8032.html). It is a classical algorithm, not a post-quantum signature scheme.

ML-DSA is the module-lattice-based digital signature algorithm specified by [NIST FIPS 204](https://csrc.nist.gov/pubs/fips/204/final), published in August 2024. ML-DSA-65 is one of its defined parameter sets. ML-DSA is intended to resist relevant quantum-computing attacks; this does not establish absolute or permanent security.

These mechanisms concern digital signatures. They are distinct from key establishment and encryption. This document does not claim that RBEK implements post-quantum transport security or that all stored data, dependencies and external services are quantum-resistant.

## 4. Hybrid evidence profiles

The hybrid profile evaluated internally combines Ed25519 and ML-DSA-65. In the evaluated profile, both signatures are required for acceptance. A missing or invalid required signature is not equivalent to satisfying that profile.

The purpose of this direction is to support migration and evidence continuity while the platform evolves its cryptographic trust requirements. The use of two algorithms alone does not establish the security of an arbitrary composition, interoperability with other hybrid schemes or compliance with a particular certification program.

The public documentation deliberately does not specify the private envelope layout, provider implementation or operational custody mechanisms.

## 5. Key lifecycle and evidence continuity

The cryptographic agility program includes controlled key lifecycle, rotation, revocation and verification under the applicable trust policy. Its design objectives include:

- distinguishing current signing authority from the ability to evaluate historical evidence;
- supporting controlled profile and provider transitions;
- ensuring that missing or invalid required verification conditions do not establish a successful proof;
- preserving the meaning of existing execution evidence where the relevant trust and verification policy permits it.

Historical evidence is not automatically trustworthy forever. Its evaluation depends on the applicable profile, trust context and lifecycle policy. The integrated operational guarantees for these capabilities remain subject to release validation.

## 6. Evidence and authority are different

A signature can support verification of authenticity and integrity under the appropriate cryptographic assumptions. It does not by itself prove that a business decision was correct, that an external action completed, or that no other action occurred.

RBEK's intended evidence architecture preserves the distinction between policy admission, observed execution outcome and evidence verification. See [Execution evidence](EXECUTION-EVIDENCE.md) and [Trust model](TRUST-MODEL.md).

The public Refund Governance example checks CLI-reported execution and evidence fields. That example is not an independent post-quantum verifier and does not demonstrate a publicly available ML-DSA-65 or hybrid execution API.

## 7. Validation and availability

| Capability | Current public position |
| --- | --- |
| Classical, ML-DSA-65 and hybrid signature profiles | Internal functional validation reported |
| Hybrid profile requiring both signatures | Internal isolated validation reported |
| Versioned cryptographic providers | Development and internal validation |
| Key lifecycle, rotation and revocation | Program scope; integrated operational validation pending |
| Public CLI Stable 0.2.2 | Public distribution; no public post-quantum profile availability claimed |
| Commercial integration | In progress |
| Production activation of post-quantum profiles | Not claimed |
| Independent product or module validation | Not claimed |

Internal testing has included signature generation, verification and rejection of invalid evidence in controlled environments. These are reported internal engineering results, not independently reproduced public tests. This repository does not publish private test logs or a standalone post-quantum conformance test suite.

The current public reproducible path remains the [Refund Governance example](../examples/refund-governance/README.md) with the [supported CLI distribution](../INSTALL.md). Its GitHub Actions results are not certification of the post-quantum subsystem.

## 8. Path to integrated release

Before describing these capabilities as production-ready, the integrated platform must complete its operational release validation, including the supported provider lifecycle, trust transitions, evidence verification and compatibility within the commercial execution boundary.

The architectural objective remains cryptographic evolution without changing the underlying meaning of execution authority. No release date, external certification or production availability is promised here.

## 9. Standards and related documentation

- [NIST FIPS 204 — Module-Lattice-Based Digital Signature Standard](https://csrc.nist.gov/pubs/fips/204/final)
- [RFC 8032 — Edwards-Curve Digital Signature Algorithm](https://www.rfc-editor.org/rfc/rfc8032.html)
- [NIST CSWP 39upd1 — Considerations for Achieving Crypto Agility: Strategies and Practices](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final)
- [NIST post-quantum cryptography program](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography)
- [RBEK architecture](ARCHITECTURE.md)
- [RBEK trust model](TRUST-MODEL.md)
- [RBEK execution evidence](EXECUTION-EVIDENCE.md)

Referencing a published standard or using an algorithm defined by it does not establish NIST validation, FIPS 140-3 module validation, independent certification or an endorsement of RBEK.

The complete runtime remains proprietary. No private keys, internal custody mechanisms, private evidence formats or operational configuration are disclosed in this document.
