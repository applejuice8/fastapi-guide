import asyncio
import json
import os
from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import StreamingResponse, FileResponse


app = FastAPI()


# ---------------------------------------------------------------------------
# Simple stream
# ---------------------------------------------------------------------------
async def number_generator():
    for i in range(5):
        yield f'chunk {i}\n'
        await asyncio.sleep(0.5)

@app.get('/stream-numbers')
async def stream_numbers():
    return StreamingResponse(number_generator(), media_type='text/plain')


# ---------------------------------------------------------------------------
# Stream NDJSON (1 JSON object per line)
# ---------------------------------------------------------------------------
fake_records = [{'id': i, 'name': f'user_{i}'} for i in range(1, 6)]

async def ndjson_generator():
    for record in fake_records:
        yield json.dumps(record) + '\n'     # Must have newline
        await asyncio.sleep(0.5)

@app.get('/stream-ndjson')
async def stream_ndjson():
    return StreamingResponse(ndjson_generator(), media_type='application/x-ndjson')


# ---------------------------------------------------------------------------
# Stream token (LLM chat response)
# ---------------------------------------------------------------------------
async def llm_stream(prompt: str):
    response = f'You asked: "{prompt}". Here is a fake streamed answer, word by word.'
    for word in response.split(' '):
        yield word + ' '
        await asyncio.sleep(0.3)

@app.get('/chat')
async def chat():
    return StreamingResponse(llm_stream('hello'), media_type='text/plain')


