
import time
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware

class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, calls_per_minute: int = 120):
        super().__init__(app)
        self.calls_per_minute = calls_per_minute
        self.clients = {}  # simple structure: {identifier: (count, window_start)}

    async def dispatch(self, request: Request, call_next):
        identifier = request.client.host if request.client else "anon"
        now = int(time.time())
        window = now // 60
        count, w = self.clients.get(identifier, (0, window))
        if w < window:
            count = 0
            w = window
        if count >= self.calls_per_minute:
            raise HTTPException(status_code=429, detail="Rate limit exceeded")
        self.clients[identifier] = (count + 1, w)
        response = await call_next(request)
        # Optionally add headers
        response.headers["X-RateLimit-Limit"] = str(self.calls_per_minute)
        response.headers["X-RateLimit-Remaining"] = str(max(0, self.calls_per_minute - (count + 1)))
        return response
