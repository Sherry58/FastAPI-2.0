from fastapi import FastAPI

app = FastAPI()

@app.get("/users")
def get_users(name : str = None): #optional parameter , in case no value is passed as query parameter , so just diplay NULL by default , dont throw error 
    return {"name" : name}

@app.get("/products")
def get_products(limit: int = 10): # setting default value to 10 , in case no value is passed as query parameter
    return {"limit" : limit}    

@app.get("/items")
def get_items(name:str = None , price:float = 0): #keeping optional parameter as name and default parameter as price as = 0    
    return {"name" : name , "price" : price}     