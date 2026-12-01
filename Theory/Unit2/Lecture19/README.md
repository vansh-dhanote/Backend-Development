# Lecture 19 - Student Management REST API

This lecture implements a RESTful student management API using FastAPI,
SQLAlchemy, Pydantic, and SQLite.

The API demonstrates database relationships, request validation, filtering,
pagination, CRUD operations, and nested student enrollment resources.

## Technologies

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic
- python-dotenv
- SQLite

## Project Structure

```text
Lecture19/
└── student_api/
    ├── .env
    ├── database.py
    ├── main.py
    ├── models.py
    ├── schemas.py
    ├── requirement.txt
    └── students.db
```

## Data Model

### Department

- `id`
- `name`
- `created_at`
- Related students
- Related courses

### Student

- `id`
- `name`
- `email`
- `branch`
- `enrollment_date`
- `department_id`
- `created_at`
- `updated_at`
- Related department and enrollments

### Course

- `id`
- `title`
- `credits`
- `department_id`
- `created_at`
- Related department and enrollments

### Enrollment

- `student_id`
- `course_id`
- `semester`
- `grade`
- `enrolled_at`

The enrollment table is an association model. It uses the student and course
IDs as a composite primary key and supports student-course relationships.

## Setup

Create and activate a virtual environment from the lecture directory:

```powershell
cd "D:\UPES_FILES\SEM 5\Backend\Theory\Unit2\Lecture19"
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r student_api\requirement.txt
```

Run the API:

```powershell
cd student_api
python main.py
```

The API starts at:

```text
http://127.0.0.1:8000
```

Open the interactive documentation at:

```text
http://127.0.0.1:8000/docs
```

## Database Configuration

`database.py` loads `DATABASE_URL` from the `.env` file. If no database URL is
provided, it uses:

```text
sqlite:///./students.db
```

Tables are created automatically when `main.py` starts.

## API Routes

### Students

| Method | Route | Description |
|---|---|---|
| `GET` | `/students` | List and filter students |
| `GET` | `/students/{student_id}` | Get one student |
| `POST` | `/students` | Create a student |
| `PUT` | `/students/{student_id}` | Update a student |
| `DELETE` | `/students/{student_id}` | Delete a student |

The student list endpoint supports:

- `branch` filtering
- `department_id` filtering
- `search` by name or email
- `page` and `limit` pagination

Example:

```text
GET /students?branch=CSE&page=1&limit=10&search=Aarav
```

Example create request:

```json
{
  "name": "Aarav",
  "email": "aarav@upes.ac.in",
  "branch": "CSE",
  "department_id": 1,
  "enrollment_date": "2024-08-01"
}
```

### Courses

| Method | Route | Description |
|---|---|---|
| `GET` | `/courses` | List courses |
| `POST` | `/courses` | Create a course |

Course filtering is available by `department_id` and `credits`.

### Enrollments

| Method | Route | Description |
|---|---|---|
| `GET` | `/students/{student_id}/enrollments` | List a student's enrollments |
| `POST` | `/students/{student_id}/enrollments` | Enroll a student in a course |
| `DELETE` | `/students/{student_id}/enrollments/{course_id}` | Remove an enrollment |

Example enrollment request:

```json
{
  "course_id": "CS101",
  "semester": "Fall 2024",
  "grade": "A"
}
```

## Validation

Pydantic validates incoming and outgoing data.

- Student names must contain 1 to 100 characters.
- Email addresses must use a valid email format.
- Branch values must be `CSE`, `ECE`, `IT`, `ME`, or `CE`.
- Course credits must be between 1 and 6.
- Student update fields are optional.

## Error Responses

The API returns appropriate HTTP status codes:

- `404` when a student, course, or enrollment is not found
- `409` for duplicate email addresses, duplicate courses, or duplicate
  enrollments
- `204` after successful deletion

## Notes

- SQLite data is stored in `student_api/students.db`.
- SQLAlchemy manages database relationships and transactions.
- Department creation and department listing routes are represented in the
  schemas but are not implemented as endpoints in `main.py`.