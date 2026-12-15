"""Disposable loopback-only demo, not a production HTTP API.

Only three fixed synthetic cases are accepted. No arbitrary commands,
targets, URLs, credentials or user-supplied execution parameters.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import socket
import sys
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

REFUND = Path(__file__).resolve().parents[1] / "refund-governance" / "run.py"
spec = importlib.util.spec_from_file_location("rbek_n8n_refund_reference", REFUND)
refund = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = refund
spec.loader.exec_module(refund)

CASES = {
    "deny": ("12500.00", True, False, False),
    "policy-only": ("2000.00", False, True, False),
    "local-transform": ("2000.00", True, True, True),
}
TRUE_FIELDS = (
    "execution_performed", "provider_execution_performed",
    "workflow_execution_performed", "receipt_valid",
    "certification_valid", "allowlist_valid",
)
FALSE_FIELDS = (
    "network_execution_performed", "database_execution_performed",
    "external_api_execution_performed",
)


def require_isolated_network():
    if {name for _, name in socket.if_nameindex()} != {"lo"}:
        raise RuntimeError("Run only in a disposable loopback-only network namespace")


def evaluate_case(case: str, *, local_enabled: bool) -> dict:
    amount, requested, expected_allow, expected_executed = CASES[case]
    if case == "local-transform" and not local_enabled:
        raise PermissionError("Operator has not enabled the bounded local demo")
    decision = refund.process_refund_proposal(
        refund.RefundProposal(amount=Decimal(amount), currency="EUR"),
        execute_allowed=requested,
    )
    if decision.allowed is not expected_allow or decision.executed is not expected_executed:
        raise RuntimeError("Unexpected decision or unproven execution")
    result = {
        "case": case,
        "policy_allowed": decision.allowed,
        "execution_requested": requested,
        "executed": decision.executed,
        "reason": decision.reason,
        "evidence": None,
        "real_refund_performed": False,
    }
    if expected_executed:
        evidence = decision.execution
        if (not evidence or evidence.get("status") != "PASS"
                or not all(evidence.get(k) is True for k in TRUE_FIELDS)
                or not all(evidence.get(k) is False for k in FALSE_FIELDS)):
            raise RuntimeError("CLI evidence conditions not met")
        result["evidence"] = {
            k: evidence[k] for k in ("status", *TRUE_FIELDS, *FALSE_FIELDS)
        }
    elif decision.execution is not None:
        raise RuntimeError("Unexpected execution evidence")
    return result


def make_server(*, local_enabled: bool, results: list):
    require_isolated_network()

    class Handler(BaseHTTPRequestHandler):
        def reply(self, status, payload):
            data = json.dumps(payload, sort_keys=True).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_POST(self):
            if self.path != "/demo":
                self.reply(404, {"error": "unknown demo path"})
                return
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 0 < size <= 256:
                    raise ValueError("invalid body length")
                body = json.loads(self.rfile.read(size))
                if (not isinstance(body, dict) or set(body) != {"case"}
                        or not isinstance(body["case"], str) or body["case"] not in CASES):
                    raise ValueError("invalid demo case")
            except (ValueError, UnicodeError):
                self.reply(400, {"error": "invalid demo request"})
                return
            try:
                result = evaluate_case(body["case"], local_enabled=local_enabled)
            except PermissionError:
                self.reply(403, {"error": "local transformation disabled"})
                return
            except Exception:
                self.reply(500, {"error": "demo execution not proven"})
                return
            results.append(result)
            self.reply(200, result)

        def log_message(self, fmt, *args):
            # No request bodies or runtime evidence written to access logs.
            pass

    return HTTPServer(("127.0.0.1", 18765), Handler)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-local-transform", action="store_true")
    args = parser.parse_args()
    with make_server(local_enabled=args.allow_local_transform, results=[]) as server:
        print("RBEK disposable demo listening on 127.0.0.1:18765", flush=True)
        server.serve_forever()
