from django.urls import path
from .views import TaskListCreateView, TaskUpdateDeleteView

urlpatterns = [
    path("", TaskListCreateView.as_view()),
    path("<str:task_id>/", TaskUpdateDeleteView.as_view()),
]
