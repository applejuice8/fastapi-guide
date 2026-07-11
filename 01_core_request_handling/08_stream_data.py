'''
- FastAPI builds entire response in memory, send when done
- Streaming sends/receives data in chunks as it becomes available
'''


import asyncio
import json
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
import httpx


app = FastAPI()


# ---------------------------------------------------------------------------
# Simple stream
# ---------------------------------------------------------------------------
async def number_generator():
    for i in range(10):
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


# ---------------------------------------------------------------------------
# Producer, consumer
# ---------------------------------------------------------------------------
'''
- If using synchronous, cannot consume own route
- /stream will block the one and only thread handling requests
- No additional thread to handle it (Waits forever)
'''
async def number_generator():
    for i in range(10):
        yield f'chunk {i}\n'
        await asyncio.sleep(0.5)


# Producer (Prints in server's terminal)
@app.get('/stream')
async def stream():
    return StreamingResponse(number_generator(), media_type='text/plain')


# Consumer (Prints in client's terminal)
@app.get('/consume')
async def consume(request: Request):
    base_url = str(request.base_url)

    async with httpx.AsyncClient(base_url=base_url) as client:
        async with client.stream('GET', '/stream') as stream:
            async for chunk in stream.aiter_text():
                print(f'Received: {chunk}')
    return {'status': 'Stream consumed'}
