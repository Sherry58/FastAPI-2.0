from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []

class Todo(BaseModel): #data validation schema 
    id:int
    title:str
    completed:bool

@app.post("/todos") #request body 
def create_todo(todo:Todo): #function to create a todo 
    todos.append(todo)
    return {"message":"TODO added","data":todo}

@app.get("/todos") #response body 
def get_todos(): #function to get all todos
    return todos

@app.get("/todos/{todo_id}") #path param with validation 
def get_todo(todo_id:int): #function to get a single todo 
    for todo in todos:
        if todo.id == todo_id:
            return todo
    return {"error":"Todo not found"}


class TodoUpdate(BaseModel):
    title: str
    completed: bool

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: TodoUpdate):
    for todo in todos:
        if todo.id == todo_id:
            todo.title = updated_todo.title
            todo.completed = updated_todo.completed

            return {
                "message": "Data Updated",
                "data": todo
            }
    return {"error": "Todo not found"}    

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            todos.remove(todo)
            return {"message": "Todo deleted"}

    return {"error": "Todo not found"}
    