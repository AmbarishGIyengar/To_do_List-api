from enum import IntEnum
from typing import List, Optional
from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException, Query
api = FastAPI()

class Priority(IntEnum):
    LOW = 3
    MEDIUM = 2
    HIGH = 1
class TodoBase(BaseModel):
    task: str = Field(...,min_length = 3, max_length=512,description = "Name of the task")
    completed: bool = Field(False, description="Completion status of the task")
    priority: Priority = Field(default=Priority.LOW, description="Priority level of the task")

class TodoCreate(TodoBase):
    pass
class Todo(TodoBase):
    id: int = Field(..., description="ID of the task")
    
class TodoUpdate(BaseModel):
    task: Optional[str] = Field(None, min_length=3, max_length=512, description="Name of the task")
    completed: Optional[bool] = Field(None, description="Completion status of the task")
    priority: Optional[Priority] = Field(None, description="Priority level of the task")



all_todos = [
    Todo(id=1, task="Buy groceries", completed=False, priority=Priority.LOW),
    Todo(id=2, task="Read a book", completed=True, priority=Priority.MEDIUM),
    Todo(id=3, task="play video game", completed=False, priority=Priority.HIGH),
    Todo(id=4, task="study", completed=True, priority=Priority.MEDIUM)
]


@api.get("/todos/{id}", response_model=Todo)
def get_todo(id: int):
    for todo in all_todos:
        if todo.id == id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@api.get("/todos",response_model=List[Todo])
def get_all_todos(first_n: Optional[int] = Query(None, ge=1)):
    if first_n is not None:
        return all_todos[:first_n]
    return all_todos


@api.post("/todos", response_model=Todo)
def create_todo(todo: TodoCreate):
    new_id = max((t.id for t in all_todos), default=0) + 1
    new_todo = Todo(id=new_id, **todo.model_dump())
    all_todos.append(new_todo)
    return new_todo


@api.put("/todos/{id}",response_model=Todo)
def update_todo(id: int, updated_fields: TodoUpdate):
    for todo in all_todos:
        if todo.id == id:
            # Only the fields the client sent, so a partial update leaves the rest alone
            for field, value in updated_fields.model_dump(exclude_unset=True, exclude_none=True).items():
                setattr(todo, field, value)
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

@api.delete("/todos/{id}", response_model=Todo)
def delete_todo(id: int):
    for index, todo in enumerate(all_todos):
        if todo.id == id:
            deleted_todo = all_todos.pop(index)
            return deleted_todo
    raise HTTPException(status_code=404, detail="Todo not found")
