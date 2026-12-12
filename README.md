# jsonl-contract

A JSONL stream can look valid while individual rows quietly drift from the fields a consumer expects.

```text
python contract.py schema.json rows.jsonl
```

```text
valid: 2 invalid: 1
line 3: active expected bool
```

## How it works

The command loads a field-to-type map and checks each JSONL object against it. It reports the number of valid and invalid rows, then names each field whose value is missing or has the wrong type. The check covers flat objects and treats the schema and rows as local files.

## Test

```text
python test_contract.py
```

The tool uses only the Python standard library and local files.

Further work is tracked in [ROADMAP.md](ROADMAP.md).
