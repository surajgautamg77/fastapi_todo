from fastapi import FastAPI

from data.todo_list import todo_list

app = FastAPI()

@app.get("/")
def get():
    return {
            "data":todo_list,
            "message": "hello"
            }

@app.post("/")
def post(todo:dict):
    todo_list.append(todo)
    return todo