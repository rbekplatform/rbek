# Docker — local CLI 0.2.2 candidate

This Dockerfile builds a **local candidate**, not a published GHCR image.
It targets Linux amd64 and CPython 3.12 on Debian Bookworm.

The build downloads the exact versioned official CLI installer, archive and
checksum, verifies the two pinned SHA256 values and installs from the
verified local mirror in a network-disabled build step. The image does not
install a separate cryptography package from PyPI. The runtime runs as UID
and GID 10001, with a writable home and workspace for local demonstrations.
The installer/archive mount is not retained in the final image.

Inspect the Dockerfile and [installation contract](../INSTALL.md) first.
Docker with BuildKit is required. Build and verify locally:

```bash
docker build --pull --platform linux/amd64 -t rbek-local:0.2.2 .
docker run --rm --network none rbek-local:0.2.2 --version
```

Expected version: `RBEK 0.2.2`.

For the existing synthetic refund demo, from the repository root:

```bash
docker run --rm -i --network none --cap-drop ALL \
  --security-opt no-new-privileges --entrypoint python3.12 \
  rbek-local:0.2.2 - --execute --cli rbek-cli \
  < examples/refund-governance/run.py
```

This performs only a bounded local transformation. No refund or external
provider action is performed. The [build CI](../.github/workflows/container-build.yml)
checks the image identity, OCI labels, default command, non-root UID, installed
legal manifest, and reported execution/evidence conditions. It does not push
an image or invoke the GHCR publishing workflow.

## Limits

The upstream Python base uses a named Bookworm tag, not a pinned digest;
OS package resolution is not locked. The CLI installer and archive are
pinned, but the complete image is not claimed to be reproducible byte for
byte or independently security-audited. Non-root execution does not constitute
a hardened production deployment or an immutable runtime filesystem.
The candidate does not certify ARM64, live providers or commercial deployment.

The historical GHCR publisher is fail-closed in this revision: manual
dispatch only, no token permissions, no build or push steps, and an
unconditional failure. Earlier Git refs retain their original workflow
contents. Do not dispatch historical publication workflows. The anonymous
pull workflow remains a historical 0.2.0 contract and does not certify
this candidate. Registry publication, tag changes and current anonymous
pull certification require separate authorization and pre-publication
checks.
