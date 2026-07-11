from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, HTTPException, status, Depends
from typing import Annotated


# ---------------------------------------------------------------------------
# Simple lifespan
# ---------------------------------------------------------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    print('Server starting up...')
    yield
    print('Server shutting down...')


app = FastAPI(lifespan=lifespan)


# ---------------------------------------------------------------------------
# Deprecated
# ---------------------------------------------------------------------------
@app.on_event('startup')
async def startup():
    print('Server starting up...')

@app.on_event('shutdown')
async def shutdown():
    print('Server shutting down...')


# ---------------------------------------------------------------------------
# Load once at startup, predict many times at request time
# ---------------------------------------------------------------------------
'''
- app.state is namespace object in FastAPI
- Store application-level data
'''
class FakeMLModel:
    def load(self): pass
    def predict(self, text: str): pass


@asynccontextmanager
async def lifespan(app: FastAPI):
    model = FakeMLModel()
    model.load()
    app.state.model = model

    yield   # Run code

    del app.state.model     # Cleanup


app = FastAPI(lifespan=lifespan)


# Model dependency
def get_model(request: Request) -> FakeMLModel:
    model = request.app.state.model
    if model is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail='Model not available')
    return model

ModelDep = Annotated[FakeMLModel, Depends(get_model)]


# Usage in route
@app.post('/predict')
async def predict(input: str, model: ModelDep):
    result = model.predict(input)
    return {'input': input, **result}
