# n8n + RBEK — offline workflow reference

Keep n8n for workflow orchestration. Use the existing RBEK public execution
contract for a bounded local action.

This importable workflow targets self-hosted n8n 2.50.12 (Node.js 24),
RBEK CLI Stable 0.2.2 and CPython 3.12 on supported Linux x86-64.
The npm distribution is used for this reproducible 2.x test only; n8n 3.x,
n8n Cloud and other releases are not covered. See the [n8n npm installation
documentation](https://docs.n8n.io/hosting/installation/npm/).

## Workflow

Manual Trigger → Deny above limit → Allow without execution → Allow local
transformation.

Each HTTP Request node sends one fixed case to a disposable loopback-only
demonstrator. The demonstrator reuses the existing
[Refund Governance example](../refund-governance/README.md), including its
application-side policy and the CLI customer-transform execution path.
The allowed case performs a bounded local transformation, **not a refund**.

| Case | Application policy | CLI execution |
| --- | --- | --- |
| EUR 12,500, requested | DENY | Not invoked |
| EUR 2,000, no request | ALLOW | Not invoked |
| EUR 2,000, requested | ALLOW | Local transformation with evidence checks |

The n8n HTTP transport itself uses loopback networking; the local CLI
action must report no network, database or external API execution.
The n8n runtime uses a new disposable SQLite database for its own state.
No commercial credentials, external providers or LLM calls are needed.

## Reproduce the offline reference

Inspect [workflow.json](workflow.json) and [bridge.py](bridge.py) before use.
The JSON can be imported into a disposable self-hosted n8n editor for
inspection. Do not import its fixed ID into an existing operational
instance; it is intended for a fresh database.

Install the [supported CLI 0.2.2](../../INSTALL.md) and n8n 2.50.12 from
their official distributions before isolating the network. The automated
[certification workflow](../../.github/workflows/sdk-contract.yml) prepares
the versions in temporary runner directories, using CPython 3.11 for legacy
native npm compilation and CPython 3.12 for the RBEK runtime, and runs
`certify.py` as an unprivileged user in a separate network namespace
containing only loopback. The script imports the workflow into a temporary
n8n database, executes it using the real n8n Server CLI, checks all three
responses, and cleans up its state.

For manual inspection, the local bridge requires a loopback-only namespace;
its positive case is disabled unless the operator explicitly supplies
`--allow-local-transform`. This is a fixed synthetic test fixture, not an
authenticated general-purpose execution service. Do not expose it or use
it with real customer data.

## Boundary

The demonstration does not claim n8n is a certified commercial adapter,
that the public SDK dispatch path is tested, or that Flow Studio policy
publication or the commercial External Execution API is integrated.
It introduces no new policy engine, production route, shell-command node,
or general-purpose remote execution interface.

The intended commercial integration remains the independent RBEK
execution authority and its governed tool contract.
