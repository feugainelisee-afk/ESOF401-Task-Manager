
from flask import Flask, jsonify, request, Response
import logging
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Configure application logs
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

# Prometheus request counter
REQUEST_COUNT = Counter(
    "task_manager_requests_total",
    "Total number of HTTP requests",
    ["method", "endpoint", "status"]
)

# Record every HTTP request
@app.after_request
def record_request(response):
    REQUEST_COUNT.labels(
        request.method,
        request.path,
        response.status_code
    ).inc()
    return response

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

# Prometheus metrics endpoint
@app.route("/metrics")
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST
    )

# Run application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
