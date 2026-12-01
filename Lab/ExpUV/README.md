# Experiment UV - Django Project

A Django project initialized and managed with UV. This experiment contains a Django project named `college` and a `students` application.

## Project Structure

```text
ExpUV/
└── college/
    ├── manage.py
    ├── pyproject.toml
    ├── uv.lock
    ├── db.sqlite3
    ├── config/
    │   ├── settings.py
    │   ├── urls.py
    │   ├── asgi.py
    │   └── wsgi.py
    └── students/
        ├── apps.py
        ├── models.py
        ├── views.py
        ├── admin.py
        └── tests.py
```

## Requirements

- Python 3.13 or newer
- UV
- Django 6.1.2

## Setup

From the `college` directory:

```powershell
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

## Useful Commands

```powershell
uv run python manage.py makemigrations
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py test
```