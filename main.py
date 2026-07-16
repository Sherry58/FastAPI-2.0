from fastapi import FastAPI,Request
import time

app = FastAPI()


@app.middleware("http")
async def my_middleware(request:Request,call_next):
    print("Request Received")

    response = await call_next(request)

    print("Responce Sent")

    return response