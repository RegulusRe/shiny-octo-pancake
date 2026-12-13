# Звіт до роботи
## Тема: Автоматизація запуску тестів через GitHub Actions
### Мета роботи: Навчитись створювати Workflow у GitHub Actions з шаблону та вручну, запускати їх вручну та за розкладом, використовувати декілька завдань, умови виконання та баджі

[![KN42 Python tests](https://github.com/RegulusRe/shiny-octo-pancake/actions/workflows/python-app.yml/badge.svg)](https://github.com/RegulusRe/shiny-octo-pancake/actions/workflows/python-app.yml)
[![KN42 Manual and scheduled workflow](https://github.com/RegulusRe/shiny-octo-pancake/actions/workflows/manual.yml/badge.svg)](https://github.com/RegulusRe/shiny-octo-pancake/actions/workflows/manual.yml)

---
### Виконання роботи
* Результати виконання завдання №1;
    1. У вкладці `Actions` обрав шаблон `Python application`, змінив назву на `KN42 Python tests` та закомітив файл [`.github/workflows/python-app.yml`](../.github/workflows/python-app.yml).
    1. Шаблон по кроках: `checkout` завантажує код репозиторію, `setup-python` встановлює Python, `Install dependencies` встановлює flake8 і pytest, `Lint with flake8` перевіряє код на помилки, `Test with pytest` запускає тести.
    1. Програма вивела значення ...
    ![alt text](Media/actions_list.png)

* Результати виконання завдання №2;
    1. Добавив крок, який запускає Python-файл [`lab.py`](./lab.py), та крок, який запускає тести з попередньої роботи
    ```python
    - name: Run Python
      run: |
        python ./08_github_actions/lab.py

    - name: Run integration tests
      run: |
        cd 04_integration_testing
        pytest -v
    ```
    1. Програма вивела значення ...
    ```
    Привіт, GitHub Actions!
    Python 3.12 на Linux
    1! = 1
    2! = 2
    3! = 6
    4! = 24
    5! = 120
    ```

* Результати виконання завдання №3;
    1. Добавив у файл [`.github/workflows/manual.yml`](../.github/workflows/manual.yml) ручний запуск з параметром `name` та запуск за розкладом щосереди о 14:30 UTC
    ```python
    on:
      workflow_dispatch:
        inputs:
          name:
            description: "Кого привітати"
            required: true
            default: "Executer"
            type: string
      schedule:
        - cron: '30 14 * * 3'
    ```
    1. Програма вивела значення ...
    ![alt text](Media/manual_run.png)

* Результати виконання завдання №4;
    1. Створив два Workflow з різними іменами: `KN42 Python tests` і `KN42 Manual and scheduled workflow`.
    1. Добавив у `manual.yml` три завдання
    ```python
    jobs:
      greet:
        name: Run first Job
        runs-on: ubuntu-latest
        steps:
          - name: First
            run: echo "First job started by ${{ github.event_name }}"
      second:
        name: Run Second Job
        runs-on: ubuntu-latest
        needs: greet
        steps:
          - name: Second
            run: echo "Second"
      scheduled_only:
        name: Run only on schedule
        runs-on: ubuntu-latest
        if: github.event_name == 'schedule'
        steps:
          - name: Scheduled
            run: echo "Запуск за розкладом"
    ```
    1. Програма вивела значення ...
    ![alt text](Media/jobs_result.png)

* Результати виконання завдання №5;
    1. Добавив
    ```python
    - name: Send greeting
      if: github.event.inputs.name != 'Executer' && github.event_name == 'workflow_dispatch'
      run: echo "Hello ${{ github.event.inputs.name }}"

    - name: Default greeting
      if: github.event.inputs.name == 'Executer'
      run: echo "Ім'я не передано, використано значення за замовчуванням"
    ```
    1. Програма вивела значення ...
    ```
    Hello Ростик
    ```
    1. При запуску з іменем `Ростик` крок `Send greeting` виконується, а `Default greeting` пропускається. Завдання `Run only on schedule` при ручному запуску пропускається (skipped).

* Результати виконання завдання №6;
    1. У вкладці `Actions` → `...` → `Create status badge` скопіював бадж і вставив на початок звіту.

---
### Висновок:
- ❓ Що зроблено в роботі;
    Створено два Workflow: з шаблону Python application (лінтер, запуск програми, тести) та власний з ручним запуском, параметром, розкладом cron, трьома завданнями та умовами if, додано баджі.
- ❓ Чи досягнуто мети роботи;
    Досягнута, Workflow запускаються автоматично, вручну та за розкладом.
- ❓ Які нові знання отримано;
    Вивчив синтаксис on (push, workflow_dispatch, schedule), вхідні параметри, jobs, needs, if, формат cron та баджі.
- ❓ Чи вдалось відповісти на всі питання задані в ході роботи;
    Так.
- ❓ Чи вдалося виконати всі завдання;
    Так, крім додаткового завдання з Codecov.
- ❓ Чи виникли складності у виконанні завдання;
    Кожне завдання (job) обов'язково потребує runs-on, без нього Workflow не запускається.
- ❓ Чи подобається такий формат здачі роботи (Feedback);
    Формат зручний для навчання.
- ❓ Побажання для покращення (Suggestions);
    Немає.
---
