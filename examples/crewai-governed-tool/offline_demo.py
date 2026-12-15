"""CrewAI BaseTool, SDK local evaluation and bounded RBEK CLI execution.

No LLM invocation or external provider calls. The positive path invokes
the public local CLI contract directly, not GovernedAction.execute.
"""
from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel
from rbek import CLIExecutionBinding, GovernedAction, Policy


class Coordinates(BaseModel):
    latitude: float
    longitude: float


action = GovernedAction(
    "weather-proposal",
    policy=Policy.allow_if(
        "latitude >= -90 and latitude <= 90 "
        "and longitude >= -180 and longitude <= 180"
    ),
    binding=CLIExecutionBinding(
        provider="open-meteo", capability="weather.current"
    ),
)


class RBEKLocalTool(BaseTool):
    name: str = "rbek_local_transform"
    description: str = "Evaluate coordinates and optionally run a bounded local transformation."
    args_schema: Type[BaseModel] = Coordinates
    execution_requested: bool = False

    def _run(self, latitude: float, longitude: float) -> str:
        inputs = {"latitude": latitude, "longitude": longitude}
        decision = action.evaluate(**inputs)
        if decision.executed is not False:
            raise RuntimeError("SDK evaluation unexpectedly reported execution")
        if decision.status not in ("DENIED", "ALLOWED"):
            raise RuntimeError("Unrecognized local policy result")
        output = {
            "policy_status": decision.status,
            "sdk_executed": False,
            "cli_invoked": False,
            "local_execution_proven": False,
        }
        if decision.status == "DENIED" or not self.execution_requested:
            return json.dumps(output, sort_keys=True)

        with tempfile.TemporaryDirectory(prefix="rbek-crewai-local-") as tmp:
            completed = subprocess.run(
                [
                    "rbek-cli", "--output", "json", "quickstart", "customer-project",
                    "--target", str(Path(tmp) / "project"),
                    "--adapter-name", "customer-transform",
                    "--message", json.dumps(inputs, sort_keys=True, separators=(",", ":"), allow_nan=False),
                    "--execute",
                    "--acknowledgement", "I_ACKNOWLEDGE_RBEK_LOCAL_CONTROLLED_EXECUTION",
                ],
                check=True, capture_output=True, text=True, timeout=90,
            )
            payload = json.loads(completed.stdout)
            required_true = (
                "execution_performed", "provider_execution_performed",
                "workflow_execution_performed", "receipt_valid",
                "certification_valid", "allowlist_valid",
            )
            required_false = (
                "network_execution_performed", "database_execution_performed",
                "external_api_execution_performed",
            )
            if (payload.get("status") != "PASS"
                    or not all(payload.get(k) is True for k in required_true)
                    or not all(payload.get(k) is False for k in required_false)):
                raise RuntimeError("Bounded local execution was not proven")
            output.update(cli_invoked=True, local_execution_proven=True)
            return json.dumps(output, sort_keys=True)


def proposal(latitude: float, requested: bool) -> dict:
    tool = RBEKLocalTool(execution_requested=requested)
    return json.loads(tool.run(latitude=latitude, longitude=-16.92))


def main() -> None:
    denied = proposal(120.0, True)
    assert denied["policy_status"] == "DENIED"
    assert denied["cli_invoked"] is False
    assert denied["local_execution_proven"] is False
    print("CREWAI_SDK_DENY=PASS")
    pending = proposal(32.66, False)
    assert pending["policy_status"] == "ALLOWED"
    assert pending["cli_invoked"] is False
    assert pending["local_execution_proven"] is False
    print("CREWAI_ALLOW_NO_EXECUTION_REQUEST=PASS")
    allowed = proposal(32.66, True)
    assert allowed["policy_status"] == "ALLOWED"
    assert allowed["sdk_executed"] is False
    assert allowed["cli_invoked"] is True
    assert allowed["local_execution_proven"] is True
    print("CREWAI_BOUNDED_LOCAL_CLI_EXECUTION=PASS")
    print("CREWAI_SDK_PROVIDER_DISPATCH=NOT_TESTED")
    print("CREWAI_LLM_INVOCATION=NO")
    print("CREWAI_EXTERNAL_API_EXECUTION=NO")


if __name__ == "__main__":
    main()
