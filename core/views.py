from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from Patients.models import Patient
from Doctors.models import Doctor
from Appointments.models import Appointment
from Billing.models import Bill
from Medical_records.models import MedicalRecord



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
       
def dashboard(request):
    from django.db.models import Sum
    total_patients = Patient.objects.count()
    total_doctors = Doctor.objects.count()
    total_appointments = Appointment.objects.count()
    total_revenue = Bill.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    pending_appointments = Appointment.objects.filter(status='Pending').count()
    unpaid_bills = Bill.objects.filter(status='Unpaid').count()
    return render(request, 'dashboard.html', {
        'total_patients': total_patients,
        'total_doctors': total_doctors,
        'total_appointments': total_appointments,
        'total_revenue': total_revenue,
        'pending_appointments': pending_appointments,
        'unpaid_bills': unpaid_bills,
    })

def patients_page(request):
    patients = Patient.objects.all()
    return render(request, 'patients.html', {'patients': patients})

def doctors_page(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctors.html', {'doctors': doctors})

def appointments_page(request):
    appointments = Appointment.objects.all()
    return render(request, 'appointments.html', {'appointments': appointments})

def medical_records_page(request):
    records = MedicalRecord.objects.all()
    return render(request, 'medical_records.html', {'records': records})

def billing_page(request):
    bills = Bill.objects.all()
    return render(request, 'billing.html', {'bills': bills})

def ai_insights_page(request):
    from django.db.models import Sum
    pending_appointments = Appointment.objects.filter(status='Pending').count()
    unpaid_bills = Bill.objects.filter(status='Unpaid').count()
    total_revenue = Bill.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    return render(request, 'ai_insights.html', {
        'pending_appointments': pending_appointments,
        'unpaid_bills': unpaid_bills,
        'total_revenue': total_revenue,
    })

def add_patient(request):
    from django.shortcuts import redirect
    if request.method == 'POST':
        Patient.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            gender=request.POST['gender'],
            phone=request.POST['phone'],
            email=request.POST['email'],
        )
        return redirect('/Patients/')
    return render(request, 'add_patient.html')

def edit_patient(request, id):
    from django.shortcuts import redirect, get_object_or_404
    patient = get_object_or_404(Patient, id=id)
    if request.method == 'POST':
        patient.name = request.POST['name']
        patient.age = request.POST['age']
        patient.gender = request.POST['gender']
        patient.phone = request.POST['phone']
        patient.email = request.POST['email']
        patient.save()
        return redirect('/Patients/')
    return render(request, 'edit_patient.html', {'patient': patient})

def delete_patient(request, id):
    from django.shortcuts import redirect, get_object_or_404
    patient = get_object_or_404(Patient, id=id)
    patient.delete()
    return redirect('/Patients/')