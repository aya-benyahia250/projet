from django.contrib import admin

from django.contrib import admin
from .models import Client, Site, Device

admin.site.register(Client)
admin.site.register(Site)
admin.site.register(Device)
