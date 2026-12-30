"""
Project-level URL configuration.

Django checks these patterns from top to bottom:
- `/`     -> simple welcome JSON so you know the server is running
- `/api/` -> forwarded to `todos/urls.py`
"""

from django.urls import include, path

from todos.views import api_home

urlpatterns = [
    path("", api_home, name="api-home"),
    path("api/", include("todos.urls")),
]
