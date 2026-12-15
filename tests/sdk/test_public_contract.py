"""Public SDK contract smoke test; no model or external provider calls."""
from __future__ import annotations

import importlib.metadata
import inspect
import os
import pathlib
import shutil
import subprocess
import sys
import unittest

from rbek import CLIExecutionBinding, GovernedAction, Policy


class PublicSDKContract(unittest.TestCase):
    def setUp(self):
        self.policy = Policy.allow_if(
            "latitude >= -90 and latitude <= 90 "
            "and longitude >= -180 and longitude <= 180"
        )
        self.binding = CLIExecutionBinding(
            provider="open-meteo", capability="weather.current"
        )
        self.action = GovernedAction(
            "weather", policy=self.policy, binding=self.binding
        )

    def test_exact_sdk_and_cli_identity(self):
        self.assertEqual(importlib.metadata.version("rbek"), "0.3.0a3")
        self.assertNotEqual(sys.prefix, sys.base_prefix)
        cli = shutil.which("rbek-cli")
        self.assertIsNotNone(cli)
        self.assertEqual(
            pathlib.Path(cli).parent,
            pathlib.Path(os.environ["RBEK_CERT_BIN"]),
        )
        result = subprocess.run(
            [cli, "--version"], check=True, capture_output=True,
            text=True, timeout=30
        )
        self.assertEqual(result.stdout.strip(), "RBEK 0.2.2")

    def test_public_callable_surface(self):
        for method in (self.policy.evaluate, self.action.evaluate,
                       self.action.execute):
            self.assertTrue(callable(method))
            print("PUBLIC_SIGNATURE", method.__qualname__, inspect.signature(method))

    def test_local_policy_denial(self):
        result = self.action.evaluate(latitude=120.0, longitude=-16.92)
        self.assertEqual(result.status, "DENIED")
        self.assertIs(result.executed, False)

    def test_local_evaluation_never_claims_execution(self):
        result = self.action.evaluate(latitude=32.66, longitude=-16.92)
        self.assertNotEqual(result.status, "DENIED")
        self.assertIs(result.executed, False)


if __name__ == "__main__":
    unittest.main(verbosity=2)
