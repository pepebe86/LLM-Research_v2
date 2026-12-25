import asyncio
from cache.async_cache import AsyncSingleflightCache

def test_singleflight_coalesces():
    async def run():
        cache = AsyncSingleflightCache()
        calls = 0
        async def load():
            nonlocal calls
            calls += 1
            await asyncio.sleep(0.05)
            return "val"
        res = await asyncio.gather(*(cache.get_or_load("k", load) for _ in range(5)))
        assert res == ["val"] * 5
        assert calls == 1
    asyncio.run(run())
