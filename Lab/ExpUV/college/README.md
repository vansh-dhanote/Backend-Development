# College Django Project

The College project is a Django application managed with UV. It includes the Django project configuration in `config` and a `students` application.

## Setup

```powershell
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

## Routes

- `/admin/` - Django administration