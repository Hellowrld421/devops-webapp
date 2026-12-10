
import pytest
from unittest.mock import MagicMock

import app as app_module


@pytest.fixture
def client():
    app_module.app.config["TESTING"] = True

    with app_module.app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["status"] == "running"


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_get_tasks(client, monkeypatch):
    connection = MagicMock()
    connection.__enter__.return_value = connection
    connection.execute.return_value.fetchall.return_value = [
        (1, "Learn Docker Compose", False)
    ]

    monkeypatch.setattr(
        app_module, "get_db_connection", lambda: connection
    )

    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json == [
        {
            "id": 1,
            "title": "Learn Docker Compose",
            "completed": False
        }
    ]


def test_create_task(client, monkeypatch):
    connection = MagicMock()
    connection.__enter__.return_value = connection
    connection.execute.return_value.fetchone.return_value = (
        2, "Learn pytest", False
    )

    monkeypatch.setattr(
        app_module, "get_db_connection", lambda: connection
    )

    response = client.post(
        "/tasks",
        json={"title": "Learn pytest"}
    )

    assert response.status_code == 201
    assert response.json["title"] == "Learn pytest"


def test_create_task_without_title(client):
    response = client.post("/tasks", json={})

    assert response.status_code == 400
    assert response.json["error"] == "Title is required"

