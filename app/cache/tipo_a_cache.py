
import json
from typing import Optional, Dict, Any
from app.cache.redis_config import redis_manager

class TipoACache:

    @staticmethod
    async def get_registro_principal(registro_id: int) -> Optional[Dict[str, Any]]:
        key = f"food_:registro:{registro_id}"
        cached = await redis_manager.get(key)
        if cached:
            return json.loads(cached)
        return None

    @staticmethod
    async def set_registro_principal(registro_id: int, data: Dict[str, Any], expire: int = 600):
        key = f"food_:registro:{registro_id}"
        await redis_manager.set(key, json.dumps(data), expire)

    @staticmethod
    async def invalidate_registro(registro_id: int):
        key = f"food_:registro:{registro_id}"
        await redis_manager.delete(key)
