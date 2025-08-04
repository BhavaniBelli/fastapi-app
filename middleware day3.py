from fastapi import FastAPI, Request
from starlette.middleware.base import BaseHTTPMiddleware
import time

app = FastAPI()

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.time()
        response = await call_next(request)
        duration = time.time() - start
        print(f"{request.method} {request.url} took {duration:.4f}s")
        return response

app.add_middleware(LoggingMiddleware)

@app.get("/")
async def root():
    return {"message": "Check console for request time!"}
