# RBEK architecture

**Intelligence proposes. Authority authorizes. Evidence verifies.**

RBEK is an independent execution authority under development for AI agents, autonomous workflows and software. Its architectural purpose is to separate the ability to propose an action from the authority to perform that action.

This document describes the public conceptual architecture, not private implementation details or a normative API specification. The availability distinctions below are essential.

## 1. Why separate authority from orchestration?

An agent or workflow can decide what it wants to do. That decision is not, on its own, permission to act on a protected resource. Business rules, identity, scope and the execution context need to determine whether the proposed action is admissible.

RBEK is intended to complement, rather than replace, orchestration frameworks. The framework remains responsible for planning, state and task coordination; the governed boundary is responsible for admitting eligible actions and producing evidence of their outcomes.

## 2. Logical architecture

```mermaid
flowchart TD
    A["Agent / workflow / application"] --> B["Structured action proposal"]
    subgraph R["RBEK — conceptual integrated authority"]
        B --> C["Identity and request validation"]
        C --> D["Applicable versioned policy"]
        D --> E{"Execution decision"}
        E -->|Deny| F["Reject"]
        E -->|Allow| G["Governed execution"]
        F --> H["Decision / outcome evidence"]
        G --> H
    end
    G --> I["Integrated execution target"]
    H --> J["Evidence consumer / verifier"]
    P["Policy administration"] -.-> D
```

The diagram is a target logical model. It does not imply that every component is exposed by the public CLI or that named external adapters are available. It describes responsibilities, not processes, storage layout or deployment topology.

| Responsibility | Purpose |
| --- | --- |
| Proposal | Express the requested action as structured data |
| Policy administration | Define and publish applicable rules separately from agent intent |
| Admission | Evaluate the request against the applicable authority and policy context |
| Execution | Permit only admitted actions within the integrated boundary |
| Evidence | Represent the decision and the observed execution outcome separately |
| Verification | Evaluate evidence against the appropriate trust context |

## 3. Architectural invariants

The integrated design is being developed around the following principles:

- **Independent authority:** a proposal does not constitute authorization.
- **Deterministic policy evaluation:** the same relevant structured inputs, policy version and context should yield the same policy decision. External execution results need not be deterministic.
- **Fail closed:** missing or invalid required authorization must not be interpreted as permission.
- **Explicit execution:** authorization and completed execution are distinct states.
- **Bounded integration:** guarantees apply to actions actually mediated by the governed boundary.
- **Verifiable evidence:** the outcome is evaluated against explicit evidence requirements, rather than inferred from the agent's explanation.
- **Evolution:** versioned policies and cryptographic providers are intended to support controlled change without redesigning the execution kernel.

These are design principles, not an unconditional security warranty. See the [trust model](TRUST-MODEL.md) for assumptions and limits.

## 4. What the public CLI demonstrates today

The public [Refund Governance example](../examples/refund-governance/README.md) is deliberately smaller than the integrated commercial architecture.

```mermaid
flowchart TD
    A["Structured refund proposal"] --> B{"Example application policy"}
    B -->|Deny| C["No CLI execution"]
    B -->|Allow| D{"Explicit execution requested?"}
    D -->|No| E["Allowed, not executed"]
    D -->|Yes| F["RBEK CLI — governed local action"]
    F --> G["Validate reported execution evidence"]
    G -->|Required conditions met| H["Execution proven by demo criteria"]
    G -->|Otherwise| I["Execution not proven"]
```

The example evaluates its EUR 5,000 business limit in application code. Only an allowed proposal with explicit execution requested enters the RBEK CLI path. The CLI target is a bounded local transformation, not a financial settlement. The example checks the CLI's reported execution and evidence fields.

This is a reproducible illustration of the separation of proposal, policy, execution and evidence. It is not proof that the example's business policy is already centrally published through the commercial Execution Gate.

## 5. Availability and release boundaries

| Capability | Public status |
| --- | --- |
| Developer CLI | Stable 0.2.2, supported Linux x86-64 / CPython 3.12 environment |
| Refund Governance | Public example validated in GitHub Actions against CLI 0.2.2 |
| Developer Portal and organization/project/application management | Staging / development |
| Flow Studio, versioned policy publication | Development and validation |
| SDK and external execution interface | Integration and validation in progress |
| Durable authority and recovery | Internal validation; integrated release pending |
| Cryptographic agility and post-quantum evidence profiles | Internal validation; integrated release pending |
| Named framework integrations | Four offline reference examples validated; [compatibility matrix](INTEGRATIONS.md) |

The public CLI release is not Commercial V1. Older examples, PyPI bootstrap, container build and Codespaces have not yet been certified with CLI 0.2.2.

## 6. Framework-independent integration

The intended integration model lets developers retain their orchestration layer and route eligible external actions through an independent authority. Offline reference examples for n8n, LangGraph, OpenAI Agents SDK and CrewAI have been validated against CLI 0.2.2. See the [integration matrix](INTEGRATIONS.md) for the exact versions, test evidence and limits. LangChain, Microsoft Agent Framework and MCP remain integration targets. No official partnership, commercial adapter certification or live provider compatibility is implied.

An integration must establish which actions are governed and which remain outside the boundary. An application that performs actions directly outside that boundary is not covered by the RBEK authorization decision.

## 7. Start with public evidence

- [Installation and supported environment](../INSTALL.md)
- [Refund Governance example](../examples/refund-governance/README.md)
- [Public CI workflow](../.github/workflows/refund-governance.yml)
- [Framework integrations and test evidence](INTEGRATIONS.md)
- [Execution evidence and verification](EXECUTION-EVIDENCE.md)
- [Trust model](TRUST-MODEL.md)

The complete runtime implementation remains proprietary. This document intentionally omits private kernel implementation, internal persistence, custody details, signing authorities and operational configuration.
