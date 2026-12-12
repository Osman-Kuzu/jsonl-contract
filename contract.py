import argparse
import json

TYPE_NAMES = {"str": str, "int": int, "float": float, "bool": bool}


def validate(schema, rows):
    errors = []
    for line_number, row in enumerate(rows, 1):
        for field, type_name in schema.items():
            if field not in row:
                errors.append((line_number, f"{field} missing"))
                continue
            expected = TYPE_NAMES[type_name]
            value = row[field]
            if type_name == "float":
                valid = isinstance(value, (int, float)) and not isinstance(value, bool)
            else:
                valid = isinstance(value, expected) and not (type_name == "int" and isinstance(value, bool))
            if not valid:
                errors.append((line_number, f"{field} expected {type_name}"))
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("schema", type=argparse.FileType("r", encoding="utf-8"))
    parser.add_argument("rows", type=argparse.FileType("r", encoding="utf-8"))
    args = parser.parse_args()
    schema = json.load(args.schema)
    rows = [json.loads(line) for line in args.rows if line.strip()]
    errors = validate(schema, rows)
    print(f"valid: {len(rows) - len({line for line, _ in errors})} invalid: {len({line for line, _ in errors})}")
    for line, message in errors:
        print(f"line {line}: {message}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
