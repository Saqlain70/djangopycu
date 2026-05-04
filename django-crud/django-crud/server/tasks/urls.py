from django.urls import path
from . import views

urlpatterns = [
    path("", views.task_list),
    path("<str:pk>/", views.task_detail),
]
