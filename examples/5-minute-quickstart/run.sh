#!/usr/bin/env bash
set -Eeuo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${RBEK_PYTHON:-python3.12}"
if [ "$#" -gt 1 ]; then
    echo "Usage: run.sh [--policy-only|--execute|--help]" >&2
    exit 2
fi
case "${1:---policy-only}" in
    --help|-h)
        echo "Usage: run.sh [--policy-only|--execute]"
        echo "Default: policy evaluation only; --execute: bounded local CLI action."
        ;;
    --policy-only)
        "$PY" -c 'import sys; assert sys.version_info[:2] == (3, 12)'
        "$PY" "$HERE/../refund-governance/run.py"
        echo "RBEK_QUICKSTART_POLICY_ONLY=PASS"
        ;;
    --execute)
        "$PY" -c 'import sys; assert sys.version_info[:2] == (3, 12)'
        RBEK_PYTHON="$PY" bash "$HERE/../refund-governance/demo.sh"
        echo "RBEK_QUICKSTART_LOCAL=PASS"
        ;;
    *)
        echo "Usage: run.sh [--policy-only|--execute|--help]" >&2
        exit 2
        ;;
esac
