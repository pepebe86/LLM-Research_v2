from sdk.ledger_sdk import LedgerStore
from jobs.report_job import build_daily_digest

def test_basic_digest():
    store = LedgerStore()
    out = build_daily_digest(store, "2026-12-25", [100, 250])
    assert out["day"] == "2026-12-25"
    assert out["count"] == 2
    assert out["total_cents"] == 350
    assert out["digest"] == store.seal_batch_digest("2026-12-25")
