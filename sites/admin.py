from django.contrib import admin
from .models import Site

@admin.register(Site)
class SiteAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'technician', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('name', 'location')