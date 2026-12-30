# P2_basic_01 — Starter Django To-Do API

This is the **simpler, beginner-first version** of `P2`. It uses **only Django and SQLite** so you can learn how a Django backend works before adding CORS, Django REST Framework (DRF), Django Admin, authentication middleware, or a React frontend.

---

## What You Need to Learn First (Only 3 Core Files!)

```text
P2_basic_01/
├── manage.py              # CLI helper (runserver, makemigrations, migrate, shell, test)
├── requirements.txt       # Only Django (and its built-in dependencies)
├── db.sqlite3             # Local SQLite database (created by migrate)
├── todo_project/          # Project config
│   ├── settings.py        # Minimal settings: only `todos` + CommonMiddleware + SQLite
│   └── urls.py            # Root URLs: `/` and `/api/` -> `todos/urls.py`
└── todos/                 # Your To-Do app
    ├── apps.py            # App metadata (`TodosConfig`)
    ├── models.py          # 1. Task database table
    ├── migrations/
    │   └── 0001_initial.py  # Auto-generated schema migration
    ├── views.py           # 2. Functions that handle HTTP requests & return JSON
    ├── urls.py            # 3. URL patterns (`tasks/` and `tasks/<int:pk>/`)
    └── tests.py           # Optional automated tests (plain Django TestCase)
```

Request flow in plain English:

```text
HTTP Request -> todo_project/urls.py -> todos/urls.py -> todos/views.py -> Task (ORM) -> db.sqlite3 -> JsonResponse
```

---

## Run It Locally

### Windows (PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
python manage.py migrate
python manage.py runserver
```

*(If PowerShell blocks script activation, run `.\.venv\Scripts\python.exe manage.py runserver` directly.)*

### macOS / Linux (if setting up fresh)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open:
- Welcome endpoint: `http://127.0.0.1:8000/`
- Tasks list: `http://127.0.0.1:8000/api/tasks/`

---

## API Endpoints

| Method | Endpoint | Purpose | Status |
|---|---|---|---|
| `GET` | `/` | Welcome message & endpoint list | `200` |
| `GET` | `/api/tasks/` | List all tasks (newest first) | `200` |
| `POST` | `/api/tasks/` | Create a task | `201` / `400` |
| `GET` | `/api/tasks/{id}/` | Get one task | `200` / `404` |
| `PUT` | `/api/tasks/{id}/` | Replace all editable fields (`title` required; omitted `description`/`completed` reset to defaults) | `200` / `400` / `404` |
| `PATCH` | `/api/tasks/{id}/` | Partially update only the fields you send (e.g. `{"completed": true}`) | `200` / `400` / `404` |
| `DELETE` | `/api/tasks/{id}/` | Delete a task | `204` / `404` |

### Try It with `curl` (Windows PowerShell)

Use `curl.exe` in PowerShell (`curl` is an alias for `Invoke-WebRequest`). On macOS/Linux, use `curl` and replace backticks `` ` `` with `\`.

```powershell
# List all tasks
curl.exe http://127.0.0.1:8000/api/tasks/

# Create a task
curl.exe -X POST http://127.0.0.1:8000/api/tasks/ `
  -H "Content-Type: application/json" `
  -d '{\"title\":\"Learn Django\",\"description\":\"Start simple\",\"completed\":false}'

# Toggle completed (replace 1 with your task id)
curl.exe -X PATCH http://127.0.0.1:8000/api/tasks/1/ `
  -H "Content-Type: application/json" `
  -d '{\"completed\":true}'

# Full update
curl.exe -X PUT http://127.0.0.1:8000/api/tasks/1/ `
  -H "Content-Type: application/json" `
  -d '{\"title\":\"Learn Django ORM\",\"description\":\"Done!\",\"completed\":true}'

# Delete a task
curl.exe -X DELETE http://127.0.0.1:8000/api/tasks/1/
```

---

## Try Django ORM in the Shell

```powershell
python manage.py shell
```

```python
from todos.models import Task

t = Task.objects.create(title="Practice ORM", description="No SQL needed!")
Task.objects.all()
Task.objects.filter(completed=False)
t.completed = True
t.save()
Task.objects.get(pk=t.id)
t.delete()
```

---

## Run the Tests (Optional)

```powershell
python manage.py test -v 2
```

Runs 9 simple tests in `todos/tests.py` against a temporary in-memory database (your `db.sqlite3` is untouched).

---

## What Was Removed from `P2` (and When to Add It Back)

| Removed from `P2` | Why it is left out here | When to add it back |
|---|---|---|
| `AuthenticationMiddleware`, `SessionMiddleware`, `MessageMiddleware`, `SecurityMiddleware`, `XFrameOptionsMiddleware` | Extra request-layer concepts not needed for a first To-Do API | When adding Django Admin, login/sessions, or deploying to production |
| `CsrfViewMiddleware` | Blocks `POST`/`PUT`/`PATCH`/`DELETE` requests that don't include a CSRF token | When adding cookie/session-based authentication or HTML forms |
| `django.contrib.admin`, `auth`, `contenttypes`, `sessions`, `messages`, `staticfiles`, `todos/admin.py` | Require the auth/session/message middlewares and add 15+ extra migrations | Once core models/views make sense and you want Django Admin |
| `TEMPLATES`, `AUTH_PASSWORD_VALIDATORS`, `MAILERS`, `wsgi.py`, `asgi.py` | Not needed for a local JSON API run with `runserver` | When rendering HTML, handling passwords/email, or deploying |
| `django-cors-headers` (`CorsMiddleware`, `CORS_ALLOWED_ORIGINS`) | Only needed when a browser frontend on a different port calls Django | **Next step**, right when you connect a separate frontend |
| `djangorestframework` (`serializers.py`, `APIView`, `REST_FRAMEWORK`, `APITestCase`) | Abstracts away JSON parsing, dict conversion, and validation | After you see how `task_to_dict()` and `validate_task_data()` work manually |
| `frontend/` (React + Vite) and `docs/` folder | Keeps this workspace tiny and focused purely on Django | Once the backend CRUD endpoints feel comfortable |

### Suggested Learning Order

1. **Here (`P2_basic_01`):** Understand `models.py` → `migrations` → `ORM` → `urls.py` → `views.py` (`JsonResponse`).
2. **Next:** Add `django-cors-headers` and connect a simple frontend on another port.
3. **Then (`P2`):** Upgrade manual JSON handling to DRF serializers/`APIView`, turn Django Admin back on, and add standard middlewares.
4. **Later:** Add real authentication, permissions, environment variables, and deployment setup (`wsgi.py` / `asgi.py`).
