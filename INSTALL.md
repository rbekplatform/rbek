# Install RBEK Developer

## Supported environment for Stable 0.2.2

The public CLI 0.2.2 has been validated on Linux x86-64 with CPython 3.12
and glibc 2.34 or later. You need Bash, curl, tar, sha256sum, flock and
Python 3.12 with working venv/ensurepip support. Other platforms have not
been certified for this distribution.

## Official installer

Download and inspect the installer before running it:

```bash
curl -fsSL https://releases.rbekplatform.com/cli/stable/versions/0.2.2/install.sh -o rbek-install.sh
printf '%s  %s\n' 99b6e9fb4a6032ed8e280690eae13948ded10c97957ee91221f23af9d4746b92 rbek-install.sh | sha256sum -c -
bash -n rbek-install.sh
RBEK_VERSION=0.2.2 RBEK_CHANNEL=stable RBEK_PYTHON=python3.12 bash rbek-install.sh
export PATH="$HOME/.local/bin:$PATH"
```

The command above requests the exact release, rather than following a mutable
Stable alias, and verifies the installer against the recorded digest. The
installer checks the archive against the published checksum.
Version 0.2.2 creates a dedicated Python environment and installs the
bundled, hash-pinned dependencies without contacting PyPI.

For the exact 0.2.2 release, the installer SHA256 is
`99b6e9fb4a6032ed8e280690eae13948ded10c97957ee91221f23af9d4746b92`
and the archive SHA256 is
`29ac5919b796bd06639aa9b3e8ef777806ae5c580a06f3043f253c26f0c8786a`.
See the [versioned release manifest](https://releases.rbekplatform.com/cli/stable/versions/0.2.2/release.json).
A checksum establishes byte integrity against a trusted reference; it is not
an independent signature or build attestation.

## Verify installation

```bash
rbek-cli --version
```

Expected current stable output:

```text
RBEK 0.2.2
```

Use the installation output to locate the runtime and its `legal/`
directory, which contains third-party notices, licenses and SBOMs. The previous 0.2.1 release remains available on the release host.
The installer refuses to overwrite an existing 0.2.2 installation; do not
remove an existing installation merely to repeat the quickstart.

## Release channel

Public stable artifacts are served from:

```text
https://releases.rbekplatform.com/cli/stable/
```

The supported CLI distribution is separate from the historical PyPI bootstrap,
the PyPI runtime package, the Alpha Python SDK and container releases.
For the framework examples use a separate virtual environment with the exact
SDK requirement `rbek==0.3.0a3`. Do not use an unqualified `pip install rbek`
as a substitute for the supported CLI installer or the pinned SDK.
See [Distribution contracts](docs/DISTRIBUTIONS.md) for the distinctions.
The older bootstrap and existing registry images are not certified against
this CLI. See the [local Docker candidate](docs/CONTAINER.md) for a separate
build and offline validation path; no registry publication is implied.

## Browser development

See [GitHub Codespaces and Dev Containers](docs/CODESPACES.md) for the
candidate browser-oriented development environment and its validation scope.

## Developer access

RBEK Developer does not require a paid commercial entitlement.

Commercial Team and Enterprise access use separate organization-level
entitlement and deployment controls.
