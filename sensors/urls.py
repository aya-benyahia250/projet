# sensors/urls.py
from django.urls import path
from .views import SensorDataListCreateView

urlpatterns = [
    # GET  /api/sensors/?site=<id>  — historique
    # POST /api/sensors/            — réception données IoT
    path('', SensorDataListCreateView.as_view(), name='sensor-list-create'),
]