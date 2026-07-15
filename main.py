from fastapi import FastAPI


app = FastAPI()


@app.post("/create-user")
def create_user(name:str, age:int): # name and age are required parameters and data validation is also happening as we have specified the data type 
    return{
        "name" : name,
        "age" : age
    }