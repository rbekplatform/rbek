# Distribution contracts — public developer entry point

The public release host, PyPI namespace and container track are distinct.
Version equality is not evidence that two artifacts contain identical code.

| Track | Version | Role | Current status |
| --- | --- | --- | --- |
| Official release host | CLI 0.2.2 | Supported Linux x86-64, CPython 3.12, glibc >=2.34 | Validated distribution |
| PyPI rbek | 0.2.0 | Historical bootstrap, console command rbek | Not recommended with current CLI |
| PyPI rbek | 0.2.2 | Published runtime distribution, documented rbek-cli and rbek.sdk interfaces | Separate artifact; equivalence not established |
| PyPI rbek | 0.3.0a3 | Alpha integration SDK, local policy evaluation | Tested with CLI 0.2.2 in separate environments |
| PyPI rbek | 0.3.0a7 | Alpha combined runtime and SDK distribution | Not the standalone SDK used by the examples; execution compatibility not established |

Use [INSTALL.md](../INSTALL.md) for the CLI and the exact SDK pin in
[INTEGRATIONS.md](INTEGRATIONS.md). Normal pip resolution of the shared
distribution name does not select the Alpha SDK by default. Do not install
the two PyPI releases into the same environment as if they were separate
distributions. The three Python integration examples use the Alpha SDK;
n8n does not require it.

## Published artifact inventory

The pinned inventory CI covers the following six PyPI files recorded on
15 December 2026. It verifies the recorded SHA256 values without importing
or executing the PyPI artifacts. This table is a selected CI inventory,
not an exhaustive list of published versions.

| File | SHA256 |
| --- | --- |
| rbek-0.2.0-py3-none-any.whl | 0c7fcd1d7f54815a1b4a5b7e6cb56cc78320fbebbbb6f5b3b8ef1bd28ed2b17a |
| rbek-0.2.0.tar.gz | 54dcda2b5f2a10dd4b7117df08e6b7c73be3703e7989a0227629b33e258f7e5f |
| rbek-0.2.2-py3-none-any.whl | 9b2ae36f6c8b73e6bd25fd3431b12b4d998d1636633be32e59bef131195556b0 |
| rbek-0.2.2.tar.gz | f01146d6a08c17d7822c1b89eb24e81f9fbefc286372382bbc8b86502b2548eb |
| rbek-0.3.0a3-py3-none-any.whl | ba67531d1093cf33a6b171dc06f7ecc7302ebdf9560faa6fb6cf08591f665741 |
| rbek-0.3.0a3.tar.gz | 33bb994309a5b3597dc64ecee854c558c6dc9bb5bf67aedc41454f487629b9e7 |

Sources: [0.2.0](https://pypi.org/project/rbek/0.2.0/),
[0.2.2](https://pypi.org/project/rbek/0.2.2/),
[0.3.0a3](https://pypi.org/project/rbek/0.3.0a3/).
The 0.2.0 page reports a GitHub publishing attestation for commit
1bc0b3796972dfed8351aea125263cc28d3e4580. The later two releases report no
Trusted Publishing. This is index metadata, not independent attestation
verification by this audit.

The official CLI archive hash is
`29ac5919b796bd06639aa9b3e8ef777806ae5c580a06f3043f253c26f0c8786a`.
The versioned installer hash is
`99b6e9fb4a6032ed8e280690eae13948ded10c97957ee91221f23af9d4746b92`.
Neither hash is the PyPI wheel hash.

## Additional historical inventory and licensing

A separate static inventory on 15 December 2026 observed seven PyPI
versions (0.2.0, 0.2.1, 0.2.2, 0.3.0a1, 0.3.0a2, 0.3.0a3 and 0.3.0a7).
The [0.3.0a7 wheel](https://pypi.org/project/rbek/0.3.0a7/) had SHA256
`1755687b08ae409f04a06120fa1d75b10f0db2c0581f9846c9c5b2215fd59404`.
Static content comparison indicates that it combines the earlier PyPI
runtime and SDK components. It is not a substitute for the exact 0.3.0a3
SDK pin used by the integration examples. This additional observation is
not covered by the six-artifact CI inventory below.

The 0.2.2 runtime wheel declares proprietary licensing. The 0.3.0a3 SDK
wheel includes the RBEK SDK Enterprise Ultra Premium License Agreement
(EUPLA), version 1.3. The 0.3.0a7 wheel declares proprietary licensing and
includes both existing legal texts. The respective existing terms remain
applicable; this document does not grant, replace or expand any license.
Public availability does not itself grant open-source redistribution rights.
Review the terms supplied with the exact artifact before use or reuse.

Private-source boundary assessment, verification of license scope and
professional legal review are not complete. The inventory is not a
certification of legal compliance or of the absence of private code.

## Historical bootstrap

The repository's pyproject and rbek_pypi module still describe 0.2.0.
Its installer URL follows the mutable Stable alias with an old pinned
hash; its runtime guard expects 0.2.0. Do not present this bootstrap as
the supported current installation method.

The historical [PyPI publisher](../.github/workflows/release.yml) and
[GHCR publisher](../.github/workflows/container-release.yml) are
fail-closed in this revision: manual dispatch only, no token permissions,
no publication steps, and an unconditional failure. Earlier Git refs
retain their original workflow contents; this is not a repository-wide
disable. Do not run historical publication workflows. A new publication
requires a separately authorized version-specific workflow and review.
Existing package metadata, source and registry contents are unchanged.
No new package or container publication is authorized by this change.

## Audit

The [read-only inventory CI](../.github/workflows/distribution-inventory.yml)
downloads the six pinned PyPI artifacts and official CLI archive/installer,
checks hashes, reads packaging metadata and compares historical bootstrap
files with the repository. It does not extract archives to disk, import
package code, print source, build packages, publish artifacts or use
commercial credentials. A successful inventory does not imply runtime
compatibility or an independent security audit. Direct SDK-to-CLI provider
dispatch and the PyPI runtime package's full execution contract remain
outside the established offline integration validation.
