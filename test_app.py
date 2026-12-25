
import unittest
from app import app, tasks


class TestTaskManager(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()
        tasks.clear()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "healthy")

    def test_add_task(self):
        response = self.client.post(
            "/tasks",
            json={"task": "Complete ESOF401 assignment"}
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json["task"], "Complete ESOF401 assignment")

    def test_view_tasks(self):
        self.client.post("/tasks", json={"task": "Study Python"})
        response = self.client.get("/tasks")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json), 1)

    def test_empty_task(self):
        response = self.client.post("/tasks", json={"task": ""})
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
