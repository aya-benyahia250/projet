# iot_irrigation/urls.py  (fichier URLs racine du projet Django)
from django.contrib import admin
from django.urls    import path, include

urlpatterns = [
    path('admin/',       admin.site.urls),
    path('auth/',        include('djoser.urls')),
    path('auth/',        include('djoser.urls.jwt')),
    path('api/',         include('accounts.urls')),
    path('api/sites/',   include('sites.urls')),
    path('api/sensors/', include('sensors.urls')),
]