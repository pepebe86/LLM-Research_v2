import asyncio
from typing import Awaitable, Callable, TypeVar

T = TypeVar("T")

class AsyncSingleflightCache:
    """Async cache that must coalesce concurrent misses per key and prevent stale writes after invalidate()."""

    def __init__(self) -> None:
        self._data: dict[str, object] = {}

    async def get_or_load(self, key: str, loader: Callable[[], Awaitable[T]]) -> T:
        if key in self._data:
            return self._data[key]  # type: ignore[return-value]
        # BUG 1: no singleflight coalescing (concurrent callers invoke loader multiple times)
        # BUG 2: no generation guard against invalidate() racing with an in-flight loader
        value = await loader()
        self._data[key] = value
        return value

    def invalidate(self, key: str) -> None:
        self._data.pop(key, None)
