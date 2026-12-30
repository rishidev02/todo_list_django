from django.db import models


class Task(models.Model):
    """Represents a single To-Do task stored in SQLite (`todos_task` table).

    Each attribute below becomes one database column.
    Django automatically creates an auto-incrementing `id` primary key column.
    """

    # Short required text (max 200 characters)
    title = models.CharField(max_length=200)

    # Longer optional text (defaults to an empty string)
    description = models.TextField(blank=True, default="")

    # True when finished, False when pending
    completed = models.BooleanField(default=False)

    # Set once when the task is first created
    created_at = models.DateTimeField(auto_now_add=True)

    # Updated automatically every time .save() runs
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        """Readable name shown in the Django shell and logs."""
        return self.title
