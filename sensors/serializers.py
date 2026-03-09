# ─────────────────────────────────────────────────────────────────
# sensors/serializers.py
# ─────────────────────────────────────────────────────────────────

from rest_framework import serializers
from .models import SensorData


class SensorDataSerializer(serializers.ModelSerializer):
    """
    Sérialise un relevé capteur.
    Ajoute le champ 'time' (heure formatée) pour l'axe X des graphiques.
    """
    time = serializers.SerializerMethodField()

    class Meta:
        model  = SensorData
        fields = (
            'id', 'site',
            'irrigation_flow',
            'solar_voltage', 'solar_power',
            'valve_status',
            'air_temperature', 'air_humidity',
            'soil_temperature', 'soil_humidity',
            'created_at', 'time',
        )
        read_only_fields = ('id', 'created_at', 'time')

    def get_time(self, obj):
        """Label pour l'axe X des graphiques Recharts."""
        return obj.created_at.strftime('%d/%m %H:%M')


class SensorDataCreateSerializer(serializers.ModelSerializer):
    """
    Sérialise la création d'un relevé (POST /api/sensors/).
    Utilisé par les équipements IoT terrain.

    Payload attendu :
    {
        "site": 1,
        "irrigation_flow": 120.5,
        "solar_voltage": 18.2,
        "solar_power": 320.0,
        "valve_status": "open",
        "air_temperature": 28.0,
        "air_humidity": 62.0,
        "soil_temperature": 24.5,
        "soil_humidity": 47.0
    }
    """
    class Meta:
        model  = SensorData
        fields = (
            'site',
            'irrigation_flow',
            'solar_voltage', 'solar_power',
            'valve_status',
            'air_temperature', 'air_humidity',
            'soil_temperature', 'soil_humidity',
        )