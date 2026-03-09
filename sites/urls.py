# sites/urls.py
from django.urls import path
from .views import SiteListCreateView, SiteDetailView, SiteDashboardView

urlpatterns = [
    path('',                    SiteListCreateView.as_view(), name='site-list-create'),
    path('<int:pk>/',           SiteDetailView.as_view(),     name='site-detail'),
    path('<int:pk>/dashboard/', SiteDashboardView.as_view(),  name='site-dashboard'),
]