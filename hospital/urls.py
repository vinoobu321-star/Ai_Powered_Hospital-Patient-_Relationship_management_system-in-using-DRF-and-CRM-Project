from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from Patients.views import PatientViewSet
from Doctors.views import DoctorViewSet
from Appointments.views import AppointmentViewSet
from Medical_records.views import MedicalRecordViewSet
from Billing.views import BillViewSet
from core.views import SymptomCheckView, DashboardView, dashboard, patients_page, doctors_page, appointments_page, medical_records_page, billing_page, ai_insights_page, add_patient, edit_patient, delete_patient



router = DefaultRouter()
router.register(r'patients', PatientViewSet)
router.register(r'doctors', DoctorViewSet)
router.register(r'appointments', AppointmentViewSet)
router.register(r'medical_records', MedicalRecordViewSet)
router.register(r'bills', BillViewSet)

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/symptom-check/', SymptomCheckView.as_view()),
    path('api/dashboard/', DashboardView.as_view()),
    path('Patients/', patients_page, name='patients_page'),
    path('Doctors/', doctors_page, name='doctors_page'),
    path('Appointments/', appointments_page, name='appointments_page'),
    path('Medical_records/', medical_records_page, name='medical_records_page'),
    path('Billing/', billing_page, name='billing_page'),
    path('Ai_insights/', ai_insights_page, name='ai_insights_page'),
    path('Patients/add/', add_patient, name='add_patient'),
    path('Patients/edit/<int:id>/', edit_patient, name='edit_patient'),
    path('Patients/delete/<int:id>/', delete_patient, name='delete_patient'),
    
]