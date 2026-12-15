"""Offline FunctionTool integration with the installed SDK and local CLI."""
import asyncio
import importlib.metadata
import importlib.util
import os
import pathlib
import sys
import unittest
from unittest.mock import patch

from agents import Agent, FunctionTool

ROOT = pathlib.Path(__file__).resolve().parents[2]
EXAMPLE = ROOT / "examples" / "openai-agents-governed-tool"


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, EXAMPLE / file)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


quickstart = load("rbek_openai_agents_quickstart", "quickstart.py")
offline = load("rbek_openai_agents_offline", "offline_demo.py")


class OpenAIAgentsOffline(unittest.TestCase):
    def test_exact_package_versions_and_no_api_key(self):
        self.assertEqual(importlib.metadata.version("openai-agents"), "0.21.1")
        self.assertEqual(importlib.metadata.version("rbek"), "0.3.0a3")
        self.assertNotIn("OPENAI_API_KEY", os.environ)

    def test_original_function_tool(self):
        tool = quickstart.build_weather_tool(live=False)
        self.assertIsInstance(tool, FunctionTool)
        for latitude, expected in ((120.0, "DENIED"), (32.66, "ALLOWED")):
            result = asyncio.run(offline.invoke(tool, {
                "latitude": latitude, "longitude": -16.92,
            }))
            self.assertEqual(result, f"status={expected} executed=False")

    def test_agent_and_tool_schema_exclude_execution_switch(self):
        for tool in (quickstart.build_weather_tool(), offline.build_local_tool()):
            self.assertIsInstance(tool, FunctionTool)
            agent = Agent(name="RBEK offline reference", tools=[tool])
            self.assertIs(agent.tools[0], tool)
            self.assertEqual(set(tool.params_json_schema["properties"]), {"latitude", "longitude"})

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

    def test_missing_required_input_never_invokes_cli(self):
        tool = offline.build_local_tool(execution_requested=True)
        with patch.object(offline.subprocess, "run", side_effect=AssertionError("unexpected CLI call")) as cli:
            with self.assertRaises(Exception):
                asyncio.run(offline.invoke(tool, {"latitude": 32.66}))
            cli.assert_not_called()

    def test_real_bounded_local_execution(self):
        result = offline.proposal(32.66, True)
        self.assertEqual(result["policy_status"], "ALLOWED")
        self.assertIs(result["sdk_executed"], False)
        self.assertIs(result["cli_invoked"], True)
        self.assertIs(result["local_execution_proven"], True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
