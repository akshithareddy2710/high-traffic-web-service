import time
from fastapi import Request

REQUEST_COUNT = 0
TOTAL_RESPONSE_TIME = 0.0

async def monitor_requests(request: Request, call_next):
    global REQUEST_COUNT, TOTAL_RESPONSE_TIME

    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time

    REQUEST_COUNT += 1
    TOTAL_RESPONSE_TIME += process_time

    response.headers["X-Process-Time"] = str(round(process_time, 4))
    return response

def get_metrics():
    avg_time = 0
    if REQUEST_COUNT > 0:
        avg_time = TOTAL_RESPONSE_TIME / REQUEST_COUNT

    return {
        "total_requests": REQUEST_COUNT,
        "average_response_time_sec": round(avg_time, 4)
    }
