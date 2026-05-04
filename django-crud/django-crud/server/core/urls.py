from django.urls import path, include

urlpatterns = [
    path("api/health/", include("tasks.health_urls")),
    path("api/v1/tasks/", include("tasks.urls")),
]
