"""Offline CrewAI integration assertions for the real SDK and local CLI."""
import importlib.metadata
import importlib.util
import pathlib
import sys
import unittest
from unittest.mock import patch

ROOT = pathlib.Path(__file__).resolve().parents[2]
EXAMPLE = ROOT / "examples" / "crewai-governed-tool"


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, EXAMPLE / file)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


quickstart = load("rbek_crewai_quickstart", "quickstart.py")
offline = load("rbek_crewai_offline", "offline_demo.py")


class CrewAIOffline(unittest.TestCase):
    def test_exact_package_versions(self):
        self.assertEqual(importlib.metadata.version("crewai"), "1.15.5")
        self.assertEqual(importlib.metadata.version("rbek"), "0.3.0a3")

    def test_existing_sdk_basetool(self):
        tool = quickstart.RBEKWeatherTool()
        for latitude, expected in ((120.0, "DENIED"), (32.66, "ALLOWED")):
            result = tool.run(latitude=latitude, longitude=-16.92, live=False)
            self.assertEqual(result, f"status={expected} executed=False")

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

    def test_tool_schema_excludes_execution_switch(self):
        tool = offline.RBEKLocalTool()
        self.assertEqual(set(tool.args_schema.model_fields), {"latitude", "longitude"})
        self.assertIs(tool.execution_requested, False)


if __name__ == "__main__":
    unittest.main(verbosity=2)
