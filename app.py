"""
Flask web application for the Task Tracker.

Provides a REST API to create, list, and delete tasks.
Tasks are persisted to a local JSON file (tasks.json).

Routes:
    GET  /              - Serves the frontend UI.
    GET  /tasks         - Returns all tasks sorted by priority.
    POST /tasks         - Adds a new task.
    DELETE /tasks/<int> - Removes a task by its sorted index.
"""

import json
import os
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
TASKS_FILE = "tasks.json"


def load_tasks():
    """Load and return tasks from the JSON file. Returns an empty list if the file does not exist."""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    """Persist the given list of tasks to the JSON file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f)


@app.route("/")
def index():
    """Serve the main frontend page."""
    return render_template("index.html")


@app.route("/tasks", methods=["GET"])
def get_tasks():
    """Return all tasks sorted by priority (ascending) as a JSON array."""
    tasks = load_tasks()
    tasks.sort(key=lambda x: x["priority"])
    return jsonify(tasks)


@app.route("/tasks", methods=["POST"])
def add_task():
    """
    Add a new task.

    Expects a JSON body with:
        name (str): Non-empty task name.
        priority (int): Priority level between 1 and 5.

    Returns:
        201 with a success message on success.
        400 with an error message on invalid input.
    """
    data = request.get_json()
    name = data.get("name", "").strip()
    priority = data.get("priority")
    if not name or priority is None:
        return jsonify({"error": "Name and priority are required."}), 400
    priority = int(priority)
    if not (1 <= priority <= 5):
        return jsonify({"error": "Priority must be between 1 and 5."}), 400
    tasks = load_tasks()
    tasks.append({"name": name, "priority": priority})
    save_tasks(tasks)
    return jsonify({"message": "Task added."}), 201


@app.route("/tasks/<int:index>", methods=["DELETE"])
def delete_task(index):
    """
    Delete a task by its index in the priority-sorted task list.

    Args:
        index (int): Zero-based index of the task to remove.

    Returns:
        200 with a success message on success.
        404 with an error message if the index is out of range.
    """
    tasks = load_tasks()
    tasks.sort(key=lambda x: x["priority"])
    if index < 0 or index >= len(tasks):
        return jsonify({"error": "Invalid task index."}), 404
    tasks.pop(index)
    save_tasks(tasks)
    return jsonify({"message": "Task removed."})


if __name__ == "__main__":
    app.run(debug=True)
