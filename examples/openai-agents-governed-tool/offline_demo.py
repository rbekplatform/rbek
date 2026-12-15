"""Offline OpenAI Agents SDK FunctionTool + RBEK SDK and local CLI.

No API keys, model invocation or Runner execution. The bounded positive
path invokes the public local CLI contract, not SDK provider dispatch.
"""
from __future__ import annotations

import asyncio
import json
import subprocess
import tempfile
from pathlib import Path

from agents import Agent, function_tool, set_tracing_disabled
from agents.tool_context import ToolContext
from rbek import CLIExecutionBinding, GovernedAction, Policy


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


def build_local_tool(*, execution_requested: bool = False):
    @function_tool(failure_error_function=None)
    def governed_local_transform(latitude: float, longitude: float) -> str:
        """Evaluate coordinates and optionally perform a bounded local transformation."""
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
        if decision.status == "DENIED" or not execution_requested:
            return json.dumps(output, sort_keys=True)

        with tempfile.TemporaryDirectory(prefix="rbek-agents-local-") as tmp:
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

    return governed_local_transform


async def invoke(tool, arguments: dict) -> str:
    # Direct local FunctionTool invocation, not a model-generated tool call.
    set_tracing_disabled(True)
    raw = json.dumps(arguments, allow_nan=False)
    context = ToolContext(
        context=None, tool_name=tool.name,
        tool_call_id="rbek-offline-reference", tool_arguments=raw,
    )
    return await tool.on_invoke_tool(context, raw)


def proposal(latitude: float, requested: bool) -> dict:
    tool = build_local_tool(execution_requested=requested)
    agent = Agent(name="RBEK offline reference", tools=[tool])
    assert len(agent.tools) == 1
    assert agent.tools[0] is tool
    raw = asyncio.run(invoke(agent.tools[0], {
        "latitude": latitude, "longitude": -16.92,
    }))
    return json.loads(raw)


def main() -> None:
    denied = proposal(120.0, True)
    assert denied["policy_status"] == "DENIED"
    assert denied["cli_invoked"] is False
    assert denied["local_execution_proven"] is False
    print("OPENAI_AGENTS_SDK_DENY=PASS")
    pending = proposal(32.66, False)
    assert pending["policy_status"] == "ALLOWED"
    assert pending["cli_invoked"] is False
    assert pending["local_execution_proven"] is False
    print("OPENAI_AGENTS_ALLOW_NO_EXECUTION_REQUEST=PASS")
    allowed = proposal(32.66, True)
    assert allowed["policy_status"] == "ALLOWED"
    assert allowed["sdk_executed"] is False
    assert allowed["cli_invoked"] is True
    assert allowed["local_execution_proven"] is True
    print("OPENAI_AGENTS_BOUNDED_LOCAL_CLI_EXECUTION=PASS")
    print("OPENAI_AGENTS_SDK_PROVIDER_DISPATCH=NOT_TESTED")
    print("OPENAI_AGENTS_RUNNER_EXECUTION=NO")
    print("OPENAI_AGENTS_LLM_INVOCATION=NO")
    print("OPENAI_AGENTS_EXTERNAL_API_EXECUTION=NO")


if __name__ == "__main__":
    main()
