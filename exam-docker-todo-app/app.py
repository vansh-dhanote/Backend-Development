"""A small persistent Todo application using only Python's standard library."""
from __future__ import annotations

import json
import os
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

DATA_DIR = Path(os.environ.get("DATA_DIR", "/app/data"))
DATA_FILE = DATA_DIR / "todos.json"


def read_todos() -> list[dict]:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]\n", encoding="utf-8")
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        return []


def write_todos(todos: list[dict]) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    temporary = DATA_FILE.with_suffix(".tmp")
    temporary.write_text(json.dumps(todos, indent=2) + "\n", encoding="utf-8")
    temporary.replace(DATA_FILE)


class TodoHandler(BaseHTTPRequestHandler):
    def send_json(self, value, status=HTTPStatus.OK):
        payload = json.dumps(value).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def read_json(self):
        length = int(self.headers.get("Content-Length", "0"))
        try:
            return json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            return {}

    def do_GET(self):
        if urlparse(self.path).path == "/api/todos":
            return self.send_json(read_todos())
        if urlparse(self.path).path in ("/", "/index.html"):
            body = (Path(__file__).parent / "index.html").read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            return self.wfile.write(body)
        self.send_error(HTTPStatus.NOT_FOUND, "Not found")

    def do_POST(self):
        if urlparse(self.path).path != "/api/todos":
            return self.send_error(HTTPStatus.NOT_FOUND, "Not found")
        item = self.read_json()
        title = str(item.get("title", "")).strip()
        if not title:
            return self.send_json({"error": "A title is required."}, HTTPStatus.BAD_REQUEST)
        todos = read_todos()
        todo = {"id": max((x["id"] for x in todos), default=0) + 1, "title": title, "done": False}
        todos.append(todo)
        write_todos(todos)
        self.send_json(todo, HTTPStatus.CREATED)

    def do_PUT(self):
        parts = urlparse(self.path).path.split("/")
        if len(parts) != 4 or parts[:3] != ["", "api", "todos"]:
            return self.send_error(HTTPStatus.NOT_FOUND, "Not found")
        try:
            todo_id = int(parts[3])
        except ValueError:
            return self.send_json({"error": "Invalid id"}, HTTPStatus.BAD_REQUEST)
        update = self.read_json()
        todos = read_todos()
        for todo in todos:
            if todo["id"] == todo_id:
                if "title" in update and str(update["title"]).strip():
                    todo["title"] = str(update["title"]).strip()
                if "done" in update:
                    todo["done"] = bool(update["done"])
                write_todos(todos)
                return self.send_json(todo)
        self.send_json({"error": "Todo not found"}, HTTPStatus.NOT_FOUND)

    def do_DELETE(self):
        parts = urlparse(self.path).path.split("/")
        if len(parts) != 4 or parts[:3] != ["", "api", "todos"]:
            return self.send_error(HTTPStatus.NOT_FOUND, "Not found")
        try:
            todo_id = int(parts[3])
        except ValueError:
            return self.send_json({"error": "Invalid id"}, HTTPStatus.BAD_REQUEST)
        todos = read_todos()
        remaining = [todo for todo in todos if todo["id"] != todo_id]
        if len(remaining) == len(todos):
            return self.send_json({"error": "Todo not found"}, HTTPStatus.NOT_FOUND)
        write_todos(remaining)
        self.send_response(HTTPStatus.NO_CONTENT)
        self.end_headers()

    def log_message(self, format, *args):
        print("%s - %s" % (self.address_string(), format % args), flush=True)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "3000"))
    print(f"Todo app listening on 0.0.0.0:{port}; data: {DATA_FILE}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), TodoHandler).serve_forever()
