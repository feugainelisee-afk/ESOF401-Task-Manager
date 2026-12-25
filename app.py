
from flask import Flask, jsonify, request
import logging

app = Flask(__name__)

# Configure application logs
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

tasks = []

# Home page
@app.route("/")
def home():
    return "Welcome to my ESOF401 Task Manager!"

# Health check
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "student_project": "ESOF401"
    })

# View and add tasks
@app.route("/tasks", methods=["GET", "POST"])
def manage_tasks():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        task_name = data.get("task")

        if not isinstance(task_name, str) or not task_name.strip():
            return jsonify({"error": "Task name is required"}), 400

        task = {
            "id": len(tasks) + 1,
            "task": task_name.strip(),
            "completed": False
        }

        tasks.append(task)
        app.logger.info("Task created: %s", task["task"])

        return jsonify(task), 201

    return jsonify(tasks)

# Run application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
