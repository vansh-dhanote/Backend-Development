# Experiment 15 (Version 2) - Improved Django To-Do Application

This version improves the basic Django todo project with whitespace validation,
POST-only state-changing routes, safe object lookup, custom static files, and
explicit database updates. It demonstrates stronger input and route handling
than the original Experiment 15 project.

## Features

- Show tasks ordered newest first
- Reject empty or whitespace-only titles
- Add tasks through a POST form
- Toggle completion with a POST-only route
- Delete tasks with a POST-only route
- Display a Django 404 response for missing task IDs
- Persist tasks in SQLite
- Serve custom CSS and a logo through Django static files

## Task Model

| Field | Type | Purpose |
|---|---|---|
| `title` | `CharField` | Task description |
| `completed` | `BooleanField` | Completion state |
| `created_at` | `DateTimeField` | Automatic creation timestamp |

## Routes

| Route | Method | Purpose |
|---|---|---|
| `/` | `GET` | Display all tasks |
| `/add/` | `GET`, `POST` | Show or submit the add-task form |
| `/toggle/<task_id>/` | `POST` | Toggle completion |
| `/delete/<task_id>/` | `POST` | Delete a task |

`@require_POST` prevents toggle and delete actions from running through a normal
GET request. `get_object_or_404` safely handles invalid task IDs.

## Project Structure

```text
Exp15(v2)/
└── django_todo_app/
    ├── manage.py
    ├── db.sqlite3
    ├── todo/
    │   ├── models.py
    │   ├── views.py
    │   ├── urls.py
    │   ├── static/todo/
    │   │   ├── css/style.css
    │   │   └── images/logo.png
    │   └── templates/todo/
    │       ├── task_list.html
    │       └── add_task.html
    └── todo_project/
        ├── settings.py
        ├── urls.py
        └── wsgi.py
```

## Requirements

- Python 3
- Django 6.1.2
- Windows PowerShell

A virtual environment is included at `django_todo_app\venv`.

## How to Run

Open PowerShell and run:

```powershell
cd "D:\UPES_FILES\SEM 5\Backend\Lab\Exp15(v2)\django_todo_app"
.\venv\Scripts\Activate.ps1
python manage.py migrate
python manage.py runserver
```

Visit:

```text
http://127.0.0.1:8000/
```

Stop the server with `Ctrl+C`.

## First-Time Database Setup

```powershell
python manage.py makemigrations todo
python manage.py migrate
```

The database file is [db.sqlite3](/D:/UPES_FILES/SEM%205/Backend/Lab/Exp15(v2)/django_todo_app/db.sqlite3).

## Usage

1. Open the home page.
2. Enter a task title and submit the form.
3. Empty or whitespace-only titles are ignored.
4. Toggle or delete a task using the displayed controls.

## Django Admin

Create an administrator account:

```powershell
python manage.py createsuperuser
```

Then open:

```text
http://127.0.0.1:8000/admin/
```

## Useful Commands

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
python manage.py test
python manage.py shell
```
