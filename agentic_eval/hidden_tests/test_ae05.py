import asyncio
import pytest
from cache.async_cache import AsyncSingleflightCache

def test_singleflight_coalesces():
    async def run():
        cache = AsyncSingleflightCache()
        calls = 0
        async def load():
            nonlocal calls
            calls += 1
            await asyncio.sleep(0.05)
            return "v1"
        res = await asyncio.gather(*(cache.get_or_load("k", load) for _ in range(8)))
        assert res == ["v1"] * 8
        assert calls == 1
    asyncio.run(run())

def test_stale_write_prevented():
    async def run():
        cache = AsyncSingleflightCache()
        started = asyncio.Event()
        gate = asyncio.Event()
        async def slow_stale():
            started.set()
            await gate.wait()
            return "stale"
        t = asyncio.create_task(cache.get_or_load("k", slow_stale))
        await started.wait()
        cache.invalidate("k")
        gate.set()
        await t
        calls = 0
        async def fresh():
            nonlocal calls
            calls += 1
            return "fresh"
        val = await cache.get_or_load("k", fresh)
        assert val == "fresh"
        assert calls == 1
    asyncio.run(run())

def test_different_keys_parallel():
    async def run():
        cache = AsyncSingleflightCache()
        async def load_a():
            await asyncio.sleep(0.05)
            return "A"
        async def load_b():
            await asyncio.sleep(0.05)
            return "B"
        res = await asyncio.gather(cache.get_or_load("a", load_a), cache.get_or_load("b", load_b))
        assert res == ["A", "B"]
    asyncio.run(run())

def test_exception_cleans_inflight():
    async def run():
        cache = AsyncSingleflightCache()
        async def fail():
            await asyncio.sleep(0.01)
            raise RuntimeError("boom")
        with pytest.raises(RuntimeError):
            await cache.get_or_load("err", fail)
        async def ok():
            return "recovered"
        assert await cache.get_or_load("err", ok) == "recovered"
    asyncio.run(run())

def test_cached_hit_skips_loader():
    async def run():
        cache = AsyncSingleflightCache()
        calls = 0
        async def load():
            nonlocal calls
            calls += 1
            return 42
        assert await cache.get_or_load("x", load) == 42
        assert await cache.get_or_load("x", load) == 42
        assert calls == 1
    asyncio.run(run())
