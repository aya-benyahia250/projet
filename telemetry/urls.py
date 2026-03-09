from django.urls import path
from . import views

urlpatterns = [
    path("ingest/", views.ingest_telemetry, name="ingest_telemetry"),
    path("dashboard/", views.dashboard, name="dashboard"),
]