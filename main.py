from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel): # creating a schema for user
    name: str
    age: int

@app.post("/create-user")
def create_user(user:User): # data validation happens here
        
    return{
        "messsage": "user has been created",
        "data": user
    }