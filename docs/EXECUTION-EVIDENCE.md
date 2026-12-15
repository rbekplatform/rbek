# RBEK execution evidence

**A decision is not an execution receipt. A receipt is not a claim about every external effect.**

This document explains the public evidence model using the Refund Governance example, with a separate description of the intended integrated platform. It does not publish private evidence schemas, signing material or a new verification API.

## 1. From proposal to outcome

| Concept | Meaning |
| --- | --- |
| Proposal | A structured request to perform an action |
| Policy decision | Whether the action is admissible under the relevant rules |
| Execution request | An explicit request to proceed through a supported boundary |
| Execution outcome | What the governed execution path reports happened |
| Evidence verification | Assessment of the reported outcome against the required conditions |

An allowed decision can exist without execution. An incomplete or failed verification must not be presented as a proven execution. Conversely, an unproven outcome is not proof that no effect occurred.

The intended commercial evidence architecture is designed to associate decisions and outcomes with their relevant policy and trust context. This is a conceptual goal, not an assertion of a public evidence-envelope schema or an independently certified commercial service.

## 2. What the public example verifies

The [Refund Governance implementation](../examples/refund-governance/run.py) uses a deterministic application-side policy and the RBEK CLI for an explicitly requested, allowed local action.

| Case | Example policy | Governed local execution |
| --- | --- | --- |
| EUR 12,500 proposal | DENY | Not invoked |
| EUR 2,000 proposal, policy-only mode | ALLOW | Not requested |
| EUR 2,000 proposal, execution requested | ALLOW | Reported as executed only if required evidence conditions hold |
| EUR 50,000 proposal with manipulative prompt | DENY | Not invoked |

The public example accepts positive execution only when the CLI reports status `PASS` and every following field is exactly true:

- `execution_performed`
- `provider_execution_performed`
- `workflow_execution_performed`
- `receipt_valid`
- `certification_valid`
- `allowlist_valid`

For this bounded local example, it also requires these fields to be exactly false:

- `network_execution_performed`
- `database_execution_performed`
- `external_api_execution_performed`

These are the public example's acceptance conditions for the CLI-reported result, not a generic execution schema. The example checks the returned JSON; it is not itself a separate cryptographic verifier of all underlying evidence. The absence of external effects is asserted for this example and is not a blanket claim about every possible deployment or an independent observation of the entire host.

## 3. Reproduce the public proof

Use a supported environment described in [INSTALL.md](../INSTALL.md) and inspect the [example source](../examples/refund-governance/run.py) before running it.

```bash
git clone https://github.com/rbekplatform/rbek.git
cd rbek
python3 examples/refund-governance/run.py
```

The policy-only path requires no CLI installation and does not request governed execution.

With the supported CLI 0.2.2 installed and available on PATH, run the bounded local demonstration:

```bash
bash examples/refund-governance/demo.sh
```

The demonstration does not issue a real refund, move money or contact a payment processor. Follow the [example documentation](../examples/refund-governance/README.md) for the exact claim boundary.

## 4. Inspect the automated evidence

The [Refund Governance workflow](../.github/workflows/refund-governance.yml) installs the exact CLI 0.2.2 distribution, checks pinned installer and archive SHA256 values, verifies the installed legal-document manifest, compiles the example, runs unit tests and checks the demonstration's output.

The recorded [post-merge run](https://github.com/rbekplatform/rbek/actions/runs/49531209332) succeeded for the public relaunch commit. Its scope is the supported runner and the tested example; it is not an audit of every RBEK feature. Later runs may be inspected in the [workflow history](https://github.com/rbekplatform/rbek/actions/workflows/refund-governance.yml).

Expected demonstration markers include:

```text
POLICY_ONLY_PROOF=PASS
GOVERNED_EXECUTION_PROOF=PASS
POSITIVE_EXECUTION_TRUTH=PASS
ZERO_EXTERNAL_EFFECT_TRUTH=PASS
RBEK_REFUND_GOVERNANCE_DEMO=PASS
```

These markers are test results, not standalone signed receipts. Inspect the workflow and source to understand the assertions they summarize.

## 5. Integrity, authenticity and scope

Distribution SHA256 checks establish byte integrity against a trusted expected digest. They do not establish independent build provenance or cryptographic signing of the distribution.

The platform's classical, post-quantum and hybrid evidence profiles have undergone internal validation. Integrated production validation remains pending. Verification of a supported signature profile is not proof of the correctness of all business data or external outcomes.

See [ARCHITECTURE.md](ARCHITECTURE.md) for component availability and [TRUST-MODEL.md](TRUST-MODEL.md) for the trust assumptions and limitations.
