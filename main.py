from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Address(BaseModel):
    city: str
    state: str
    pincode:int
    

class User(BaseModel): #nested structured schema 
    name:str
    age:int
    address:Address

@app.post("/create-user")
def create_user(user:User):
    return user