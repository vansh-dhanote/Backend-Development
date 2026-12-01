# Experiments 7 and 8 - ES6 To-Do Application

This project is a browser-based task manager that demonstrates modern
JavaScript and DOM manipulation. It combines the HTML structure, CSS styling,
and ES6 application logic used in Experiments 7 and 8.

Tasks are held in JavaScript memory for the lifetime of the page. The project
does not use a database or local storage.

## Features

- Add a task with the Add button
- Add a task by pressing Enter
- Ignore empty or whitespace-only input
- Mark a task complete or incomplete by clicking its row
- Delete a task with its Delete button
- Render the task list dynamically after every state change
- Apply a strike-through style to completed tasks

## ES6 Concepts Demonstrated

- `let` and `const`
- Arrow functions
- JavaScript classes
- `Date.now()` task identifiers
- Array destructuring
- Array `map` and `filter` methods
- Spread syntax
- DOM element creation and event listeners
- Event delegation on the task list

## How the Application Works

1. The page loads `index.html` and imports `app.js`.
2. `Task` creates a task object containing an ID, title, and completed state.
3. `addTask()` validates the input and adds a task to the `tasks` array.
4. `renderTasks()` recreates the list items from the current task array.
5. Clicking a row toggles its completion state.
6. Clicking a Delete button removes the matching task.
7. The updated array is rendered immediately.

## Project Structure

```text
Exp7&8/
├── index.html
├── app.js
└── README.md
```

- `index.html` - page structure and embedded CSS
- `app.js` - state, event handling, and DOM rendering

## Requirements

- A modern web browser
- Optional: Python 3 for local hosting

No external JavaScript dependencies are required.

## How to Run

### Option 1 - Open directly

Open [index.html](/D:/UPES_FILES/SEM%205/Backend/Lab/Exp7&8/index.html)
in a browser.

### Option 2 - Start a local server

```powershell
cd "D:\UPES_FILES\SEM 5\Backend\Lab\Exp7&8"
python -m http.server 8000
```

Visit:

```text
http://localhost:8000/
```

Stop the server with `Ctrl+C`.

## Usage

1. Enter a task in the text field.
2. Click **Add** or press Enter.
3. Click a task row to toggle completion.
4. Click **Delete** to remove the task.

Reloading the browser clears the task list because task data is not persisted.