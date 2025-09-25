
import redis.asyncio as aioredis
import os
from typing import Optional
from dotenv import load_dotenv
load_dotenv()

class RedisManager:
    def __init__(self):
        self.redis: Optional[aioredis.Redis] = None

    async def connect(self):
        if not self.redis:
            url = os.getenv("REDIS_URL", "redis://localhost:6379")
            self.redis = aioredis.from_url(url, encoding="utf-8", decode_responses=True)

    async def disconnect(self):
        if self.redis:
            await self.redis.close()
            self.redis = None

    async def get(self, key: str):
        if self.redis:
            return await self.redis.get(key)
        return None

    async def set(self, key: str, value: str, expire: int = 300):
        if self.redis:
            await self.redis.set(key, value, ex=expire)

    async def delete(self, key: str):
        if self.redis:
            await self.redis.delete(key)

redis_manager = RedisManager()
