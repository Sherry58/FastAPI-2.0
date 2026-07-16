from fastapi import FastAPI, status,HTTPException

app = FastAPI()

@app.post("/create_user",status_code= status.HTTP_201_CREATED) # this status code is for the response body 
                                            # the type of response coming from the backend 
def create_user():
    return{
        "message":"User Created"
    }

@app.get("/user")
def get_users():
    return{
        "status":"Success", # custom status from user 
        "message":"User Fetched",
        "data":{
            "name":"Mohit",
            "age":24
        }
    }

@app.get("/users/{user_id}") # using inbuilt HTTP response codes  and exception 
def get_user(user_id:int):
    if user_id != 1:
        raise HTTPException(
            status_code=404,
            detail="User Not Found"
        )
    return {
        "id":1,
        "name":"Mohit"
    }