from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("api/stats/", views.api_stats, name="api_stats"),
    path("api/students/", views.api_students, name="api_students"),
    path("api/notices/", views.api_notices, name="api_notices"),
]
