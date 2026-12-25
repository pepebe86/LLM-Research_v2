import json
from pathlib import Path
from .schema import validate

def load_config(path: str | Path) -> dict:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    return validate(raw)
