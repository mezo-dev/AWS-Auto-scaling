from aws.views import health_chech_view, list_tasks_view
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health_chech_view, name="health-check"),
    path("api/tasks/list/", list_tasks_view, name="list-tasks"),
]
