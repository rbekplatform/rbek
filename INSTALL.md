# Install RBEK Developer

## Supported environment for Stable 0.2.2

The public CLI 0.2.2 has been validated on Linux x86-64 with CPython 3.12
and glibc 2.34 or later. You need Bash, curl, tar, sha256sum, flock and
Python 3.12 with working venv/ensurepip support. Other platforms have not
been certified for this distribution.

## Official installer

Download and inspect the installer before running it:

```bash
curl -fsSL https://releases.rbekplatform.com/cli/stable/install.sh -o rbek-install.sh
bash -n rbek-install.sh
RBEK_PYTHON=python3.12 bash rbek-install.sh
export PATH="$HOME/.local/bin:$PATH"
```

The installer resolves the current stable version from the official release
channel and checks the archive against the published SHA256 checksum.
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

The default runtime location is `$HOME/.local/share/rbek-cli/0.2.2`.
Third-party notices, licenses and SBOMs are delivered in its `legal/`
directory. The previous 0.2.1 release remains available on the release host.
The installer refuses to overwrite an existing 0.2.2 installation; do not
remove an existing installation merely to repeat the quickstart.

## Release channel

Public stable artifacts are served from:

```text
https://releases.rbekplatform.com/cli/stable/
```

The CLI release is separate from the PyPI bootstrap and container release
tracks. Those tracks and older examples are not yet certified against CLI
0.2.2; use the official CLI installer for the current supported path.

## Developer access

RBEK Developer does not require a paid commercial entitlement.

Commercial Team and Enterprise access use separate organization-level
entitlement and deployment controls.
