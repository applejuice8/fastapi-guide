import time
from fastapi import FastAPI, Request, status
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware.gzip import GZipMiddleware
from starlette.responses import JSONResponse


app = FastAPI()


# ---------------------------------------------------------------------------
# Simple middleware (Calculate time taken)
# ---------------------------------------------------------------------------
@app.middleware('http')
async def add_process_time_header(request: Request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)     # Code runs here

    response.headers['X-Process-Time'] = str(time.perf_counter() - start_time)
    return response


# ---------------------------------------------------------------------------
# Multiple middleware execution order (Inner to outer)
# ---------------------------------------------------------------------------
async def A(): pass
async def B(): pass
app.add_middleware(A)
app.add_middleware(B)
# B -> A -> Route -> A -> B


# ---------------------------------------------------------------------------
# Short circuit (Block IPs)
# ---------------------------------------------------------------------------
BLOCKED_IPS = {'1.2.3.4'}
MAINTENANCE_MODE = True

@app.middleware("http")
async def block_bad_ips(request: Request, call_next):
    client_ip = request.client.host if request.client else 'unknown'

    if client_ip in BLOCKED_IPS:
        return JSONResponse(status_code=status.HTTP_403_FORBIDDEN, content={'detail': 'IP blocked'})

    if MAINTENANCE_MODE and request.url.path != "/health":
        return JSONResponse(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, content={'detail': 'Down for maintenance'})

    return await call_next(request)


# ---------------------------------------------------------------------------
# Built in middleware
# ---------------------------------------------------------------------------
# Compress responses > 1000 bytes
app.add_middleware(GZipMiddleware, minimum_size=1000)

# CORS (Only allow certain url to call this API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=['https://example.com'],
    allow_credentials=True,
    allow_methods=['GET', 'POST'],
    allow_headers=['*'],
)
