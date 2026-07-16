from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse

app = FastAPI()

class UserNotFoundException(Exception): # creating custom exception by inheriting Exception class
    def __init__(self,name:str): #init method to initialize the exception with the name of the user
        self.name = name

@app.exception_handler(UserNotFoundException) # custom exception handler 
# Whenever UserNotFoundException is raised anywhere in the application, call the following function.
def user_not_found_handler(request:Request, exc:UserNotFoundException): # handler method that will be called when the exception is raised
    return JSONResponse(
        status_code=404,
        content={
            "status":"error",
            "message":f"User {exc.name} not found"
        }
    )

@app.get("/user/{name}")
def get_user(name:str):
    if name != "mohit":
        raise UserNotFoundException(name)
    return{
        "name":name
    }