'''
- A dependency is just a callable
- FastAPI calls and injects the return value into endpoint
- Use yield if need cleanup
'''


from fastapi import FastAPI, Depends, APIRouter, Header, HTTPException, status
from typing import Annotated


# ---------------------------------------------------------------------------
# Dependency
# ---------------------------------------------------------------------------
def verify_api_key(api_key: str = Header(...)):
    if api_key != 'abc123':
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid API Key')
    return api_key

# Reusable alias
APIKeyDeb = Annotated[str, Depends(verify_api_key)]


# ---------------------------------------------------------------------------
# Different level dependency
# ---------------------------------------------------------------------------
# App level
app = FastAPI(dependencies=[Depends(verify_api_key)])
app = FastAPI(dependencies=[APIKeyDeb])

# Router level
router = APIRouter(dependencies=[Depends(verify_api_key)])

# Route level
@app.get('/')
async def home(api_key: str = Depends(verify_api_key)): pass
async def home(api_key: Annotated[str, Depends(verify_api_key)]): pass
async def home(api_key: APIKeyDeb): pass


# ---------------------------------------------------------------------------
# Cached by default
# ---------------------------------------------------------------------------
@app.get('/')
async def home(
    api_key_1: str = Depends(verify_api_key),
    api_key_2: str = Depends(verify_api_key),   # Cached
    api_key_3: str = Depends(verify_api_key, use_cache=False),
): pass


# ---------------------------------------------------------------------------
# Dependency factory (Dependency with params)
# ---------------------------------------------------------------------------
def require_role(min_role_level: int):
    def dependency(x_role_level: int = Header(default=0)):
        if x_role_level < min_role_level:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f'Require role level >= {min_role_level}')
        return x_role_level
    return dependency


Role5Dep = Annotated[int, Depends(require_role(min_role_level=5))]


@app.get('/admin')
async def admin(role: Role5Dep):
    return
