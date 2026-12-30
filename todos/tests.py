import json

from django.test import TestCase

from .models import Task


class TaskAPITests(TestCase):
    """Simple automated tests using Django's built-in TestCase.

    Each test runs against a temporary test database, so your real
    `db.sqlite3` file is never modified.
    """

    def setUp(self):
        self.task = Task.objects.create(
            title="Learn Django basics",
            description="Understand models, views, and URLs.",
            completed=False,
        )

    def test_api_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("endpoints", response.json())

    def test_create_and_list_tasks(self):
        response = self.client.post(
            "/api/tasks/",
            data=json.dumps(
                {
                    "title": "Build a To-Do API",
                    "description": "Use plain Django first.",
                    "completed": False,
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 201)
        created = response.json()
        self.assertEqual(created["title"], "Build a To-Do API")
        self.assertEqual(Task.objects.count(), 2)

        list_response = self.client.get("/api/tasks/")
        self.assertEqual(list_response.status_code, 200)
        tasks = list_response.json()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0]["id"], created["id"])

    def test_reject_invalid_input(self):
        missing_title = self.client.post(
            "/api/tasks/",
            data=json.dumps({"description": "No title"}),
            content_type="application/json",
        )
        self.assertEqual(missing_title.status_code, 400)
        self.assertIn("title", missing_title.json())

        blank_title = self.client.post(
            "/api/tasks/",
            data=json.dumps({"title": "   "}),
            content_type="application/json",
        )
        self.assertEqual(blank_title.status_code, 400)

        bad_json = self.client.post(
            "/api/tasks/",
            data="{not-json",
            content_type="application/json",
        )
        self.assertEqual(bad_json.status_code, 400)

        bad_completed = self.client.post(
            "/api/tasks/",
            data=json.dumps({"title": "Check bool", "completed": "yes"}),
            content_type="application/json",
        )
        self.assertEqual(bad_completed.status_code, 400)

        too_long = self.client.post(
            "/api/tasks/",
            data=json.dumps({"title": "a" * 201}),
            content_type="application/json",
        )
        self.assertEqual(too_long.status_code, 400)

        list_json = self.client.post(
            "/api/tasks/",
            data=json.dumps(["not", "an", "object"]),
            content_type="application/json",
        )
        self.assertEqual(list_json.status_code, 400)

        self.assertEqual(Task.objects.count(), 1)

    def test_get_single_task(self):
        response = self.client.get(f"/api/tasks/{self.task.id}/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["title"], self.task.title)

    def test_update_task_with_put(self):
        response = self.client.put(
            f"/api/tasks/{self.task.id}/",
            data=json.dumps(
                {
                    "title": "Updated title",
                    "description": "Updated description",
                    "completed": True,
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)
        self.task.refresh_from_db()
        self.assertEqual(self.task.title, "Updated title")
        self.assertTrue(self.task.completed)

    def test_partial_update_with_patch(self):
        response = self.client.patch(
            f"/api/tasks/{self.task.id}/",
            data=json.dumps({"completed": True}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)
        self.task.refresh_from_db()
        self.assertTrue(self.task.completed)
        # Title stays untouched on PATCH
        self.assertEqual(self.task.title, "Learn Django basics")

    def test_delete_task(self):
        response = self.client.delete(f"/api/tasks/{self.task.id}/")
        self.assertEqual(response.status_code, 204)
        self.assertEqual(Task.objects.count(), 0)

    def test_missing_task_returns_404(self):
        self.assertEqual(self.client.get("/api/tasks/9999/").status_code, 404)
        self.assertEqual(
            self.client.delete("/api/tasks/9999/").status_code, 404
        )

    def test_method_not_allowed_returns_405(self):
        self.assertEqual(self.client.delete("/api/tasks/").status_code, 405)
        self.assertEqual(self.client.post("/api/tasks/9999/").status_code, 405)
