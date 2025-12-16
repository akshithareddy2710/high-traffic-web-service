import asyncio
from typing import Any, List

from app.strategies import FastProcessingStrategy
from app.database import SessionLocal
from app.models import RequestLog
from app.cache import get_from_cache, set_to_cache


class HighPerformanceProcessor:
    def __init__(self):
        self.processing_strategy = FastProcessingStrategy()

    async def process_concurrently(self, items: List[Any]):
        tasks = [self.process_item(item) for item in items]
        return await asyncio.gather(*tasks)

    async def process_item(self, item: Any):
        cache_key = f"item:{item}"
        cached = get_from_cache(cache_key)

        db = SessionLocal()

        if cached:
            log = RequestLog(item=item, status="CACHED")
            db.add(log)
            db.commit()
            db.close()
            return {
                "status": "cached_response",
                "data": cached
            }

        result = await self.processing_strategy.process(item)
        set_to_cache(cache_key, result)

        log = RequestLog(item=item, status="PROCESSED")
        db.add(log)
        db.commit()
        db.close()

        return result

