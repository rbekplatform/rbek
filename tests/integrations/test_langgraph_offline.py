"""Offline LangGraph integration assertions for the real SDK and local CLI."""
import importlib.metadata
import importlib.util
import pathlib
import sys
import unittest
from unittest.mock import patch

ROOT = pathlib.Path(__file__).resolve().parents[2]
EXAMPLE = ROOT / "examples" / "langgraph-governed-tool"


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, EXAMPLE / file)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


quickstart = load("rbek_langgraph_quickstart", "quickstart.py")
offline = load("rbek_langgraph_offline", "offline_demo.py")


class LangGraphOffline(unittest.TestCase):
    def test_exact_package_versions(self):
        self.assertEqual(importlib.metadata.version("langgraph"), "1.2.9")
        self.assertEqual(importlib.metadata.version("rbek"), "0.3.0a3")

    def test_existing_sdk_graph(self):
        for latitude, expected in ((120.0, "DENIED"), (32.66, "ALLOWED")):
            result = quickstart.graph.invoke({
                "latitude": latitude, "longitude": -16.92,
                "live": False, "status": "", "executed": False,
            })
            self.assertEqual(result["status"], expected)
            self.assertIs(result["executed"], False)

    def test_denial_never_invokes_cli(self):
        with patch.object(offline.subprocess, "run", side_effect=AssertionError("unexpected CLI call")):
            result = offline.proposal(120.0, True)
        self.assertEqual(result["policy_status"], "DENIED")
        self.assertIs(result["cli_invoked"], False)
        self.assertIs(result["local_execution_proven"], False)

    def test_allow_without_request_never_invokes_cli(self):
        with patch.object(offline.subprocess, "run", side_effect=AssertionError("unexpected CLI call")):
            result = offline.proposal(32.66, False)
        self.assertEqual(result["policy_status"], "ALLOWED")
        self.assertIs(result["cli_invoked"], False)
        self.assertIs(result["local_execution_proven"], False)

    def test_real_bounded_local_execution(self):
        result = offline.proposal(32.66, True)
        self.assertEqual(result["policy_status"], "ALLOWED")
        self.assertIs(result["sdk_executed"], False)
        self.assertIs(result["cli_invoked"], True)
        self.assertIs(result["local_execution_proven"], True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
