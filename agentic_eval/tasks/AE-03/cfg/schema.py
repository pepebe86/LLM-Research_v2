from .migrate import migrate_v1_to_v2  # BUG: circular import with migrate.py

REQUIRED_KEYS = ("host", "port", "timeout_ms")

def validate(data: dict) -> dict:
    if data.get("version") == 1:
        data = migrate_v1_to_v2(data)
    missing = [k for k in REQUIRED_KEYS if k not in data]
    if missing:
        raise ValueError(f"Missing keys: {missing}")
    if not isinstance(data["port"], int) or not (1 <= data["port"] <= 65535):
        raise ValueError("Invalid port")
    if not isinstance(data["timeout_ms"], int) or data["timeout_ms"] <= 0:
        raise ValueError("Invalid timeout_ms")
    return data
