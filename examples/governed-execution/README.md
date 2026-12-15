# Governed Execution Example

This repository intentionally does not duplicate the private runtime source.

Use this example as a conceptual starting point for integrating one external
action behind RBEK.

```text
application / agent
       ↓
 governed request
       ↓
      RBEK
       ↓
 policy admission
   ↙         ↘
 deny        allow
               ↓
        external action
               ↓
            evidence
```

Install CLI 0.2.2 with the versioned instructions in
[INSTALL.md](../../INSTALL.md). For the actual bounded local reference see
[Refund Governance](../refund-governance/README.md). This page is conceptual,
not a live external provider example.

Then verify:

```bash
rbek-cli --version
```

Current stable:

```text
RBEK 0.2.2
```
