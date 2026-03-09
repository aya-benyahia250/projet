from django.urls import path
from .views import TechnicianListCreateView, TechnicianDetailView, DashboardStatsView

urlpatterns = [
    path('technicians/', TechnicianListCreateView.as_view(), name='technician-list-create'),
    path('technicians/<int:pk>/', TechnicianDetailView.as_view(), name='technician-detail'),
    path('dashboard/', DashboardStatsView.as_view(), name='dashboard-stats'),
]