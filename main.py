from fastapi import FastAPI

app = FastAPI()

@app.get("/users")
def get_users(name : str = None): #optional parameter , in case no value is passed as query parameter , so just diplay NULL by default , dont throw error 
    return {"name" : name}