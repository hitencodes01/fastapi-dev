from fastapi import FastAPI
from models import Todo

app = FastAPI()


@app.get("/")
def greet():
    return "Hello World"

todos = [
    Todo(id = 1 , message = "First Task", is_completed = False),
    Todo(id = 2 , message = "Second Task"),
    Todo(id = 3 , message = "Third Task"),
    Todo(id = 4 , message = "Fourth Task"),
    ]

@app.get("/todos")
def get_todos():
    return todos

@app.get("/todos/{id}")
def get_todo(id : int):
    for todo in todos:
        if todo.id == id:
            return todo
    else:
        return "Todo Not Found"

@app.post("/todo")
def post_todo(todo : Todo):
    todos.append(todo)
    return todo

@app.put("/todos")
def update_todo(id : int , up_todo : Todo):
    for i in range(len(todos)):
        if todos[i].id == id :
            todos[i] = up_todo
            return todos[i]
    else :
        return "Todo not found"

@app.delete("/todos/{id}")
def delete_todo(id : int):
    for todo in todos:
        if todo.id == id:
            todos.remove(todo)
            return "Deleted Successfully"
    else:
        return "Todo not found"