from rest_framework.views import APIView
from rest_framework.response import Response
from Patients.models import Patient
from Doctors.models import Doctor
from Appointments.models import Appointment
from Billing.models import Bill



class SymptomCheckView(APIView):
    def post(self, request):
        symptoms = request.data.get('symptoms', '').lower()

        if 'fever' in symptoms and 'cough' in symptoms:
            result = {
                'possible_disease': 'Flu / Viral Infection',
                'doctor': 'General Medicine',
                'advice': 'Rest edunga, water adhigam kudinga'
            }
        elif 'chest pain' in symptoms:
            result = {
                'possible_disease': 'Heart Problem irukalaam',
                'doctor': 'Cardiologist',
                'advice': 'Udane hospital ponga'
            }
        elif 'headache' in symptoms:
            result = {
                'possible_disease': 'Migraine / BP',
                'doctor': 'Neurologist',
                'advice': 'BP check pannunga'
            }
        elif 'stomach pain' in symptoms:
            result = {
                'possible_disease': 'Gastric / Food Infection',
                'doctor': 'Gastroenterologist',
                'advice': 'Light food sapdunga'
            }
        else:
            result = {
                'possible_disease': 'Clear ah theriyala',
                'doctor': 'General Medicine',
                'advice': 'Doctor ah nerla paarunga'
            }

        return Response(result)

class DashboardView(APIView):
       def get(self, request):
        data = {
            'total_patients': Patient.objects.count(),
            'total_doctors': Doctor.objects.count(),
            'total_appointments': Appointment.objects.count(),
            'total_bills': Bill.objects.count(),
            'pending_appointments': Appointment.objects.filter(status='Pending').count(),
            'unpaid_bills': Bill.objects.filter(status='Unpaid').count(),
        }
        return Response(data)