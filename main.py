from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name:str
    age:int
    password:str

class UserResponse(BaseModel):
    name:str
    age:int

@app.get("/user", response_model=UserResponse) #response model is the abstracted response which the front end will see coming from backend (for security,privacy)
def get_user(): # response body is the JSON data coming from backend upon the request dat called by frontend(JSON)
    return{
        "name":"Mohit",
        "age":2,
        "password":"123456"
    }