from fastapi import FastAPI,Depends

app = FastAPI()



# def common_logic():
#     return {
#         "message" : "common logic executed"
#     }

# @app.get("/home")
# def home(data = Depends(common_logic)): # one common function is reused wherever it is needed (injected)
#     return data


def get_current_user():
    return{
        "message" : "user is authenticated"
    }

@app.get("/admin")
def admin(user = Depends(get_current_user)):
    return user

@app.get("/dashboard")
def dashboard(user = Depends(get_current_user)):
    return user

    