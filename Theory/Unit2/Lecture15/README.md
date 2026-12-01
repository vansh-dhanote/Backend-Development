# Lecture 15 - Data Modeling, CRUD, and Validation

Lecture 15 contains four practical tasks covering conceptual database design,
SQLAlchemy relationships and CRUD operations, MongoDB CRUD operations with
Mongoose, and API input validation with Pydantic.

## Objectives

- Design a conceptual data model and identify entity relationships.
- Define primary keys, foreign keys, and relationship cardinalities.
- Implement bidirectional ORM relationships.
- Perform CREATE, READ, UPDATE, and DELETE operations.
- Use schema validation for database documents and API request bodies.

## Directory Structure

```text
Lecture15/
├── Task1/
│   └── README.md
├── Task2/
│   └── app.py
├── Task3/
│   ├── app.js
│   └── package.json
├── Task4/
│   └── Validation.py
└── README.md
```

## Task 1 - E-Commerce Conceptual Data Model

The conceptual model describes an e-commerce system using four entities:

- `Customer`
- `Product`
- `Cart`
- `Order`

### Relationships

| Relationship | Cardinality |
|---|---|
| Customer to Cart | One-to-One |
| Customer to Order | One-to-Many |
| Cart to Product | Many-to-Many |
| Order to Product | Many-to-Many |

A customer owns a cart, places one or more orders, and both carts and orders
may contain products. Junction tables would normally be used to implement the
many-to-many relationships in a relational database.

## Task 2 - SQLAlchemy ORM and CRUD

`Task2/app.py` demonstrates a SQLAlchemy student management model using SQLite.

### Models

- `Department`
- `Student`
- `Course`
- `Enrollment`

### Relationships

- A department has many students.
- A department has many courses.
- A student can enroll in many courses.
- A course can have many students.
- `Enrollment` acts as an association table and stores `semester` and `grade`.

The `back_populates` option creates bidirectional relationships. For example,
`student.department` accesses a student's department, while
`department.students` accesses all students in that department.

### CRUD Example

The script demonstrates:

1. Creating a new student.
2. Reading CSE students.
3. Reading a student by ID.
4. Updating a student branch.
5. Optionally deleting a student.

The database is stored in `Task2/students.db`.

### Setup

From the repository root:

```powershell
pip install sqlalchemy
cd "D:\UPES_FILES\SEM 5\Backend\Theory\Unit2\Lecture15\Task2"
python app.py
```

The code creates the required tables automatically with
`Base.metadata.create_all(engine)`.

## Task 3 - MongoDB CRUD with Mongoose

`Task3/app.js` demonstrates CRUD operations for a `Student` document collection
using Node.js and Mongoose.

MongoDB must be running locally on port `27017`. The application connects to:

```text
mongodb://127.0.0.1:27017/student_management
```

### Student Schema

The schema includes:

- `name` - required string
- `email` - required, unique, lower-case email
- `branch` - CSE, ECE, IT, ME, or CE
- `enrollmentDate` - defaults to the current date
- `courses` - references to course document IDs

### Operations

The script performs operations in sequence:

1. Create a student.
2. Find students in the CSE branch.
3. Update the created student's branch to ECE.
4. Delete the student.
5. Close the Mongoose database connection.

### Setup

```powershell
cd "D:\UPES_FILES\SEM 5\Backend\Theory\Unit2\Lecture15\Task3"
npm install
node app.js
```

## Task 4 - Pydantic API Validation

`Task4/Validation.py` demonstrates request and response validation in FastAPI
using Pydantic models.

### Models

- `StudentCreate` validates incoming JSON request data.
- `StudentResponse` controls the JSON returned by the API.

### Validation Rules

| Field | Rule |
|---|---|
| `name` | Required; 1 to 100 characters |
| `email` | Required; valid email format |
| `branch` | Required; CSE, ECE, IT, ME, or CE |
| `enrollment_date` | Optional; defaults to today's date |

### Endpoint

```text
POST /students
```

Example JSON request:

```json
{
  "name": "Aarav",
  "email": "aarav@upes.ac.in",
  "branch": "CSE",
  "enrollment_date": "2024-08-01"
}
```

Successful requests return status `201` and validate the response against
`StudentResponse`.

### Setup

```powershell
pip install fastapi pydantic uvicorn email-validator
cd "D:\UPES_FILES\SEM 5\Backend\Theory\Unit2\Lecture15\Task4"
uvicorn Validation:app --reload
```

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## Key Comparison

| Technology | Database or Framework | Purpose |
|---|---|---|
| SQLAlchemy | SQLite | Relational ORM and CRUD |
| Mongoose | MongoDB | Document schema and CRUD |
| Pydantic | FastAPI | Request and response validation |

## Important Notes

- SQLAlchemy task data may be modified more than once because it creates a
  sample student each time the script runs.
- MongoDB must be installed and running before executing Task 3.
- The Pydantic task currently demonstrates validation and object creation but
  does not persist data to a database.