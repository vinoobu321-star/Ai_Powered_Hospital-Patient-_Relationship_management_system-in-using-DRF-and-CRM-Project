from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from Patients.views import PatientViewSet
from Doctors.views import DoctorViewSet
from Appointments.views import AppointmentViewSet
from Medical_records.views import MedicalRecordViewSet
from Billing.views import BillViewSet
from core.views import SymptomCheckView, DashboardView


router = DefaultRouter()
router.register(r'patients', PatientViewSet)
router.register(r'doctors', DoctorViewSet)
router.register(r'appointments', AppointmentViewSet)
router.register(r'medical-records', MedicalRecordViewSet)
router.register(r'bills', BillViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/symptom-check/', SymptomCheckView.as_view()),
    path('api/dashboard/', DashboardView.as_view()),
]