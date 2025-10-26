from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q, Count
from .models import Patient, MedicalHistory, Allergy
from .forms import PatientForm, MedicalHistoryForm, AllergyForm
from appointments.models import Appointment
from medical_records.models import Prescription
from billing.models import Invoice

class PatientDetailView(LoginRequiredMixin, DetailView):
    model = Patient
    template_name = 'patients/patient_detail.html'
    context_object_name = 'patient'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        patient = self.object
        
        # Add counts for the patient
        context.update({
            'appointment_count': Appointment.objects.filter(patient=patient).count(),
            'prescription_count': Prescription.objects.filter(patient=patient).count(),
            'invoice_count': Invoice.objects.filter(patient=patient).count(),
        })
        
        return context



class PatientListView(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'patients/patient_list.html'
    context_object_name = 'patients'
    paginate_by = 20
    
    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(user__first_name__icontains=search) |
                Q(user__last_name__icontains=search) |
                Q(user__email__icontains=search)
            )
        return queryset

class PatientCreateView(LoginRequiredMixin, CreateView):
    model = Patient
    form_class = PatientForm
    template_name = 'patients/patient_form.html'
    success_url = reverse_lazy('patients:patient_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Patient created successfully!')
        return super().form_valid(form)

class PatientDetailView(LoginRequiredMixin, DetailView):
    model = Patient
    template_name = 'patients/patient_detail.html'
    context_object_name = 'patient'

class PatientUpdateView(LoginRequiredMixin, UpdateView):
    model = Patient
    form_class = PatientForm
    template_name = 'patients/patient_form.html'
    
    def get_success_url(self):
        return reverse_lazy('patients:patient_detail', kwargs={'pk': self.object.pk})
    
    def form_valid(self, form):
        messages.success(self.request, 'Patient updated successfully!')
        return super().form_valid(form)

class PatientDeleteView(LoginRequiredMixin, DeleteView):
    model = Patient
    template_name = 'patients/patient_confirm_delete.html'
    success_url = reverse_lazy('patients:patient_list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Patient deleted successfully!')
        return super().delete(request, *args, **kwargs)

class MedicalHistoryListView(LoginRequiredMixin, ListView):
    model = MedicalHistory
    template_name = 'patients/medical_history_list.html'
    context_object_name = 'medical_histories'
    
    def get_queryset(self):
        return MedicalHistory.objects.filter(patient_id=self.kwargs['pk'])
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = Patient.objects.get(pk=self.kwargs['pk'])
        return context

class MedicalHistoryCreateView(LoginRequiredMixin, CreateView):
    model = MedicalHistory
    form_class = MedicalHistoryForm
    template_name = 'patients/medical_history_form.html'
    
    def form_valid(self, form):
        form.instance.patient_id = self.kwargs['pk']
        form.instance.created_by = self.request.user
        messages.success(self.request, 'Medical history added successfully!')
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('patients:medical_history_list', kwargs={'pk': self.kwargs['pk']})

class AllergyDeleteView(LoginRequiredMixin, DeleteView):
    model = Allergy
    template_name = 'patients/allergy_confirm_delete.html'
    
    def get_success_url(self):
        return reverse_lazy('patients:patient_detail', kwargs={'pk': self.object.patient.pk})
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Allergy deleted successfully!')
        return super().delete(request, *args, **kwargs)