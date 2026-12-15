# Real Governed Agent — offline reference

**AI can propose. RBEK decides what can execute.**

The default mode uses a synthetic agent proposal, the actual CLI 0.2.2
planning, dry-run and gate commands, and no model or external provider.
It does not execute the authorized external action.

## Reproduce the zero-key proof

Install the exact CLI using [INSTALL.md](../../INSTALL.md). Inspect the
scripts and use a fresh working directory because evidence is never
overwritten:

```bash
repo="$PWD"  # run from the repository root
work="$(mktemp -d)"
cd "$work"
bash "$repo/examples/real-governed-agent/demo.sh" --offline
```

The example requires CPython 3.12 and CLI 0.2.2 on the supported Linux
platform. The offline mode never downloads or installs software. It
requires no OpenAI SDK or API key. The fixture uses an uninvoked synthetic
provider registration and two different policy documents against the same
workflow. The negative path requires an explicit rejection status, not
merely a nonzero process exit. The positive path requires plan READY,
dry-run PASS and gate AUTHORIZED. It does not invoke an external execution
command. The script refuses to overwrite an existing evidence directory.

The evidence directory contains CLI-produced plan, dry-run, gate and
decision outputs, plus a normalized summary of the checks. The summary
is not a signed receipt. Identical summaries across two independent runs
do not establish byte-identical raw evidence, a deterministic execution
engine under all conditions, or an independent security audit.

The [offline CI](../../.github/workflows/real-governed-agent.yml) uses
pinned installer and archive hashes, isolates the runtime from the network,
runs twice in fresh work directories and compares the normalized summaries.
It also checks refusal to overwrite evidence and invalid runtime identity.
No provider execution or LLM invocation is performed.

For a separate demonstration that actually performs a bounded local action,
see [Refund Governance](../refund-governance/README.md).

## Browser development

Use the [Codespaces guide](../../docs/CODESPACES.md) for the candidate
developer environment. The initial reference is Refund Governance; the
offline proof above can also be run in a fresh directory.

## Optional historical live path — not certified here

The retained live code is intended to route a model's weather-tool request
through RBEK to Open-Meteo. This requires caller-supplied OpenAI credentials,
network access and separate validation of the external execution contract.
The top-level OpenAI Agents SDK dependency is pinned to 0.21.1, the version
used in the separately validated offline FunctionTool reference. This pin
does not establish that the historical live bridge works with CLI 0.2.2.
Do not interpret the offline result as a live-provider certification.
No keys are required or used by the automated proof. The retained live mode
is not part of this test, and no live command is invoked by CI.

## Scope

The example does not publish private signing material or runtime source.
Its acceptance checks demonstrate the specific plan/dry-run/gate contract;
they do not independently verify every cryptographic evidence field or
govern actions that bypass the execution boundary.
