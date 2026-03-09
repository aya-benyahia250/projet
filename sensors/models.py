# ─────────────────────────────────────────────────────────────────
# sensors/models.py
# Table sensor_data dans PostgreSQL.
#
# Chaque ligne = une lecture complète de tous les capteurs du site.
# Phase dev  : données insérées manuellement via pgAdmin.
# Phase prod : données envoyées par les capteurs IoT (HTTP/MQTT).
# ─────────────────────────────────────────────────────────────────

from django.db import models
from sites.models import Site


class SensorData(models.Model):

    class ValveStatus(models.TextChoices):
        OPEN   = 'open',   'Ouvert'
        CLOSED = 'closed', 'Fermé'

    # Relation FK → site
    site = models.ForeignKey(
        Site,
        on_delete=models.CASCADE,
        related_name='sensor_data',
        verbose_name='Site agricole',
        db_column='site_id',
    )

    # Irrigation
    irrigation_flow  = models.FloatField(default=0.0, verbose_name='Débit irrigation (L/min)')

    # Panneau solaire
    solar_voltage    = models.FloatField(default=0.0, verbose_name='Tension solaire (V)')
    solar_power      = models.FloatField(default=0.0, verbose_name='Puissance solaire (W)')

    # Vanne
    valve_status     = models.CharField(
        max_length=10,
        choices=ValveStatus.choices,
        default=ValveStatus.CLOSED,
        verbose_name='État vanne',
    )

    # Capteurs air
    air_temperature  = models.FloatField(default=0.0, verbose_name='Température air (°C)')
    air_humidity     = models.FloatField(default=0.0, verbose_name='Humidité air (%)')

    # Capteurs sol
    soil_temperature = models.FloatField(default=0.0, verbose_name='Température sol (°C)')
    soil_humidity    = models.FloatField(default=0.0, verbose_name='Humidité sol (%)')

    # Horodatage automatique
    created_at       = models.DateTimeField(auto_now_add=True, verbose_name='Horodatage')

    class Meta:
        db_table            = 'sensor_data'   # ← nom exact de la table PostgreSQL
        verbose_name        = 'Donnée capteur'
        verbose_name_plural = 'Données capteurs'
        ordering            = ['-created_at']  # .first() = enregistrement le plus récent

    def __str__(self):
        return f'{self.site.name} — {self.created_at.strftime("%d/%m/%Y %H:%M")}'