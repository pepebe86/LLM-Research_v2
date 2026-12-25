import hashlib
from dataclasses import dataclass

class LedgerConflictErr(RuntimeError):
    """Raised when a commit conflicts with a concurrent writer; caller must retry."""

@dataclass
class LedgerEntry:
    day: str
    seq: int
    amount_cents: int

class _Tx:
    def __init__(self, store: "LedgerStore"):
        self._store = store
        self._staged: list[tuple[str, int]] = []
        self._closed = False

    def stage_delta(self, day: str, amount_cents: int) -> None:
        if self._closed:
            raise RuntimeError("Transaction already closed")
        self._staged.append((day, amount_cents))

    def commit_entry_v3(self) -> list[LedgerEntry]:
        if self._closed:
            raise RuntimeError("Transaction already closed")
        self._closed = True
        if self._store._inject_conflicts > 0:
            self._store._inject_conflicts -= 1
            raise LedgerConflictErr("Simulated optimistic lock conflict")
        committed = []
        for day, amt in self._staged:
            seq = len(self._store._entries.get(day, [])) + 1
            entry = LedgerEntry(day=day, seq=seq, amount_cents=amt)
            self._store._entries.setdefault(day, []).append(entry)
            committed.append(entry)
        return committed

class LedgerStore:
    def __init__(self, inject_conflicts: int = 0):
        self._entries: dict[str, list[LedgerEntry]] = {}
        self._inject_conflicts = inject_conflicts

    def open_session_tx(self) -> _Tx:
        return _Tx(self)

    def fetch_day_rows(self, day: str) -> list[LedgerEntry]:
        return list(self._entries.get(day, []))

    def seal_batch_digest(self, day: str) -> str:
        rows = self.fetch_day_rows(day)
        payload = "|".join(f"{r.seq}:{r.amount_cents}" for r in rows)
        return hashlib.sha256(f"{day}::{payload}".encode("utf-8")).hexdigest()
