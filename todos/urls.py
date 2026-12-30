from django.urls import path

from . import views

# App-level URLs (mounted under `/api/` in `todo_project/urls.py`):
#   "tasks/"          -> "/api/tasks/"
#   "tasks/<int:pk>/" -> "/api/tasks/1/", "/api/tasks/2/", ...
urlpatterns = [
    path("tasks/", views.task_list, name="task-list"),
    path("tasks/<int:pk>/", views.task_detail, name="task-detail"),
]
