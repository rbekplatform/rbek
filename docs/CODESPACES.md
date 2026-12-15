# RBEK in GitHub Codespaces and Dev Containers

Use the repository's [Dev Container configuration](../.devcontainer/devcontainer.json)
to open a Linux amd64 development environment with the official CLI 0.2.2.
No model key, commercial entitlement or host Python installation is needed.
A GitHub account and available Codespaces quota or billing are required for
the hosted browser environment.

## Open in the browser

1. Open [rbekplatform/rbek](https://github.com/rbekplatform/rbek).
2. Select the branch containing this configuration. During review, choose
   `test/distribution-contract-g07b`, not the historical configuration on main.
3. Choose **Code → Codespaces → Create codespace on the selected branch**.
   Review the repository/configuration before provisioning a hosted environment.
4. Once the editor opens, use its terminal.

The development image reuses the same pinned CLI artifacts as the
[local Docker candidate](CONTAINER.md). A separate developer target adds
Git, SSH client and process utilities. The normal Docker build remains the
minimal runtime image. The editor runs as the non-root user `rbek`; tools
implementing UID synchronization can adjust its numeric UID for workspace access.
The post-create hook checks readiness and prints instructions. It does not
install SDK packages, invoke a model, or automatically execute a governed action.

## First proof

From the repository root:

```bash
rbek-cli --version
python3.12 examples/refund-governance/run.py
```

The expected CLI identity is `RBEK 0.2.2`. The policy-only example does not
invoke the controlled action. To explicitly run the bounded local action:

```bash
bash examples/refund-governance/demo.sh
```

The synthetic refund reference checks denial, permission without execution,
and the allowed local transformation. No money moves or payment processor
is contacted. The output reports execution/evidence conditions; it is not
a standalone independent cryptographic verification.

## Local VS Code

With Docker/BuildKit and the Dev Containers extension, open a checkout of
this configuration in VS Code and select **Dev Containers: Reopen in Container**.
On Linux amd64 the same development target is built. No prepublished RBEK
container or separate package bootstrap is required.

## Verification boundary

The [Dev Container CI](../.github/workflows/devcontainer.yml) uses
@devcontainers/cli 0.90.0 to build and start the checked-in configuration, run
its post-create hook, test non-root identity, workspace writes, CLI version
and installed legal manifest, then disconnect networking on the disposable
runner container and run the actual refund reference via devcontainer exec.
The regular hosted configuration does not disconnect the editor's network.

This validates the specification-level configuration on a disposable Linux
runner. Actual GitHub-hosted Codespaces provisioning, browser attachment,
quota/billing, and VS Code extension behavior still require a hosted
acceptance test. No Codespace or GHCR image is provisioned or published by CI.
Stop or delete an unused hosted Codespace according to your needs and quota.
