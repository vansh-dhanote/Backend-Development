# Experiment 15 - Django To-Do Application

Experiment 15 is a server-rendered Django application for creating and
managing a persistent task list. Django handles routing, form processing,
templates, and SQLite database access.

## Features

- Display all tasks ordered newest first
- Create a task through a form
- Toggle a task between complete and incomplete
- Delete a task
- Persist tasks in SQLite
- Use Django migrations and the Django admin interface

## Task Model

The `Task` model contains:

| Field | Type | Purpose |
|---|---|---|
| `title` | `CharField` | Task description |
| `completed` | `BooleanField` | Completion state |
| `created_at` | `DateTimeField` | Automatic creation timestamp |

## Routes

| Route | Purpose |
|---|---|
| `/` | Display the task list |
| `/add/` | Show or submit the add-task form |
| `/toggle/<task_id>/` | Toggle task completion |
| `/delete/<task_id>/` | Delete a task |

## Project Structure

```text
Exp15/
├── manage.py
├── db.sqlite3
├── todo/
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── tests.py
│   └── templates/todo/
│       ├── task_list.html
│       └── add_task.html
└── todo_project/
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

- `todo/models.py` - defines the task database model
- `todo/views.py` - implements list, add, toggle, and delete operations
- `todo/urls.py` - connects URLs to view functions
- `todo/templates/todo/` - contains the rendered HTML pages
- `todo_project/settings.py` - configures Django and SQLite

## Requirements

- Python 3
- Django 6.1.2
- Windows PowerShell

A virtual environment named `venv` is included in this directory.

## How to Run

Open PowerShell and run:

```powershell
cd "D:\UPES_FILES\SEM 5\Backend\Lab\Exp15"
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

If migrations need to be rebuilt:

```powershell
python manage.py makemigrations todo
python manage.py migrate
```

The database file is [db.sqlite3](/D:/UPES_FILES/SEM%205/Backend/Lab/Exp15/db.sqlite3).

## Usage

1. Open the home page.
2. Add a task using the form.
3. Click a task action to toggle completion.
4. Delete tasks that are no longer needed.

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
