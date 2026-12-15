"""Import and execute the real n8n workflow in disposable loopback-only CI."""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import tempfile
import threading
import unittest
from unittest.mock import patch

import bridge

ROOT = pathlib.Path(__file__).resolve().parent
VERSION = "2.50.12"
WORKFLOW_ID = "RbekN8nOffline01"


class LocalContract(unittest.TestCase):
    def test_denial_and_policy_only_do_not_call_cli(self):
        with patch.object(bridge.refund, "execute_governed_local_action",
                          side_effect=AssertionError("unexpected execution")) as call:
            self.assertFalse(bridge.evaluate_case("deny", local_enabled=True)["executed"])
            self.assertFalse(bridge.evaluate_case("policy-only", local_enabled=True)["executed"])
            call.assert_not_called()

    def test_operator_enablement_required(self):
        with patch.object(bridge.refund, "execute_governed_local_action") as call:
            with self.assertRaises(PermissionError):
                bridge.evaluate_case("local-transform", local_enabled=False)
            call.assert_not_called()

    def test_workflow_static_boundary(self):
        data = json.loads((ROOT / "workflow.json").read_text())
        self.assertIs(data["active"], False)
        self.assertEqual(len(data["nodes"]), 4)
        self.assertEqual(data["nodes"][0]["type"], "n8n-nodes-base.manualTrigger")
        for node, case in zip(data["nodes"][1:], bridge.CASES, strict=True):
            self.assertEqual(node["type"], "n8n-nodes-base.httpRequest")
            self.assertNotIn("credentials", node)
            self.assertEqual(node["parameters"]["url"], "http://127.0.0.1:18765/demo")
            self.assertEqual(node["parameters"]["method"], "POST")
            self.assertEqual(json.loads(node["parameters"]["jsonBody"]), {"case": case})


def run_n8n(*args):
    subprocess.run(["n8n", *args], check=True, timeout=180)


def main():
    bridge.require_isolated_network()
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(LocalContract)
    if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
        raise SystemExit(1)
    version = subprocess.check_output(["n8n", "--version"], text=True, timeout=60)
    if VERSION not in version.splitlines():
        raise RuntimeError("Unexpected n8n version: " + version)
    cli = subprocess.check_output(["rbek-cli", "--version"], text=True, timeout=30)
    if cli.strip() != "RBEK 0.2.2":
        raise RuntimeError("Unexpected RBEK CLI version")
    with tempfile.TemporaryDirectory(prefix="rbek-n8n-state-") as tmp:
        # Never use the caller's existing n8n database.
        os.environ["N8N_USER_FOLDER"] = tmp
        os.environ["DB_TYPE"] = "sqlite"
        os.environ["N8N_DIAGNOSTICS_ENABLED"] = "false"
        os.environ["N8N_VERSION_NOTIFICATIONS_ENABLED"] = "false"
        os.environ["N8N_TEMPLATES_ENABLED"] = "false"
        os.environ["N8N_RUNNERS_ENABLED"] = "false"
        os.environ["N8N_LISTEN_ADDRESS"] = "127.0.0.1"
        os.environ["N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS"] = "true"
        results = []
        # The imported JSON is the exact public workflow; no credential import.
        input_file = pathlib.Path(tmp) / "import.json"
        input_file.write_text(json.dumps([json.loads((ROOT / "workflow.json").read_text())]))
        run_n8n("import:workflow", "--input=" + str(input_file))
        with bridge.make_server(local_enabled=True, results=results) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                run_n8n("execute", "--id=" + WORKFLOW_ID)
            finally:
                server.shutdown()
                thread.join(timeout=10)
        if [r["case"] for r in results] != list(bridge.CASES):
            raise RuntimeError("Workflow did not invoke exactly the expected cases in order")
        for result in results:
            _, requested, allowed, executed = bridge.CASES[result["case"]]
            assert result["execution_requested"] is requested
            assert result["policy_allowed"] is allowed
            assert result["executed"] is executed
            assert result["real_refund_performed"] is False
            if executed:
                assert all(result["evidence"][k] is True for k in bridge.TRUE_FIELDS)
                assert all(result["evidence"][k] is False for k in bridge.FALSE_FIELDS)
            else:
                assert result["evidence"] is None
        print("N8N_DENY_NO_EXECUTION=PASS")
        print("N8N_ALLOW_NO_REQUEST=PASS")
        print("N8N_BOUNDED_LOCAL_CLI_EXECUTION=PASS")
        print("N8N_LOCAL_HTTP_ONLY=PASS")
        print("N8N_EXTERNAL_PROVIDER_EXECUTION=NO")
        print("N8N_CERTIFICATION=PASS")


if __name__ == "__main__":
    main()
