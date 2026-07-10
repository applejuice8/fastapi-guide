from fastapi import FastAPI, BackgroundTasks, Depends
import time


app = FastAPI()


# ---------------------------------------------------------------------------
# Simple background task (Log actions)
# ---------------------------------------------------------------------------
def write_log(msg: str):
    time.sleep(3)
    print(msg)

@app.get('/predict')
async def predict(background_tasks: BackgroundTasks):
    background_tasks.add_task(write_log, 'endpoint called')
    return {'prediction': 10}


# ---------------------------------------------------------------------------
# Multiple tasks (Background tasks are sequential)
# ---------------------------------------------------------------------------
def step_1():
    print('Step 1: Cooking')
    time.sleep(5)
    print('Step 1: Done')

def step_2():
    print('Step 2: Serving')
    time.sleep(5)
    print('Step 2: Done')

def step_3():
    print('Step 3: Eating')
    time.sleep(5)
    print('Step 3: Done')

@app.get('/')
async def go_restaurant(background_tasks: BackgroundTasks):
    background_tasks.add_task(step_1)
    background_tasks.add_task(step_2)
    background_tasks.add_task(step_3)
    return {'status': 'process started in background'}
