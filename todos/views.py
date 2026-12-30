import json

from django.http import HttpResponse, JsonResponse

from .models import Task


def task_to_dict(task):
    """Convert a Task model object into a plain Python dictionary for JSON.

    Later, when you move to Django REST Framework (like in P2), a Serializer
    automates this conversion for you.
    """
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "created_at": task.created_at.isoformat(),
        "updated_at": task.updated_at.isoformat(),
    }


def parse_json_body(request):
    """Read and parse the JSON body sent by the client.

    Returns (data, error_message).
    """
    if not request.body:
        return {}, None

    try:
        data = json.loads(request.body.decode("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None, "Invalid JSON body."

    if not isinstance(data, dict):
        return None, "JSON body must be an object."

    return data, None


def validate_task_data(data, partial=False):
    """Validate incoming task fields and return (cleaned_data, errors).

    - When partial=False (POST / PUT): `title` is required, and optional fields
      default to `""` and `False`.
    - When partial=True (PATCH): only fields present in `data` are validated
      and returned, leaving everything else unchanged.
    """
    cleaned = {}
    errors = {}

    if not partial or "title" in data:
        title = data.get("title")
        if title is None:
            errors["title"] = "This field is required."
        elif not isinstance(title, str):
            errors["title"] = "Must be a string."
        else:
            title = title.strip()
            if not title:
                errors["title"] = "Task title cannot be empty."
            elif len(title) > 200:
                errors["title"] = "Task title must be 200 characters or fewer."
            else:
                cleaned["title"] = title

    if not partial or "description" in data:
        description = data.get("description", "")
        if not isinstance(description, str):
            errors["description"] = "Must be a string."
        else:
            cleaned["description"] = description

    if not partial or "completed" in data:
        completed = data.get("completed", False)
        if not isinstance(completed, bool):
            errors["completed"] = "Must be true or false."
        else:
            cleaned["completed"] = completed

    return cleaned, errors


def api_home(request):
    """GET / -> Friendly message listing the available To-Do endpoints."""
    return JsonResponse(
        {
            "message": "Basic Django To-Do API is running!",
            "endpoints": {
                "list_or_create": "/api/tasks/",
                "detail_update_delete": "/api/tasks/<id>/",
            },
        }
    )


def task_list(request):
    """Handles `/api/tasks/` for listing all tasks (GET) and creating one (POST)."""
    if request.method == "GET":
        tasks = Task.objects.all().order_by("-id")
        data = [task_to_dict(task) for task in tasks]
        # `safe=False` is required when returning a JSON list instead of a dict.
        return JsonResponse(data, safe=False, status=200)

    if request.method == "POST":
        raw_data, parse_error = parse_json_body(request)
        if parse_error:
            return JsonResponse({"error": parse_error}, status=400)

        cleaned, errors = validate_task_data(raw_data, partial=False)
        if errors:
            return JsonResponse(errors, status=400)

        task = Task.objects.create(**cleaned)
        return JsonResponse(task_to_dict(task), status=201)

    return JsonResponse({"error": "Method not allowed."}, status=405)


def task_detail(request, pk):
    """Handles `/api/tasks/<id>/` for reading, updating, and deleting one task."""
    if request.method not in ("GET", "PUT", "PATCH", "DELETE"):
        return JsonResponse({"error": "Method not allowed."}, status=405)

    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return JsonResponse({"error": "Task not found."}, status=404)

    if request.method == "GET":
        return JsonResponse(task_to_dict(task), status=200)

    if request.method in ("PUT", "PATCH"):
        raw_data, parse_error = parse_json_body(request)
        if parse_error:
            return JsonResponse({"error": parse_error}, status=400)

        is_partial = request.method == "PATCH"
        cleaned, errors = validate_task_data(raw_data, partial=is_partial)
        if errors:
            return JsonResponse(errors, status=400)

        for field, value in cleaned.items():
            setattr(task, field, value)
        task.save()
        return JsonResponse(task_to_dict(task), status=200)

    # DELETE
    task.delete()
    return HttpResponse(status=204)
