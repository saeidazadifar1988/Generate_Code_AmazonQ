# Task Tracker

A task management app with two interfaces:
- **CLI** (`task_tracker.py`) — interactive terminal-based tracker
- **Web app** (`app.py`) — Flask REST API with a browser-based UI

Tasks are assigned a priority from 1 (highest) to 5 (lowest) and displayed in priority order.

---

## Project Structure

```
code/
├── app.py               # Flask backend (REST API)
├── task_tracker.py      # CLI version
├── requirements.txt     # Python dependencies
├── tasks.json           # Auto-generated task storage (created on first use)
└── templates/
    └── index.html       # Frontend UI
```

---

## Requirements

- Python 3.7+
- Flask (web app only)

---

## Setup

**1. Install dependencies**

```bash
pip install -r requirements.txt
```

---

## Running the Web App

```bash
python app.py
```

Then open your browser at `http://127.0.0.1:5000`.

### Features
- Add a task with a name and priority (P1–P5)
- View all tasks sorted by priority
- Delete any task with one click
- Tasks persist to `tasks.json` between sessions

---

## Running the CLI

```bash
python task_tracker.py
```

### Menu Options

| Option | Description                        |
|--------|------------------------------------|
| 1      | Add a task (name + priority 1–5)   |
| 2      | List all tasks sorted by priority  |
| 3      | Remove a task by its list number   |
| 4      | Exit                               |

> Note: The CLI stores tasks in memory only — tasks are lost when the program exits.

---

## API Reference

| Method   | Endpoint          | Description                              |
|----------|-------------------|------------------------------------------|
| `GET`    | `/`               | Serves the frontend UI                   |
| `GET`    | `/tasks`          | Returns all tasks sorted by priority     |
| `POST`   | `/tasks`          | Adds a new task                          |
| `DELETE` | `/tasks/<index>`  | Deletes task at the given sorted index   |

### POST /tasks — Request Body

```json
{
  "name": "Buy groceries",
  "priority": 2
}
```

### Responses

| Status | Meaning                        |
|--------|--------------------------------|
| 200    | Success                        |
| 201    | Task created                   |
| 400    | Invalid input                  |
| 404    | Task index not found           |
