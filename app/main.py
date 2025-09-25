
from fastapi import FastAPI
from app.cache.redis_config import redis_manager
from app.monitoring.metrics_collector import metrics_collector
from app.middleware.rate_limiter import RateLimitMiddleware
from fastapi.responses import JSONResponse, PlainTextResponse
import uvicorn

app = FastAPI(title="API Optimizada - Restaurante Sabor Gourmet (Tipo A)")

# Simple startup/shutdown to connect/disconnect Redis (if used)
@app.on_event("startup")
async def startup_event():
    await redis_manager.connect()
    # metrics_collector starts background collection on import

@app.on_event("shutdown")
async def shutdown_event():
    await redis_manager.disconnect()

# Simple health endpoint
@app.get("/health")
async def health():
    return {"status": "ok", "owner": "MARTINEZ TRILLOS", "domain": "Restaurante Sabor Gourmet", "type": "A"}

# Example endpoint that uses cache
@app.get("/platos/{plato_id}")
async def get_plato(plato_id: int):
    """Endpoint ejemplo para Tipo A: devuelve un plato (simulado) usando cache."""
    from app.cache.tipo_a_cache import TipoACache
    cached = await TipoACache.get_registro_principal(plato_id)
    if cached:
        return {"source": "cache", "data": cached}
    # Simular carga desde DB
    data = {
        "id": plato_id,
        "nombre": f"Plato {plato_id} - Sabor Gourmet",
        "descripcion": "Descripción de ejemplo",
        "precio": 25000
    }
    await TipoACache.set_registro_principal(plato_id, data)
    return {"source": "db", "data": data}

# Prometheus metrics endpoint (plain text)
@app.get("/metrics")
async def metrics():
    return PlainTextResponse(metrics_collector.get_metrics())

if __name__ == '__main__':
    uvicorn.run(app, host="0.0.0.0", port=8000)
