# RBEK trust model

This document describes the intended trust relationships of the integrated RBEK architecture and the narrower guarantees demonstrated by the public CLI example. It is a conceptual model, not an independent security audit or a deployment certification.

## 1. Authority is not intent

A model output, prompt, workflow step or application request expresses intent. It does not establish permission by itself. The architecture separates the party proposing an action from the policy authority and the governed execution decision.

```mermaid
flowchart LR
    A["Proposer"] -->|"Action request"| B["Execution authority"]
    P["Authorized policy administration"] -->|"Applicable policy"| B
    B -->|"Admitted action"| C["Integrated target"]
    B -->|"Decision / outcome evidence"| D["Verifier / consumer"]
```

This diagram represents logical roles, not an assertion that all roles are independently deployed in CLI 0.2.2.

## 2. Trust responsibilities

| Role | Trust responsibility |
| --- | --- |
| Agent or application | Supplies the proposed action; its intent is not authority |
| Policy administrator | Defines applicable rules within an authorized administrative scope |
| Execution authority | Evaluates the applicable policy and admits or rejects the proposed action |
| Integrated execution target | Performs the bounded action according to the supported execution contract |
| Evidence consumer | Checks the available evidence against the appropriate expected context |
| Platform operator | Maintains the supported operational environment, configuration and trust material |

The intended commercial model separates these responsibilities even when a particular deployment combines some of them operationally. Administrative and operational trust are not eliminated by using RBEK.

## 3. Decision semantics

- **Denied:** the proposed action is not admitted through the governed boundary.
- **Allowed:** the policy decision permits an action in its relevant context; this alone does not establish that it was performed.
- **Execution proven:** the evidence satisfies the applicable verification requirements.
- **Execution not proven:** the available evidence is insufficient to establish the required outcome.

These are explanatory terms, not a published universal wire protocol or exhaustive list of runtime status codes. In particular, lack of execution proof does not establish that no side effect occurred. An uncertain outcome must not be treated as confirmation of either completion or absence of effects.

## 4. Assumptions and limits

The integrated design depends on the integrity of the supported execution environment, the legitimacy of its policy administration and trust material, and the correct integration of protected actions. Policy authors remain responsible for the business correctness of the rules they publish.

RBEK does not claim:

- universal prompt-injection prevention or a guarantee of safe model output;
- authorization of actions outside its integrated execution boundary;
- protection against a fully compromised host application;
- correctness of every external service or business policy;
- exactly-once execution across arbitrary external systems;
- independent certification of the complete platform.

A valid cryptographic signature can establish authenticity or integrity under its trust assumptions; it does not by itself establish business correctness, completeness or successful external settlement.

## 5. Public demonstration boundary

The public Refund Governance example treats prompt text as untrusted context. It evaluates a structured refund proposal using application-side rules before invoking the CLI for an allowed, explicitly requested local action.

The EUR 12,500 and EUR 50,000 proposals are denied by the example policy and do not invoke the controlled execution path. The EUR 2,000 proposal may proceed through the bounded local action. The example requires the expected execution and evidence conditions before reporting success.

This is not a test of arbitrary adversarial input, a commercial multi-tenant identity system or a live financial integration. No payment processor is contacted.

## 6. Trust evolution

The architecture includes a cryptographic agility program covering versioned providers, key lifecycle, revocation and classical, post-quantum and hybrid evidence profiles. Internal validation does not establish production availability or independent certification. A verifier must use the trust context appropriate to the evidence it evaluates.

See the [architecture overview](ARCHITECTURE.md), [execution evidence](EXECUTION-EVIDENCE.md) and [security reporting policy](../SECURITY.md).
