"""Validate semantic metadata independently of the UI and API."""
import json

def parse_dictionary(content, columns):
    payload = json.loads(content)
    if not isinstance(payload, dict) or not isinstance(payload.get("columns"), list):
        raise ValueError("Expected an object containing a columns list.")
    rows = payload["columns"]
    fields = ("column", "suggested_name", "description")
    if any(not isinstance(row, dict) or any(
        not isinstance(row.get(field), str) for field in fields
    ) for row in rows):
        raise ValueError("Invalid dictionary row.")
    names = [row["column"] for row in rows]
    if len(names) != len(columns) or set(names) != set(columns):
        raise ValueError("Returned columns do not match the input schema.")
    by_name = {row["column"]: row for row in rows}
    return [{field: by_name[name][field] for field in fields} for name in columns]
