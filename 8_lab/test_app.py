import json
import sqlite3

import pytest

from app import create_app, export_tasks, init_db, load_exported_tasks


@pytest.fixture
def resources(tmp_path):
    db_path = tmp_path / "tasks.db"
    export_path = tmp_path / "tasks.json"
    app = create_app(db_path, export_path)
    return app.test_client(), db_path, export_path


def read_db(db_path):
    with sqlite3.connect(db_path) as connection:
        return connection.execute("SELECT id, title FROM tasks ORDER BY id").fetchall()


# ---------- Базові тести з прикладу ----------

def test_create_task(resources):
    client, db_path, export_path = resources

    response = client.post("/tasks", json={"title": "Вивчити pytest"})

    assert response.status_code == 201
    assert response.get_json()["title"] == "Вивчити pytest"
    with sqlite3.connect(db_path) as connection:
        row = connection.execute("SELECT title FROM tasks").fetchone()
    assert row == ("Вивчити pytest",)
    assert json.loads(export_path.read_text(encoding="utf-8"))[0]["title"] == "Вивчити pytest"


def test_get_tasks(resources):
    client, _, _ = resources
    client.post("/tasks", json={"title": "Перше завдання"})
    client.post("/tasks", json={"title": "Друге завдання"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert [task["title"] for task in response.get_json()] == [
        "Перше завдання",
        "Друге завдання",
    ]


def test_create_task_requires_title(resources):
    client, _, export_path = resources

    response = client.post("/tasks", json={})

    assert response.status_code == 400
    assert not export_path.exists()


# ---------- ⭐ Тестування файлів ----------

def test_export_empty_list(tmp_path):
    db_path = tmp_path / "tasks.db"
    export_path = tmp_path / "tasks.json"
    init_db(db_path)

    export_tasks(db_path, export_path)

    assert export_path.exists()
    assert load_exported_tasks(export_path) == []


def test_load_corrupted_json_raises(tmp_path):
    export_path = tmp_path / "tasks.json"
    export_path.write_text("{ це не JSON", encoding="utf-8")

    with pytest.raises(ValueError):
        load_exported_tasks(export_path)


def test_export_overwrites_corrupted_file(resources):
    client, _, export_path = resources
    export_path.write_text("[[[ пошкоджено", encoding="utf-8")

    client.post("/tasks", json={"title": "Відновити файл"})

    assert load_exported_tasks(export_path) == [{"id": 1, "title": "Відновити файл"}]


# ---------- ⭐ Тестування бази даних ----------

def test_two_tasks_order_in_db(resources):
    client, db_path, _ = resources

    client.post("/tasks", json={"title": "Перше"})
    client.post("/tasks", json={"title": "Друге"})

    assert read_db(db_path) == [(1, "Перше"), (2, "Друге")]


# ---------- ⭐ Тестування вебзастосунку ----------

def test_post_without_title_field(resources):
    client, db_path, export_path = resources

    response = client.post("/tasks", json={"name": "немає title"})

    assert response.status_code == 400
    assert "error" in response.get_json()
    assert read_db(db_path) == []
    assert not export_path.exists()


def test_post_blank_title(resources):
    client, db_path, _ = resources

    response = client.post("/tasks", json={"title": "   "})

    assert response.status_code == 400
    assert read_db(db_path) == []


def test_get_tasks_empty(resources):
    client, _, _ = resources

    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.get_json() == []


# ---------- 🔥 DELETE /tasks/<id> ----------

def test_delete_task_removes_from_db_and_json(resources):
    client, db_path, export_path = resources
    client.post("/tasks", json={"title": "Залишити"})
    client.post("/tasks", json={"title": "Видалити"})

    response = client.delete("/tasks/2")

    assert response.status_code == 200
    assert response.get_json() == {"deleted": 2}
    assert read_db(db_path) == [(1, "Залишити")]
    assert load_exported_tasks(export_path) == [{"id": 1, "title": "Залишити"}]
    assert [t["title"] for t in client.get("/tasks").get_json()] == ["Залишити"]


def test_delete_missing_task_returns_404(resources):
    client, db_path, _ = resources
    client.post("/tasks", json={"title": "Єдине"})

    response = client.delete("/tasks/99")

    assert response.status_code == 404
    assert read_db(db_path) == [(1, "Єдине")]
