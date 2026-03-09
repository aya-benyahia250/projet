from rest_framework import serializers
from .models import Telemetry
from core.models import Device


class TelemetryIngestSerializer(serializers.Serializer):
    serial_number = serializers.CharField()
    ts = serializers.DateTimeField()
    flow_l_min = serializers.FloatField(required=False, allow_null=True)
    volume_l = serializers.FloatField(required=False, allow_null=True)
    temperature_c = serializers.FloatField(required=False, allow_null=True)
    humidity_pct = serializers.FloatField(required=False, allow_null=True)

    def create(self, validated_data):
        serial = validated_data.pop("serial_number")
        device = Device.objects.get(serial_number=serial)
        return Telemetry.objects.create(device=device, **validated_data)