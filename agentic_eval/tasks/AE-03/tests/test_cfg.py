from pathlib import Path
from cfg.loader import load_config

def test_load_legacy():
    data = load_config(Path(__file__).parent.parent / "fixtures" / "legacy.json")
    assert data["version"] == 2
    assert data["timeout_ms"] == 1500
    assert "retry_ms" not in data
