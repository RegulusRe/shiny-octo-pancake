# Звіт до роботи
## Тема: Інтеграційне тестування
### Мета роботи: Навчитись писати інтеграційні тести, які перевіряють спільну роботу вебмаршруту Flask, бази даних SQLite та файлової системи (JSON-файла)

---
### Виконання роботи
* Результати виконання завдання №1;
    1. Ввів
    ```python
    pip install flask pytest
    pytest -v
    ```
    1. Програма вивела значення ...
    ```
    collected 3 items

    test_app.py::test_create_task PASSED                 [ 33%]
    test_app.py::test_get_tasks PASSED                   [ 66%]
    test_app.py::test_create_task_requires_title PASSED  [100%]

    3 passed in 0.12s
    ```
    
* Результати виконання завдання №2;
    1. Добавив у `app.py` функцію, яка читає JSON-файл і повідомляє, якщо він пошкоджений
    ```python
    def load_exported_tasks(export_path: Path) -> list:
        try:
            data = json.loads(export_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            raise ValueError(f"Пошкоджений JSON-файл: {export_path}") from error
        if not isinstance(data, list):
            raise ValueError("Очікувався список завдань")
        return data
    ```
    1. Добавив тести
    ```python
    def test_export_empty_list(tmp_path):
        db_path = tmp_path / "tasks.db"
        export_path = tmp_path / "tasks.json"
        init_db(db_path)
        export_tasks(db_path, export_path)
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
    ```
    1. Програма вивела значення ...
    ```
    test_app.py::test_export_empty_list PASSED
    test_app.py::test_load_corrupted_json_raises PASSED
    test_app.py::test_export_overwrites_corrupted_file PASSED
    ```

* Результати виконання завдання №3;
    1. Добавив
    ```python
    def test_two_tasks_order_in_db(resources):
        client, db_path, _ = resources
        client.post("/tasks", json={"title": "Перше"})
        client.post("/tasks", json={"title": "Друге"})
        assert read_db(db_path) == [(1, "Перше"), (2, "Друге")]
    ```
    1. Програма вивела значення ...
    ```
    test_app.py::test_two_tasks_order_in_db PASSED
    ```

* Результати виконання завдання №4;
    1. Добавив
    ```python
    def test_post_without_title_field(resources):
        client, db_path, export_path = resources
        response = client.post("/tasks", json={"name": "немає title"})
        assert response.status_code == 400
        assert "error" in response.get_json()
        assert read_db(db_path) == []
        assert not export_path.exists()
    ```
    1. Програма вивела значення ...
    ```
    test_app.py::test_post_without_title_field PASSED
    test_app.py::test_post_blank_title PASSED
    test_app.py::test_get_tasks_empty PASSED
    ```

* Результати виконання завдання №5;
    1. Добавив маршрут у `app.py`
    ```python
    @app.delete("/tasks/<int:task_id>")
    def delete_task(task_id: int):
        with sqlite3.connect(db_path) as connection:
            cursor = connection.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            deleted = cursor.rowcount
        if not deleted:
            return jsonify({"error": f"Завдання {task_id} не знайдено"}), 404
        export_tasks(db_path, export_path)
        return jsonify({"deleted": task_id}), 200
    ```
    1. Добавив інтеграційний тест, який перевіряє видалення з бази та з JSON-файла
    ```python
    def test_delete_task_removes_from_db_and_json(resources):
        client, db_path, export_path = resources
        client.post("/tasks", json={"title": "Залишити"})
        client.post("/tasks", json={"title": "Видалити"})
        response = client.delete("/tasks/2")
        assert response.status_code == 200
        assert read_db(db_path) == [(1, "Залишити")]
        assert load_exported_tasks(export_path) == [{"id": 1, "title": "Залишити"}]
    ```
    1. Програма вивела значення ...
    ```
    test_app.py::test_delete_task_removes_from_db_and_json PASSED
    test_app.py::test_delete_missing_task_returns_404 PASSED
    ```

* Результати виконання завдання №6;
    1. Ввів
    ```python
    pytest -v
    ```
    1. Програма вивела значення ...
    ```
    collected 12 items

    test_app.py::test_create_task PASSED                                     [  8%]
    test_app.py::test_get_tasks PASSED                                       [ 16%]
    test_app.py::test_create_task_requires_title PASSED                      [ 25%]
    test_app.py::test_export_empty_list PASSED                               [ 33%]
    test_app.py::test_load_corrupted_json_raises PASSED                      [ 41%]
    test_app.py::test_export_overwrites_corrupted_file PASSED                [ 50%]
    test_app.py::test_two_tasks_order_in_db PASSED                           [ 58%]
    test_app.py::test_post_without_title_field PASSED                        [ 66%]
    test_app.py::test_post_blank_title PASSED                                [ 75%]
    test_app.py::test_get_tasks_empty PASSED                                 [ 83%]
    test_app.py::test_delete_task_removes_from_db_and_json PASSED            [ 91%]
    test_app.py::test_delete_missing_task_returns_404 PASSED                 [100%]

    12 passed in 0.14s
    ```


---
### Висновок:
- ❓ Що зроблено в роботі;
    Протестовано Flask-застосунок, який зберігає завдання в SQLite та експортує їх у JSON, додано маршрут DELETE та нові тести.
- ❓ Чи досягнуто мети роботи;
    Досягнута, тести перевіряють HTTP-відповідь, запис у базі та вміст JSON-файла.
- ❓ Які нові знання отримано;
    Вивчив fixture tmp_path, тестовий клієнт Flask та різницю між юніт-, інтеграційним і системним тестуванням.
- ❓ Чи вдалось відповісти на всі питання задані в ході роботи;
    Так.
- ❓ Чи вдалося виконати всі завдання;
    Так.
- ❓ Чи виникли складності у виконанні завдання;
    Ні.
- ❓ Чи подобається такий формат здачі роботи (Feedback);
    Формат зручний для навчання.
- ❓ Побажання для покращення (Suggestions);
    Немає.
---
