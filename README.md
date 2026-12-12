# jsonl-contract

A JSONL stream can look valid while individual rows quietly drift from the fields a consumer expects.

```text
python contract.py schema.json rows.jsonl
```

```text
valid: 2 invalid: 1
line 3: active expected bool
```

The command exits with status 1. It checks flat JSON objects against a small local type map. It does not implement the full JSON Schema specification.

## Test

```text
python test_contract.py
```

The tool uses only the Python standard library and local files.

What is not built yet is listed in [ROADMAP.md](ROADMAP.md).
