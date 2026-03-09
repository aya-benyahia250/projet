from django.db import models
from core.models import Device


class Telemetry(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name="telemetries")
    ts = models.DateTimeField()
    flow_l_min = models.FloatField(null=True, blank=True)
    volume_l = models.FloatField(null=True, blank=True)
    temperature_c = models.FloatField(null=True, blank=True)
    humidity_pct = models.FloatField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-ts"]

    def __str__(self):
        return f"{self.device.serial_number} @ {self.ts}"