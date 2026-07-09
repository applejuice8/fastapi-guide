from fastapi import FastAPI, Depends, APIRouter, Header, HTTPException, status
from typing import Annotated

def verify_api_key(api_key: str = Header(...)):
    if api_key != 'abc123':
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid API Key')
    return api_key

# Reusable alias
APIKeyDeb = Annotated[str, Depends(verify_api_key)]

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
