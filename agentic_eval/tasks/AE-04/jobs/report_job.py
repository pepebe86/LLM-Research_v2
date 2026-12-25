def build_daily_digest(store, day: str, amounts_cents: list[int], max_retries: int = 5) -> dict:
    """Record amounts for `day` using ONLY `store`'s SDK methods, retry on LedgerConflictErr,
    and return {"day": day, "count": int, "total_cents": int, "digest": str}.
    """
    raise NotImplementedError
