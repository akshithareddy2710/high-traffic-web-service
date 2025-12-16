from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from app.processor import HighPerformanceProcessor
from app.monitoring import monitor_requests, get_metrics

app = FastAPI(title="High-Traffic Web Service")

# Add middleware for monitoring
app.middleware("http")(monitor_requests)

processor = HighPerformanceProcessor()

class RequestModel(BaseModel):
    items: List[str]

@app.post("/process")
async def process_data(request: RequestModel):
    result = await processor.process_concurrently(request.items)
    return {
        "status": "success",
        "processed_count": len(result),
        "results": result
    }

@app.get("/health")
def health_check():
    return {"status": "UP"}

@app.get("/metrics")
def metrics():
    return get_metrics()

