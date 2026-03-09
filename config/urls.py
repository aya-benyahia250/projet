from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Auth Django (login/logout/...)
    path('accounts/', include('django.contrib.auth.urls')),

    # Notre register
    path('accounts/', include('accounts.urls')),

    path('api/telemetry/', include('telemetry.urls')),
    path('', include('blog.urls')),
]