README for FastAPI Todo List Application
Overview
This is a simple Todo List API built with FastAPI and Pydantic. It manages a list of tasks with CRUD operations: create, read, update, and delete Todo items. The tasks have a priority level and completion status.

Features
Enum-based priority (LOW, MEDIUM, HIGH)

Validation of Todo item fields using Pydantic models

Get single Todo by ID

Get all Todos or limited number using query parameters

Create new Todo with auto-generated incremental ID

Update existing Todo fields selectively

Delete Todo by ID

Proper HTTP error handling with HTTPException for not found items

Installation
Clone the repository or copy the code files.

Install dependencies:

bash
pip install -r requirements.txt
Run the app:

bash
cd To_Do_List_App
uvicorn main:api --reload
Usage
The API exposes the following endpoints:

Get todo by ID
GET /todos/{id}

Returns the Todo item with the specified ID.

Returns HTTP 404 if not found.

Get all todos
GET /todos

Optional query parameter first_n to limit the number of results.

Returns all Todos if no parameter is provided.

Create new todo
POST /todos

Request body must include task name, completion status, and priority.

Returns the created Todo object with new ID.

Update todo
PUT /todos/{id}

Request body includes any Todo fields to update.

Partial updates are supported.

Returns updated Todo.

Returns HTTP 404 if ID not found.

Delete todo
DELETE /todos/{id}

Deletes the Todo with the specified ID.

Returns the deleted Todo.

Returns HTTP 404 if ID not found.

Data Model
TodoBase: Fields for task, completed (bool), and priority (enum).

TodoCreate: Inherits from TodoBase for creation requests.

Todo: TodoBase plus unique id.

TodoUpdate: Optional fields for partial update.

Priority Enum Values
HIGH = 1

MEDIUM = 2

LOW = 3

Error Handling
Errors for missing Todos are raised using FastAPI's HTTPException:

python
raise HTTPException(status_code=404, detail="Todo not found")
This returns appropriate HTTP status codes and error messages to the client.

Notes
The app uses an in-memory list all_todos to store Todos; data will not persist on server restart.

The update method manually sets attributes based on provided fields.

All response models are defined explicitly for clear API documentation.

Example Request-Response
bash
curl -X GET http://127.0.0.1:8000/todos/1
Response:

json
{
  "id": 1,
  "task": "Buy groceries",
  "completed": false,
  "priority": 3
}
This project is a great starting point for understanding FastAPI, Pydantic validation, and enum handling while building REST APIs

Tests
bash
pytest
