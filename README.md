# LLM Message Budget Trimmer

Select the newest whole conversation turns under a supplied budget, preserving tool-call bundles.

A small, offline Python demonstration for reproducible experimentation. Inputs and outputs are local JSON. No real data, model service, or deployment is included.

## Run

Requires Python 3.11 or later; no third-party packages.

```bash
python app.py example.json
python -m unittest -v
```

Edit `example.json` or pass a different JSON file. Output is written to standard output; malformed inputs fail with an error. `test_app.py` covers edge cases and examples.

## Scope and limitations

The supplied costs are caller-provided estimates, not model token counts. Each turn is an indivisible user-defined bundle; this tool does not check tool-call semantics. If the newest turn exceeds budget, it returns no turns rather than skipping it.
