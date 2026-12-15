# Quickstart entry point

From the repository root:

```bash
bash examples/5-minute-quickstart/run.sh
```

This evaluates the synthetic policy without invoking a CLI. With the
[official CLI 0.2.2 installed](../../INSTALL.md), explicitly request a local action:

```bash
bash examples/5-minute-quickstart/run.sh --execute
```

The wrapper uses the checked-in Refund Governance example, with no automatic
installation or code download. It accepts only the documented flags, not
the historical positional project directory. See [Quickstart](../../QUICKSTART.md)
for the full developer path and validation limits. The directory name is
historical; no installation duration is guaranteed.
