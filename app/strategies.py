import asyncio
from abc import ABC, abstractmethod
from typing import Any

class ProcessingStrategy(ABC):
    @abstractmethod
    async def process(self, data: Any) -> Any:
        pass

class FastProcessingStrategy(ProcessingStrategy):
    async def process(self, data: Any) -> Any:
        await asyncio.sleep(0.1)
        return {"status": "fast_processed", "data": data}

class ThoroughProcessingStrategy(ProcessingStrategy):
    async def process(self, data: Any) -> Any:
        await asyncio.sleep(1.0)
        return {"status": "thorough_processed", "data": data}
