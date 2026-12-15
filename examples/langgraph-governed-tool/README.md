# LangGraph + RBEK

Keep LangGraph for orchestration. Put RBEK at the execution boundary.

## 60-second SDK quickstart

Install the framework and the published RBEK Python SDK:

```bash
python -m pip install -r requirements.txt
```

The example is built against:

```text
rbek==0.3.0a3
```

Run the default local business-policy proof:

```bash
python quickstart.py
```

The rule is intentionally readable:

```python
Policy.allow_if(
    "latitude >= -90 and latitude <= 90 "
    "and longitude >= -180 and longitude <= 180"
)
```

The default input uses latitude `120.0`, so `Policy.evaluate` returns `DENIED`
without performing provider execution.

Expected shape:

```text
local_policy_status: DENIED
local_policy_executed: False
```

`Policy.evaluate` is a local business-policy pre-check. It does not perform
provider execution and it should not be described as equivalent to the
canonical RBEK runtime gate.

## Offline local execution proof

Use the [supported CLI 0.2.2 installation](../../INSTALL.md) and a separate
CPython 3.12 environment with the pinned requirements. After installing
dependencies, run:

```bash
python offline_demo.py
```

This real LangGraph graph uses SDK 0.3.0a3 for local policy evaluation.
For an allowed, explicitly requested proposal, it invokes the documented
RBEK CLI customer-transform local action and checks the reported execution
and evidence fields. It performs no weather request, model call, database
action or external provider execution. A denial or an allowed proposal
without an execution request does not invoke the CLI.

The local positive path calls the CLI directly, not SDK
`GovernedAction.execute`. It does not certify SDK live provider dispatch.

## Real governed provider execution

The live path is retained for separate validation; it is not covered by the offline certification. Real governed provider execution requires the RBEK CLI:

```bash
curl -fsSL https://releases.rbekplatform.com/cli/stable/install.sh | bash
```

Then run:

```bash
python quickstart.py --live
```

The live path uses:

```python
CLIExecutionBinding(
    provider="open-meteo",
    capability="weather.current",
)
```

and crosses the RBEK execution boundary through:

```python
GovernedAction.execute(...)
```

LangGraph does not call Open-Meteo directly.

Your framework decides what to do. RBEK decides what may execute.

## Architecture

```text
LangGraph
   |
   v
GovernedAction
   |
   +--> Policy.evaluate      local business-policy check
   |
   +--> CLIExecutionBinding
            |
            v
        RBEK CLI
            |
            v
     governed execution
```

## Advanced governance proof

The lower-level CLI reference requires CLI 0.2.2:

```bash
./demo.sh
```

For the real external path (not part of offline certification):

```bash
./demo.sh --live
```

That advanced example exercises lower-level RBEK project, plan, gate and
evidence behavior and remains useful for studying the governance boundary.

The Python SDK quickstart is now the recommended first developer entry point.
