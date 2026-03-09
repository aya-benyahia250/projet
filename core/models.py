from django.db import models

class Client(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Site(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name="sites")
    name = models.CharField(max_length=200)
    location_text = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.client.name} - {self.name}"


class Device(models.Model):
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name="devices")
    name = models.CharField(max_length=200)
    serial_number = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return f"{self.name} ({self.serial_number})"