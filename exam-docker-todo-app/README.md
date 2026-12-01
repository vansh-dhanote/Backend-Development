# Persistent Docker Todo App

A small CRUD Todo application designed for the Backend Development final examination. It can create, view, mark complete (update), and delete tasks. Tasks are stored as JSON in `/app/data/todos.json`, so a host-mounted `docker-data` directory keeps them after a container is removed.

## Technologies

- Python 3.12, standard library HTTP server
- HTML, CSS, and browser JavaScript
- Docker

## Local setup (without Docker)

```powershell
$env:DATA_DIR = "./docker-data"
python app.py
```

Open `http://localhost:3000`.

## Build and run with Docker

From this project folder:

```powershell
docker build -t todo-app:v1 .
docker run -d `
  --name todo-app `
  -p 8080:3000 `
  -v "${PWD}/docker-data:/app/data" `
  todo-app:v1
```

Open `http://localhost:8080`. The image listens on `0.0.0.0:3000`; `-p 8080:3000` maps it to the host. The volume argument maps the local `docker-data` folder to `/app/data` inside the container, which is where `todos.json` is written.

## Test persistence

1. Add a task using the browser and confirm that `docker-data/todos.json` contains it.
2. Stop and remove the container:
   ```powershell
   docker stop todo-app
   docker rm todo-app
   ```
3. Run the same `docker run` command again using the same `docker-data` directory.
4. Refresh `http://localhost:8080`; the task remains available.

## Useful Docker commands

```powershell
docker images
docker ps
docker logs todo-app
docker exec -it todo-app sh
docker stop todo-app
docker rm todo-app
```

## Submission evidence

Take screenshots for: a successful `docker build`, `docker ps`, the browser UI, the `docker-data/todos.json` file, stopping/removing the container, recreating it, and the retained task. Save them in an `evidence/` folder if your instructor requires files with the submission.
