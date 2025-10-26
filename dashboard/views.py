from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.db.models import Count, Sum, Q
from patients.models import Patient
from doctors.models import Doctor
from appointments.models import Appointment
from billing.models import Invoice, Payment
from medical_records.models import Prescription, TestResult, Diagnosis
import datetime

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/index.html'
    login_url = '/accounts/login/'
    redirect_field_name = 'next'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        today = datetime.date.today()
        
        context.update({
            'current_time': datetime.datetime.now(),
        })
        
        # Debug: Print user role for testing
        print(f"User: {user.username}, Role: {user.role}")
        
        if user.role == 'admin':
            context.update(self.get_admin_stats())
        elif user.role == 'doctor':
            context.update(self.get_doctor_stats(user))
        elif user.role == 'nurse':
            context.update(self.get_nurse_stats(user))
        elif user.role == 'receptionist':
            context.update(self.get_receptionist_stats(user))
        elif user.role == 'patient':
            context.update(self.get_patient_stats(user))
        else:
            # Default fallback
            context.update(self.get_default_stats())
        
        return context
    
    def get_admin_stats(self):
        today = datetime.date.today()
        return {
            'total_patients': Patient.objects.count(),
            'total_doctors': Doctor.objects.count(),
            'today_appointments': Appointment.objects.filter(appointment_date=today).count(),
            'pending_appointments': Appointment.objects.filter(status='pending').count(),
            'total_revenue': Payment.objects.aggregate(Sum('amount'))['amount__sum'] or 0,
            'pending_invoices': Invoice.objects.filter(status='pending').count(),
            'dashboard_type': 'admin'
        }
    
    def get_doctor_stats(self, user):
        today = datetime.date.today()
        try:
            # Check if user has a doctor profile
            doctor = Doctor.objects.get(user=user)
            return {
                'today_appointments': Appointment.objects.filter(
                    doctor=doctor, 
                    appointment_date=today
                ).count(),
                'total_patients': Patient.objects.filter(
                    appointment__doctor=doctor
                ).distinct().count(),
                'pending_prescriptions': Prescription.objects.filter(
                    doctor=doctor, 
                    is_active=True
                ).count(),
                'my_appointments': Appointment.objects.filter(
                    doctor=doctor,
                    appointment_date=today
                ).order_by('appointment_time')[:5],
                'dashboard_type': 'doctor'
            }
        except Doctor.DoesNotExist:
            # If no doctor profile exists, create one or return empty stats
            return {
                'today_appointments': 0,
                'total_patients': 0,
                'pending_prescriptions': 0,
                'my_appointments': [],
                'dashboard_type': 'doctor'
            }
    
    def get_nurse_stats(self, user):
        today = datetime.date.today()
        return {
            'total_patients': Patient.objects.count(),
            'today_vitals': 0,  # You can add vitals model later
            'pending_tests': TestResult.objects.filter(result_date__gte=today).count(),
            'dashboard_type': 'nurse'
        }
    
    def get_receptionist_stats(self, user):
        today = datetime.date.today()
        return {
            'today_appointments': Appointment.objects.filter(appointment_date=today).count(),
            'pending_appointments': Appointment.objects.filter(status='pending').count(),
            'pending_invoices': Invoice.objects.filter(status='pending').count(),
            'new_patients': Patient.objects.filter(created_at__date=today).count(),
            'dashboard_type': 'receptionist'
        }
    
    def get_patient_stats(self, user):
        try:
            patient = Patient.objects.get(user=user)
            today = datetime.date.today()
            return {
                'upcoming_appointments': Appointment.objects.filter(
                    patient=patient,
                    appointment_date__gte=today,
                    status__in=['confirmed', 'pending']
                ).count(),
                'total_prescriptions': Prescription.objects.filter(patient=patient).count(),
                'pending_invoices': Invoice.objects.filter(patient=patient, status='pending').count(),
                'my_appointments': Appointment.objects.filter(
                    patient=patient,
                    appointment_date__gte=today
                ).order_by('appointment_date', 'appointment_time')[:5],
                'dashboard_type': 'patient'
            }
        except Patient.DoesNotExist:
            return {
                'upcoming_appointments': 0,
                'total_prescriptions': 0,
                'pending_invoices': 0,
                'my_appointments': [],
                'dashboard_type': 'patient'
            }
    
    def get_default_stats(self):
        return {
            'dashboard_type': 'default'
        }

# Root redirect view
def root_redirect(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')
    else:
        return redirect('accounts:login')