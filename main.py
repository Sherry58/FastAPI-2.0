from fastapi import FastAPI,Depends,Header,HTTPException

app = FastAPI()



# def common_logic():
#     return {
#         "message" : "common logic executed"
#     }

# @app.get("/home")
# def home(data = Depends(common_logic)): # one common function is reused wherever it is needed (injected)
#     return data


# def get_current_user():
#     return{
#         "message" : "user is authenticated"
#     }

# @app.get("/admin")
# def admin(user = Depends(get_current_user)):
#     return user

# @app.get("/dashboard")
# def dashboard(user = Depends(get_current_user)):
#     return user




def verifyToken(token:str = Header(None)):
    if token != "Sherry":
        raise HTTPException(
            status_code = 401,
            detail = "Invalid Token"
        )
    return{
        "message" : f"{token} is Valid User"
    } 
        
@app.get("/profile")
def profile(user = Depends(verifyToken)):
    return{
        "user" : user,
        "mesasge": "user profile fetched successfully"
    }        