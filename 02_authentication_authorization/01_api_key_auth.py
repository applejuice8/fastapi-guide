'''
- API keys long and random (High entropy), fast cryptographic hash (SHA-256) enough
- Passwords need slow salted algorithms (bcrypt, argon2, scrypt) (Slow down brute forcing of low entropy secrets)
'''


import hashlib
import secrets
from fastapi import Depends, FastAPI, HTTPException, Security, status
from fastapi.routing import APIRouter
from fastapi.security import APIKeyHeader
from pydantic import BaseModel
from typing import Annotated


class ClientInfo(BaseModel):
    name: str
    scopes: list[str] = []


def hash_key(raw_key: str) -> str:
    return hashlib.sha256(raw_key.encode('utf-8')).hexdigest()


KEY_STORE: dict[str, ClientInfo] = {
    hash_key(secrets.token_hex(16)): 
        ClientInfo(name='mobile-app', scopes=['read']),
    hash_key(secrets.token_hex(16)):
        ClientInfo(name='admin-dashboard', scopes=['read', 'write', 'admin']),
}


# ---------------------------------------------------------------------------
# Authentication
# ---------------------------------------------------------------------------
'''
- Security() is subclass of Depends()
- Registers in OpenAPI schema as security schema
- Depends() still work, but no docs integration
'''

api_key_header = APIKeyHeader(
    name='X-API-Key',
    auto_error=False,   # Default error is HTTP_403_FORBIDDEN, but should be HTTP_401_UNAUTHORIZED
    description='Per-client API key. See server startup logs for demo values.',
)


APIKeySecurity = Annotated[str | None, Security(api_key_header)]


async def get_current_client(api_key: APIKeySecurity) -> ClientInfo:
    if api_key is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Missing API key: send it in the "X-API-Key" header',
            headers={'WWW-Authenticate': 'ApiKey'},     # Standard header clients look for to learn how to authenticate
        )

    # Deliberately vague detail message (Don't tell attacker whether key format was right but value was wrong vs totally malformed)
    client = KEY_STORE.get(hash_key(api_key))
    if client is None:
        raise HTTPException(status_code=401, detail='Invalid API key')
    return client


# ---------------------------------------------------------------------------
# Authorization
# ---------------------------------------------------------------------------
async def require_admin(client: ClientInfo = Depends(get_current_client)) -> ClientInfo:
    if 'admin' not in client.scopes:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f'Client "{client.name}" lacks the required "admin" scope',
        )
    return client


# ---------------------------------------------------------------------------
# Usage
# ---------------------------------------------------------------------------
app = FastAPI()

public_router = APIRouter()
secured_router = APIRouter(dependencies=[Depends(get_current_client)])
admin_router = APIRouter(dependencies=[Depends(require_admin)])

app.include_router(public_router)
app.include_router(secured_router)
app.include_router(admin_router)
