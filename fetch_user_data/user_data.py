import csv
from pathlib import Path
from decouple import config
from agents import function_tool


def fetch_user_data_function():
    path = config("PRIVATE_CSV_PATH", default="")
    if not path:
        raise ValueError("Set PRIVATE_CSV_PATH to a local CSV export")
    users = {}
    with Path(path).expanduser().open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            uid = (row.get("ID") or "").strip()
            if uid and uid not in users:
                users[uid] = {"id": uid, **{
                    field.lower(): (row.get(field) or "").strip()
                    for field in ("Name", "Email", "Phone", "Website")
                }}
    return list(users.values())


@function_tool
def fetch_user_data() -> list:
    """List available identifiers without returning the directory."""
    return [{"id": row["id"]} for row in fetch_user_data_function()]


@function_tool
def fetch_user_data_by_id(id: int) -> dict:
    """Look up an approved record for the model by ID."""
    if config("ALLOW_MODEL_LOOKUP", default="") != "yes":
        return {}
    return next((r for r in fetch_user_data_function() if r["id"] == str(id)), {})
