# Middleware can be used for authentication purpose or runtime calculation for every request 

# async def of middleware lets other requests run simaltanously while the middleware is running to increase efficiency but the order of request that will be processed wll be same and even though during the async runtime other requests gets processed earlier but they will waut in buffert memory so that the request that was paused by middleware gets returned once and then the next already processed (if) gets executed in order depending upon the code structure 

from fastapi import FastAPI,Request
import time

app = FastAPI()

@app.middleware("http")

async def log_middleware(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request) # This line pauses the middleware. FastAPI now runs your endpoint.
    process_time = time.time() - start_time
    print(f"Path:{request.url.path} | Process Time:{process_time}")
    return response


