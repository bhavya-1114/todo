import unittest

from backend.app import create_app, db


class TaskApiTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app(
            {
                "TESTING": True,
                "SQLALCHEMY_DATABASE_URI": "sqlite://",
                "CORS_ORIGINS": ["http://localhost:5173"],
            }
        )
        self.client = self.app.test_client()
        with self.app.app_context():
            db.create_all()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def test_api_root_lists_endpoints(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["service"], "Daymark API")
        self.assertEqual(
            response.get_json()["endpoints"]["list_tasks"],
            "GET /api/tasks",
        )

    def test_create_and_list_tasks(self):
        response = self.client.post("/api/tasks", json={"title": "  Write tests  "})

        self.assertEqual(response.status_code, 201)
        task = response.get_json()
        self.assertEqual(task["title"], "Write tests")
        self.assertFalse(task["completed"])
        self.assertEqual(self.client.get("/api/tasks").get_json(), [task])

    def test_create_task_rejects_empty_or_long_title(self):
        empty = self.client.post("/api/tasks", json={"title": "  "})
        too_long = self.client.post("/api/tasks", json={"title": "x" * 201})

        self.assertEqual(empty.status_code, 400)
        self.assertEqual(too_long.status_code, 400)

    def test_update_and_delete_task(self):
        task = self.client.post("/api/tasks", json={"title": "Read"}).get_json()

        updated = self.client.patch(
            f"/api/tasks/{task['id']}", json={"completed": True}
        )
        deleted = self.client.delete(f"/api/tasks/{task['id']}")

        self.assertTrue(updated.get_json()["completed"])
        self.assertEqual(deleted.status_code, 204)
        self.assertEqual(self.client.get("/api/tasks").get_json(), [])

    def test_task_not_found_and_invalid_completion(self):
        missing = self.client.patch("/api/tasks/99", json={"completed": True})
        task = self.client.post("/api/tasks", json={"title": "Read"}).get_json()
        invalid = self.client.patch(
            f"/api/tasks/{task['id']}", json={"completed": "yes"}
        )

        self.assertEqual(missing.status_code, 404)
        self.assertEqual(invalid.status_code, 400)

    def test_api_allows_configured_frontend_origin(self):
        response = self.client.get(
            "/api/tasks", headers={"Origin": "http://localhost:5173"}
        )

        self.assertEqual(
            response.headers["Access-Control-Allow-Origin"],
            "http://localhost:5173",
        )


if __name__ == "__main__":
    unittest.main()
