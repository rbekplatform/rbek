# RBEK integration references and compatibility

**Keep your orchestration layer. Separate proposed intent from execution authority.**

This matrix records the tested scope of the public offline references, not a
general framework compatibility guarantee or a commercial adapter certification.
The evidence baseline is the GitHub Actions run pair of 15 December 2026 on
commit [581418f](https://github.com/rbekplatform/rbek/commit/581418fb3d220daad58a5d05ac63f8ec9527c9ff).

## Choose your framework

| Reference | Framework version | RBEK SDK | RBEK CLI | Tested mechanism |
| --- | --- | --- | --- | --- |
| [LangGraph](../examples/langgraph-governed-tool/README.md) | 1.2.9 | 0.3.0a3 | 0.2.2 | Real StateGraph, conditional routing, SDK evaluation, direct local CLI |
| [CrewAI](../examples/crewai-governed-tool/README.md) | 1.15.5 | 0.3.0a3 | 0.2.2 | Real BaseTool invocation, SDK evaluation, direct local CLI |
| [OpenAI Agents SDK](../examples/openai-agents-governed-tool/README.md) | 0.21.1 | 0.3.0a3 | 0.2.2 | Agent object, direct FunctionTool callback, SDK evaluation, direct local CLI |
| [n8n](../examples/n8n-governed-workflow/README.md) | 2.50.12 | Not used | 0.2.2 | Real workflow import and execution, loopback HTTP, existing refund-demo policy and local CLI |

All four references use Linux x86-64 and CPython 3.12 for the RBEK runtime.
The n8n test uses Node.js 24 (24.22.3 observed) and a separate CPython 3.11
environment for legacy native dependency compilation. The n8n database is
disposable SQLite state. Its HTTP transport uses loopback; the CLI action itself
must report no network, database or external API execution.

The framework and SDK versions above are pinned at the top level, not a fully
locked transitive dependency graph. Installation requires access to the
official package and release distributions. The functional checks run after
installation with external network access removed. No commercial credentials
or model API keys are required. The npm dependency tree has emitted
deprecation and security-related warnings; this isolated n8n example is not
a production deployment recommendation.

## What the tests demonstrate

| Scenario | Expected result |
| --- | --- |
| Application business-policy rejection | No CLI execution requested by the example |
| Policy permits proposal, no execution requested | No CLI invocation |
| Policy permits proposal, explicit execution requested | Bounded local CLI transformation, reported execution/evidence fields checked |
| CLI evidence missing or inconsistent | Do not report the required execution proof as established |

The Python examples evaluate their local business rule through the Alpha SDK.
The n8n example reuses the application-side refund policy, without the SDK.
These pre-checks are not centrally published commercial Flow Studio policies.
The positive path invokes the CLI directly, not the SDK's live provider dispatch.
The reported evidence fields are checked against explicit conditions; this
is not an independent cryptographic verification of all execution evidence.
No real refund, weather request or financial settlement takes place.

## Reproduce a reference

Use the [supported CLI installation](../INSTALL.md). For a Python reference,
create a separate CPython 3.12 virtual environment, change into the chosen
example directory, install its requirements, and inspect its offline example:

```bash
python -m pip install -r requirements.txt
python offline_demo.py
```

The automated [integration CI](../.github/workflows/sdk-contract.yml)
uses a separate virtual environment for each framework and verifies the CLI
archive and installer against pinned hashes. The functional commands run in
isolated network namespaces. The manual command above is a convenience
entry point, not itself a network isolation mechanism.

For n8n, use the [workflow instructions](../examples/n8n-governed-workflow/README.md)
and [importable JSON](../examples/n8n-governed-workflow/workflow.json). The
automated test uses a new n8n database, unprivileged execution, a loopback-only
namespace and a bridge restricted to three synthetic cases. Do not expose
that bridge or import the fixed workflow ID into a production database.

## Evidence baseline

| Verification | Tests per run | Result |
| --- | ---: | --- |
| Public SDK contract | 4 | PASS |
| LangGraph | 5 | PASS |
| CrewAI | 6 | PASS |
| OpenAI Agents SDK | 7 | PASS |
| n8n local contract | 3 | PASS |
| n8n actual workflow import and execution | 1 workflow, 3 cases | PASS |

Both the [push run](https://github.com/rbekplatform/rbek/actions/runs/49538922297)
and the [pull request run](https://github.com/rbekplatform/rbek/actions/runs/49538933565)
completed six jobs successfully each (12 jobs total). These are two runs of
the same suite, not 12 distinct test cases. The advanced LangGraph and
CrewAI offline demonstrations also passed; the CrewAI example constructed
Agent, Task and Crew objects and rejected invalid gate integrity, without
executing an LLM. The original OpenAI FunctionTool was tested directly,
without Runner execution.

## Out of scope

- Model-driven tool selection, autonomous agent runs and live provider dispatch.
- Commercial SDK/External Execution API admission, Flow Studio policy publication
  and commercial multi-tenant identity or authorization.
- n8n Cloud, n8n 3.x, untested framework versions and production deployments.
- Dedicated LangChain, Microsoft Agent Framework or MCP references.
- Independent certification, official partnerships or coverage of actions outside
  the mediated execution boundary.

See [Architecture](ARCHITECTURE.md), [Trust model](TRUST-MODEL.md) and
[Execution evidence](EXECUTION-EVIDENCE.md) for the conceptual architecture,
trust assumptions and evidence semantics.
