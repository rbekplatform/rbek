"""LangGraph, SDK local evaluation and bounded RBEK CLI execution.

No model calls, weather calls or external provider execution.
The positive path invokes the public local CLI contract directly, not SDK
GovernedAction.execute. Coordinates are sample input for a local transform.
"""
from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path
from typing import TypedDict

from langgraph.graph import END, START, StateGraph
from rbek import CLIExecutionBinding, GovernedAction, Policy


class State(TypedDict):
    latitude: float
    longitude: float
    requested: bool
    policy_status: str
    sdk_executed: bool
    cli_invoked: bool
    local_execution_proven: bool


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


def evaluate(state: State) -> dict:
    result = action.evaluate(
        latitude=state["latitude"], longitude=state["longitude"]
    )
    if result.executed is not False:
        raise RuntimeError("SDK evaluation unexpectedly reported execution")
    return {"policy_status": result.status, "sdk_executed": result.executed}


def route(state: State) -> str:
    if state["policy_status"] == "DENIED" or not state["requested"]:
        return "stop"
    if state["policy_status"] != "ALLOWED":
        raise RuntimeError("Unrecognized local policy result")
    return "local"


def local_transform(state: State) -> dict:
    with tempfile.TemporaryDirectory(prefix="rbek-langgraph-local-") as tmp:
        result = subprocess.run(
            [
                "rbek-cli", "--output", "json", "quickstart", "customer-project",
                "--target", str(Path(tmp) / "project"),
                "--adapter-name", "customer-transform",
                "--message", json.dumps({
                    "latitude": state["latitude"], "longitude": state["longitude"]
                }, sort_keys=True, separators=(",", ":"), allow_nan=False),
                "--execute",
                "--acknowledgement", "I_ACKNOWLEDGE_RBEK_LOCAL_CONTROLLED_EXECUTION",
            ],
            check=True, capture_output=True, text=True, timeout=90,
        )
        payload = json.loads(result.stdout)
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
        return {"cli_invoked": True, "local_execution_proven": True}


builder = StateGraph(State)
builder.add_node("evaluate", evaluate)
builder.add_node("local", local_transform)
builder.add_edge(START, "evaluate")
builder.add_conditional_edges("evaluate", route, {"stop": END, "local": "local"})
builder.add_edge("local", END)
graph = builder.compile()


def proposal(latitude: float, requested: bool) -> State:
    return graph.invoke({
        "latitude": latitude, "longitude": -16.92, "requested": requested,
        "policy_status": "", "sdk_executed": False, "cli_invoked": False,
        "local_execution_proven": False,
    })


def main() -> None:
    denied = proposal(120.0, True)
    assert denied["policy_status"] == "DENIED"
    assert denied["cli_invoked"] is False
    assert denied["local_execution_proven"] is False
    print("LANGGRAPH_SDK_DENY=PASS")
    pending = proposal(32.66, False)
    assert pending["policy_status"] == "ALLOWED"
    assert pending["cli_invoked"] is False
    assert pending["local_execution_proven"] is False
    print("LANGGRAPH_ALLOW_NO_EXECUTION_REQUEST=PASS")
    allowed = proposal(32.66, True)
    assert allowed["policy_status"] == "ALLOWED"
    assert allowed["sdk_executed"] is False
    assert allowed["cli_invoked"] is True
    assert allowed["local_execution_proven"] is True
    print("LANGGRAPH_BOUNDED_LOCAL_CLI_EXECUTION=PASS")
    print("LANGGRAPH_SDK_PROVIDER_DISPATCH=NOT_TESTED")
    print("LANGGRAPH_EXTERNAL_API_EXECUTION=NO")


if __name__ == "__main__":
    main()
