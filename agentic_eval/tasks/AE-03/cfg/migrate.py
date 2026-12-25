from .schema import REQUIRED_KEYS  # BUG: circular import with schema.py

def migrate_v1_to_v2(data: dict) -> dict:
    out = dict(data)
    # BUG: wrong field name "retry_ms" instead of "timeout_ms"
    if "retry_ms" in out and "timeout_ms" not in out:
        out["retry_ms"] = int(out["retry_ms"])
    out["version"] = 2
    return out
