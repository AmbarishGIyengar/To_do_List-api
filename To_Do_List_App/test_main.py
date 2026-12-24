import copy

import pytest
from fastapi.testclient import TestClient

import main

client = TestClient(main.api)


@pytest.fixture(autouse=True)
def reset_todos():
    original = copy.deepcopy(main.all_todos)
    yield
    main.all_todos[:] = original


def test_partial_update_keeps_other_fields():
    res = client.put("/todos/1", json={"completed": True})
    assert res.status_code == 200
    assert res.json() == {"id": 1, "task": "Buy groceries", "completed": True, "priority": 3}
    assert client.get("/todos/1").json()["completed"] is True


def test_null_field_is_ignored():
    assert client.put("/todos/1", json={"task": None}).json()["task"] == "Buy groceries"


def test_create_works_when_list_is_empty():
    main.all_todos.clear()
    res = client.post("/todos", json={"task": "first task"})
    assert res.status_code == 200
    assert res.json()["id"] == 1


def test_first_n():
    assert len(client.get("/todos").json()) == 4
    assert len(client.get("/todos?first_n=2").json()) == 2
    assert client.get("/todos?first_n=-1").status_code == 422


def test_delete_then_404():
    assert client.delete("/todos/2").status_code == 200
    assert client.get("/todos/2").status_code == 404
    assert client.put("/todos/2", json={"completed": True}).status_code == 404
