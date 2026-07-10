'''
- FastAPI is not written from scratch to handle HTTP
- Thin layer on top of Starlette (ASGI framework)
- Every FastAPI app is a Starlette app
- Starlette handles routing

class FastAPI(Starlette):
'''


from starlette.applications import Starlette
from starlette.routing import Route
from fastapi import FastAPI, APIRouter
from starlette.responses import PlainTextResponse, JSONResponse


# ---------------------------------------------------------------------------
# Starlette app
# ---------------------------------------------------------------------------
async def admin_home(request):
    return PlainTextResponse('Admin Home')

async def admin_hello(request):
    return JSONResponse({'message': 'Hello'})

starlette_app = Starlette(
    routes=[
        Route('/', admin_home),
        Route('/hello', admin_hello)
    ]
)


# ---------------------------------------------------------------------------
# Mount
# ---------------------------------------------------------------------------
'''
- APIRouter is FastAPI's equivalent of Starlette's Router
- Mount ()
- include_router() does not create a mount (Merges routes into the same app.router)

Mount
- Independent sub-app with its own middleware
- Mount creates a sub-tree
- Separate ASGI application (Own router, middleware, etc.)
- Can mount both FastAPI, Starlette app

Mount Docs
- Routes inside mount doesn't show up in parent's /docs
- Mounted apps generate its own OpenAPI schema
- http://127.0.0.1/v1/docs
'''
app = FastAPI()


# Router
v1 = APIRouter()

@v1.get('/hello')
async def hello_from_router():
    return {'msg': 'Hello from an APIRouter'}

app.include_router(v1, prefix='/api')


# Mount
app.mount('/admin', starlette_app)
app.mount('/v1', v1)
