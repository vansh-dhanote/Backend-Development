# Lecture 26 - Introduction to Django

Lecture 26 introduces the Django web framework through a basic student
management project. The project currently exposes a small JSON response from
the root URL and demonstrates Django project/app structure.

## Technologies

- Python
- Django 6.1.2
- SQLite

## Project Structure

```text
Lecture26/
├── student_system/
│   ├── manage.py
│   ├── db.sqlite3
│   ├── student_system/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   └── students/
│       ├── apps.py
│       ├── models.py
│       ├── views.py
│       ├── urls.py
│       ├── admin.py
│       └── tests.py
└── venv/
```

## Django Concepts Demonstrated

- Creating a Django project and application
- Registering an application in `INSTALLED_APPS`
- Defining URL patterns
- Writing function-based views
- Returning HTTP and JSON responses
- Configuring SQLite database settings
- Using the Django development server

## Setup

Activate the included virtual environment from `Lecture26`:

```powershell
cd "D:\UPES_FILES\SEM 5\Backend\Theory\Unit3\Lecture26"
.\venv\Scripts\Activate.ps1
```

Change to the Django project directory and run migrations:

```powershell
cd student_system
python manage.py migrate
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

The root route returns:

```json
{
  "message": "Welcome to the Student Management API",
  "version": "1.0",
  "status": "running"
}
```

The Django admin page is available at:

```text
http://127.0.0.1:8000/admin/
```

## Application Routes

The project URLs are currently configured in both `student_system/urls.py`
and `students/urls.py`.

| Route | Description |
|---|---|
| `/` | Returns a JSON status response |
| `/admin/` | Opens the Django administration interface |

## Current Implementation

The `students` application is present and registered, but `models.py` does not
yet define custom database models. The `index` view returns a JSON response
using Django's `JsonResponse` class.

The project uses SQLite by default through:

```text
db.sqlite3
```

## Useful Django Commands

```powershell
python manage.py runserver
python manage.py migrate
python manage.py makemigrations
python manage.py createsuperuser
python manage.py test
python manage.py shell
```
