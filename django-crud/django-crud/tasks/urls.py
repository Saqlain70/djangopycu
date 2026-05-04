from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("tasks/create/", views.create_task, name="create_task"),
    path("tasks/<str:task_id>/edit/", views.edit_form, name="edit_form"),
    path("tasks/<str:task_id>/update/", views.update_task, name="update_task"),
    path("tasks/<str:task_id>/delete/", views.delete_task, name="delete_task"),
    path("tasks/<str:task_id>/toggle/", views.toggle_task, name="toggle_task"),
]
