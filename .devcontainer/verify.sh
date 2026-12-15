#!/usr/bin/env bash
# Readiness only: no installation, external request or governed execution.
set -Eeuo pipefail

test "$(id -u)" -ne 0
test "$(id -un)" = rbek
test "$(uname -m)" = x86_64
test "$HOME" = /home/rbek
test "$(command -v rbek-cli)" = /home/rbek/.local/bin/rbek-cli
test "$(rbek-cli --version)" = "RBEK 0.2.2"
python3.12 -c 'import sys; assert sys.version_info[:2] == (3, 12)'
git --version
test -r examples/refund-governance/run.py
test -r examples/refund-governance/demo.sh
test -w .
(
    cd /home/rbek/.local/share/rbek-cli/0.2.2/legal
    sha256sum --strict -c SHA256SUMS --quiet
    test -f THIRD_PARTY_NOTICES.txt
)
printf '%s\n' 'DEVCONTAINER_READINESS=PASS' \
    'RBEK CLI 0.2.2 is ready.' \
    'Start with policy evaluation: python3.12 examples/refund-governance/run.py' \
    'Explicit local execution: bash examples/refund-governance/demo.sh'
