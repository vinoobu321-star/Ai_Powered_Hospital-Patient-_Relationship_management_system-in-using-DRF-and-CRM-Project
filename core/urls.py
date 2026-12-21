from django.urls import path
from .views import SymptomCheckView, DashboardView, dashboard

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('symptom-check/', SymptomCheckView.as_view(), name='symptom-check'),
    path('dashboard-api/', DashboardView.as_view(), name='dashboard-api'),
]