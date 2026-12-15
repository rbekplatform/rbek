# RBEK Developer Quickstart

**Understand → Execute → Integrate.** No model or API key is needed for
the offline examples. The first step needs only Git, Bash and Python 3.12;
the CLI path targets the supported Linux x86-64 environment in [INSTALL.md](INSTALL.md).

## 1. Understand — policy only

```bash
git clone https://github.com/rbekplatform/rbek.git
cd rbek
bash examples/5-minute-quickstart/run.sh
```

If reviewing a candidate branch, use its existing checkout rather than
cloning main. The example uses a deterministic application-side policy,
not a model. It prints two denials and one permitted proposal, with
`executed: NO` for every case. The CLI is not called or installed.

## 2. Execute — explicitly request a local action

Install CLI 0.2.2 using the versioned, checksum-verified instructions in
[INSTALL.md](INSTALL.md). Then, from the repository root:

```bash
rbek-cli --version
bash examples/5-minute-quickstart/run.sh --execute
```

Expected version: `RBEK 0.2.2`.

The same three proposals are evaluated. The EUR 2,000 allowed proposal
now uses the CLI's bounded customer-transform/local.transform path.
The denied proposals do not invoke the CLI. The example reports execution,
receipt, certification and allowlist checks and requires the reported
network, database and external API effect flags to be false.

Expected final markers:

```text
POLICY_ONLY_PROOF=PASS
GOVERNED_EXECUTION_PROOF=PASS
POSITIVE_EXECUTION_TRUTH=PASS
ZERO_EXTERNAL_EFFECT_TRUTH=PASS
RBEK_REFUND_GOVERNANCE_DEMO=PASS
RBEK_QUICKSTART_LOCAL=PASS
```

This is a local synthetic transformation, not a real refund. The wrapper
does not install a runtime or fetch code. No persistent project directory
is required. The old positional project-directory argument is no longer
accepted; inspect the CLI's help for other project commands.

Prefer a container? See [Docker](docs/CONTAINER.md) or
[Codespaces and Dev Containers](docs/CODESPACES.md). The hosted editor has
separate quota and acceptance requirements.

## 3. Integrate — choose a reference

Use the [compatibility matrix](docs/INTEGRATIONS.md) to choose n8n,
LangGraph, CrewAI or OpenAI Agents SDK. Use the exact requirements in a
separate environment; the Python references use `rbek==0.3.0a3` (Alpha).
The CLI installation and PyPI SDK are distinct distribution contracts.

For SDK evaluation without a framework or execution binding, see
[Governed Payment](examples/governed-payment/README.md). To inspect actual
CLI plan, dry-run and gate outputs without executing the permitted action,
see [Real Governed Agent](examples/real-governed-agent/README.md).

## Verification and limits

The [quickstart CI](.github/workflows/quickstart.yml) checks the default
path with no CLI in PATH, the explicit local execution path using verified
CLI 0.2.2, missing/wrong CLI rejection, argument handling and the pinned
SDK payment example. Functional tests run in an isolated network namespace.
The documented manual commands do not themselves disable networking.

The checks establish the specific local example contracts and reported
evidence fields, not independent cryptographic verification, autonomous
agent execution, commercial API admission or live provider compatibility.
The public runtime remains proprietary; consult the applicable terms
before reuse.
