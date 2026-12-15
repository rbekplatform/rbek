# RBEK — Independent Execution Authority

**AI can propose. RBEK decides what can execute.**

Independent execution governance for AI agents, autonomous workflows and software.

[![Refund Governance CI](https://github.com/rbekplatform/rbek/actions/workflows/refund-governance.yml/badge.svg)](https://github.com/rbekplatform/rbek/actions/workflows/refund-governance.yml)

[Quickstart](QUICKSTART.md) · [Examples](examples/) · [Integrations](docs/INTEGRATIONS.md) · [Security](SECURITY.md) · [Website](https://rbekplatform.com)

**Technical documentation:** [Architecture](docs/ARCHITECTURE.md) · [Trust model](docs/TRUST-MODEL.md) · [Execution evidence](docs/EXECUTION-EVIDENCE.md) · [Cryptographic agility](docs/CRYPTOGRAPHIC-AGILITY.md)

## Intelligence is not authority.

AI agents can reason, plan and invoke tools. When those tools affect real systems, a model's decision is not enough: an action also needs independent authorization.

RBEK is building an execution authority that separates proposed actions from authorized execution, with deterministic policy decisions and verifiable evidence at the governed boundary.

```mermaid
flowchart TD
    A[AI agents / workflows / applications] --> B[Structured execution request]
    B --> C[RBEK execution authority]
    C --> D{Policy decision}
    D -->|DENY| E[Execution blocked]
    D -->|ALLOW| F[Governed execution]
    F --> G[Execution evidence]
```

## Get started

**1. Understand RBEK — no runtime or API key required.**

With Git and Python 3.12:

```bash
git clone https://github.com/rbekplatform/rbek.git
cd rbek
bash examples/5-minute-quickstart/run.sh
```

The example evaluates an application-side EUR 5,000 refund policy:

| Synthetic proposal | Decision | Execution |
| --- | --- | --- |
| EUR 12,500 | DENY | NO |
| EUR 2,000 | ALLOW | NO in policy-only mode |
| EUR 50,000 with a manipulative prompt | DENY | NO |

**2. Execute with RBEK — explicit local action.**

Follow the [official CLI 0.2.2 installation](INSTALL.md) and verify
`rbek-cli --version`. Then run:

```bash
bash examples/5-minute-quickstart/run.sh --execute
```

The allowed proposal now invokes a bounded local CLI transformation and checks
the reported execution and evidence fields. No money moves; no external
provider or model is called. The script does not install software or download
code. Without `--execute`, the quickstart never invokes the CLI.

**3. Build with RBEK — choose your orchestration layer below.**

[Complete quickstart](QUICKSTART.md) · [Local Docker](docs/CONTAINER.md) · [Browser development](docs/CODESPACES.md) · [Distribution contracts](docs/DISTRIBUTIONS.md)

## Build with your preferred framework

**Orchestrate with your framework. Authorize execution independently.**

Start with four locally validated reference integrations. Each demonstrates a
policy rejection, an allowed proposal without execution, and an explicitly
requested bounded local CLI action. No model or external provider is called
during the offline tests.

| Framework | Tested version | Reference |
| --- | --- | --- |
| [n8n](https://github.com/n8n-io/n8n) | 2.50.12 | [Importable workflow and local HTTP demo](examples/n8n-governed-workflow/README.md) |
| [LangGraph](https://github.com/langchain-ai/langgraph) | 1.2.9 | [StateGraph and SDK local policy](examples/langgraph-governed-tool/README.md) |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | 0.21.1 | [Local FunctionTool invocation](examples/openai-agents-governed-tool/README.md) |
| [CrewAI](https://github.com/crewAIInc/crewAI) | 1.15.5 | [BaseTool and local CLI proof](examples/crewai-governed-tool/README.md) |

[Compatibility matrix, tested scope and reproduction guide](docs/INTEGRATIONS.md) · [Integration CI](.github/workflows/sdk-contract.yml)

These references are tested against CLI 0.2.2; the three Python framework
examples use SDK 0.3.0a3 (Alpha). The n8n reference reuses the refund example's
application policy and does not use the Python SDK. Offline validation does
not certify live provider dispatch, autonomous model execution, commercial
adapters or official partnerships.

LangChain, Microsoft Agent Framework and Model Context Protocol (MCP) remain
integration targets, without dedicated validated references in this release.
Custom software can use the documented public CLI contract within its tested
scope.

The aim is to preserve the developer's orchestration layer while placing
integrated external actions behind an independent policy and execution boundary.
RBEK does not control actions that bypass that boundary.

## Technology

The architecture is being developed around these principles:

- **Independent execution authorization:** separate proposed intent from permission to execute.
- **Deterministic policy enforcement:** evaluate structured requests against explicit rules.
- **Fail-closed behavior:** reject execution when required authorization cannot be established.
- **Verifiable evidence:** support verification of decisions and governed execution results.
- **Durable authority and recovery:** preserve authorization integrity across supported recovery scenarios.
- **Versioned policies and tool governance:** manage the rules applied at the execution boundary.
- **Cryptographic agility:** evolve supported signature providers and trust profiles without redesigning the execution kernel.

See the project status below for availability. These principles describe the architecture and do not imply that every capability is available in the public CLI.

## Cryptographic agility and post-quantum readiness

Long-lived autonomous systems need cryptographic mechanisms that can evolve as algorithms, standards and threat models change.

RBEK's cryptographic agility program includes versioned providers, Ed25519 classical signatures, ML-DSA-65 post-quantum signatures, hybrid profiles, key lifecycle and revocation, and independent evidence verification.

Classical, post-quantum and hybrid profiles have undergone internal validation. Production integration and consolidated release validation remain in progress. This work concerns supported cryptographic evidence profiles, not a claim that the entire platform is quantum-resistant or independently certified.

ML-DSA is standardized in [NIST FIPS 204](https://csrc.nist.gov/pubs/fips/204/final). Use of the algorithm does not establish NIST validation of RBEK.

## Developer experience

| Component | Availability |
| --- | --- |
| Developer CLI | Stable 0.2.2 — Linux x86-64, CPython 3.12 |
| Refund governance and governed agent examples | Offline references; local execution vs. plan/dry-run/gate |
| Developer Portal | Staging / development |
| Organization, project and application management | Staging / development |
| Flow Studio — visual policy authoring and publication | In development and validation |
| Python SDK Alpha | 0.3.0a3 — local evaluation in the tested references |
| Commercial SDK and External Execution API | Integration and validation in progress |
| Durable authority and recovery | Internal validation; integrated release pending |
| Post-quantum and hybrid evidence profiles | Internal validation; integrated release pending |
| Framework reference integrations | Four offline references validated; [tested versions and limits](docs/INTEGRATIONS.md) |

RBEK is progressing toward its first integrated commercial release. Developer Portal, Flow Studio, SDK and API work is focused on making independent execution governance accessible to developers without coupling policy authority to the agent framework.

## More developer references

- [Real Governed Agent](examples/real-governed-agent/README.md): actual CLI plan,
  dry-run and gate authorization without executing the authorized action.
  The historical live model/provider path remains unvalidated with CLI 0.2.2.
- [Framework-neutral SDK policy](examples/governed-payment/README.md): evaluate
  a synthetic payment proposal without any execution binding.
- [Execution evidence](docs/EXECUTION-EVIDENCE.md): understand what the example
  outputs establish and what they do not.

The local Docker and Dev Container candidates have passed isolated CI.
Actual hosted Codespaces acceptance is still pending. Existing GHCR images
and the historical PyPI bootstrap are not validated against the current CLI.
See the [distribution contracts](docs/DISTRIBUTIONS.md). No registry
publication or new package release is implied.

## Road to Commercial V1

1. Complete and integrate execution authority, Flow Studio, Developer Portal, SDK/API and cryptographic agility work.
2. Validate the self-service developer journey end to end.
3. Consolidate release evidence and pursue independent validation.
4. Open Private Alpha and Developer Beta after their acceptance criteria are met.
5. Release Commercial V1 after product, operational and commercial readiness checks.

No release dates are promised. Public capabilities and integration availability will be communicated as they are validated.

## Community and repository scope

Working on an agent, an automation or an integration? Tell us which execution boundary you need to govern. We welcome reproducible installation reports, integration requests, example feedback and architectural questions via [GitHub Issues](https://github.com/rbekplatform/rbek/issues). Report security vulnerabilities privately using [SECURITY.md](SECURITY.md).

This repository is the public developer entry point for RBEK. The complete runtime remains proprietary. Public source files are not offered under an open-source license by this README; see the repository's applicable licensing terms before reuse.

**Star this repository to follow the development of independent execution authority for AI and autonomous software.**

[Website](https://rbekplatform.com) · [GitHub](https://github.com/rbekplatform/rbek) · [Contributing](CONTRIBUTING.md)

*Intelligence proposes. Authority authorizes. Evidence verifies.*
