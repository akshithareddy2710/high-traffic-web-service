import redis
import json

# Redis connection (local)
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)

def get_from_cache(key: str):
    value = redis_client.get(key)
    if value:
        return json.loads(value)
    return None

def set_to_cache(key: str, value, ttl: int = 60):
    redis_client.setex(key, ttl, json.dumps(value))
