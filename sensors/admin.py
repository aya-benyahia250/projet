# sensors/admin.py
from django.contrib import admin
from .models import SensorData

@admin.register(SensorData)
class SensorDataAdmin(admin.ModelAdmin):
    """Interface admin — alternative à pgAdmin pour insérer des données de test."""
    list_display    = ('site', 'irrigation_flow', 'solar_voltage', 'solar_power',
                       'valve_status', 'air_temperature', 'air_humidity',
                       'soil_temperature', 'soil_humidity', 'created_at')
    list_filter     = ('site', 'valve_status')
    search_fields   = ('site__name',)
    readonly_fields = ('created_at',)
    ordering        = ('-created_at',)