# api.py
from flask import Flask, request, jsonify
from database import DatabaseManager
from logic import validate_date

app = Flask(__name__)
db = DatabaseManager()


@app.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = db.fetch_tasks()
    result = []
    for t in tasks:
        result.append({
            "id": t[0],
            "title": t[1],
            "description": t[2],
            "due_date": str(t[3])
        })
    return jsonify(result)


@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.json

    valid, result = validate_date(data["due_date"])
    if not valid:
        return jsonify({"error": result}), 400

    db.insert_task(data["title"], data["description"], result)
    return jsonify({"message": "Task added"})


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    db.delete_task(task_id)
    return jsonify({"message": "Task deleted"})


if __name__ == "__main__":
    app.run(debug=True)