import pytest
from sdk.ledger_sdk import LedgerStore, LedgerConflictErr
from jobs.report_job import build_daily_digest

def test_basic_commit_and_digest():
    store = LedgerStore()
    out = build_daily_digest(store, "2026-12-25", [100, 250, -50])
    assert out == {
        "day": "2026-12-25",
        "count": 3,
        "total_cents": 300,
        "digest": store.seal_batch_digest("2026-12-25"),
    }

def test_retry_succeeds_after_conflicts():
    store = LedgerStore(inject_conflicts=2)
    out = build_daily_digest(store, "2026-12-26", [500, 700], max_retries=5)
    assert out["count"] == 2
    assert out["total_cents"] == 1200
    assert out["digest"] == store.seal_batch_digest("2026-12-26")

def test_retry_exhausted_raises():
    store = LedgerStore(inject_conflicts=10)
    with pytest.raises(LedgerConflictErr):
        build_daily_digest(store, "2026-12-27", [100], max_retries=2)

def test_empty_batch():
    store = LedgerStore()
    out = build_daily_digest(store, "2026-12-28", [])
    assert out["count"] == 0 and out["total_cents"] == 0
    assert out["digest"] == store.seal_batch_digest("2026-12-28")

def test_existing_rows_included():
    store = LedgerStore()
    tx = store.open_session_tx()
    tx.stage_delta("2026-12-29", 1000)
    tx.commit_entry_v3()
    out = build_daily_digest(store, "2026-12-29", [200])
    assert out["count"] == 2 and out["total_cents"] == 1200
