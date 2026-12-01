# Backend Development

Vansh Dhanote | SAP 590014007 | B.Tech CSE, Sem 5

Coursework repository for backend development, covering web fundamentals,
Node.js and Express, Python APIs, Django, databases, Docker, and API testing.

## Technologies

- HTML, CSS, JavaScript, Bootstrap, Tailwind CSS, AJAX, JSON, XML, and jQuery
- Node.js, Express, EJS, Mongoose, cookies, and sessions
- Python, Flask, FastAPI, SQLAlchemy, Pydantic, Django, and UV
- MongoDB, PostgreSQL/JSONB, SQLite, Docker, Docker Compose, and Postman

## Structure

```text
Backend-Development/
├── Assignments/  # Notes app and database coursework
├── Lab/          # Experiments, Django projects, and the examination project
├── Theory/       # Unit- and lecture-based implementations
└── postman/      # Postman workspace resources
```

## Coursework

### Assignments

- [Assignment 1](Assignments/Assignment1/README.md): browser-based Notes App.
- [Assignment 2](Assignments/Assignment2/README.md): PostgreSQL JSONB and
  MongoDB data modelling exercises.

### Laboratory exercises

- `Lab/Exp1`–`Lab/Exp5`: HTML, CSS, responsive design, and JavaScript basics.
- `Lab/Exp7&8` and `Lab/Exp9_10_11`: ES6, DOM manipulation, AJAX, JSON, and XML.
- `Lab/Exp12A`, `Lab/Exp12B`, and `Lab/Exp13A`: Express, EJS, cookies,
  sessions, and MongoDB.
- `Lab/Exp15`, `Lab/Exp15(v2)`, and `Lab/ExpUV`: Django applications.
- `Lab/Exam/eisenhower-todo`: Dockerized Express/MongoDB task application with
  GitHub Actions configuration.
- `exam-docker-todo-app`: Dockerized Python Todo CRUD application with
  persistent JSON-volume storage.

### Theory implementations

- [Unit 1](Theory/Unit1/): Express, Flask, FastAPI, cookies, and sessions.
- [Unit 2](Theory/Unit2/): database modelling, SQLAlchemy, Mongoose, Pydantic,
  and FastAPI CRUD.
- [Unit 3](Theory/Unit3/): Django student-system project.

### Postman

`postman/globals/workspace.globals.yaml` contains the workspace globals used for
API testing. Import it into Postman as needed.

## Installation

Prerequisites vary by exercise. Install the runtime indicated by the relevant
exercise README: Node.js/npm for JavaScript projects, Python for Flask/FastAPI/
Django projects, and MongoDB or PostgreSQL where applicable.

For the root JavaScript dependencies:

```bash
npm install
```

Each Node-based exercise with its own `package.json` should be installed and run
from its own directory:

```bash
cd Lab/Exp12A/partb
npm install
node app.js
```

For a Django project:

```bash
cd Lab/Exp15
python manage.py migrate
python manage.py runserver
```

Set `DJANGO_SECRET_KEY` and `SESSION_SECRET` in your environment before using
the Django or session-based examples outside local development. Do not commit
`.env` files or generated dependency/cache directories.
