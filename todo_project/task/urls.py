from . import views
from django.urls import path

app_name = "task"

urlpatterns = [
    path("", views.TaskListView.as_view(), name="task-list"),
    path("create/", views.TaskCreateView.as_view(), name="task-create"),
    path("<int:pk>/update/", views.TaskUpdateView.as_view(), name="task-update"),
    path("<int:pk>/delete/", views.TaskDeleteView.as_view(), name="task-delete"),
    path("<int:pk>/toggle/", views.toggle_task_status, name="task-toggle"),
    path("tags/", views.TagListView.as_view(), name="tags-list"),
    path("tags/create/", views.TagCreateView.as_view(), name="tags-create"),
    path("tags/<int:pk>/update/", views.TagUpdateView.as_view(), name="tags-update"),
    path("tags/<int:pk>/delete/", views.TagDeleteView.as_view(), name="tags-delete")
]
