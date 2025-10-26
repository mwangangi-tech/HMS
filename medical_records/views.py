from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Prescription, TestResult, Diagnosis
from .forms import PrescriptionForm, TestResultForm, DiagnosisForm

class PrescriptionListView(LoginRequiredMixin, ListView):
    model = Prescription
    template_name = 'medical_records/prescription_list.html'
    context_object_name = 'prescriptions'
    paginate_by = 20

class PrescriptionCreateView(LoginRequiredMixin, CreateView):
    model = Prescription
    form_class = PrescriptionForm
    template_name = 'medical_records/prescription_form.html'
    success_url = reverse_lazy('medical_records:prescription_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Prescription created successfully!')
        return super().form_valid(form)

class TestResultListView(LoginRequiredMixin, ListView):
    model = TestResult
    template_name = 'medical_records/testresult_list.html'
    context_object_name = 'testresults'
    paginate_by = 20

class TestResultCreateView(LoginRequiredMixin, CreateView):
    model = TestResult
    form_class = TestResultForm
    template_name = 'medical_records/testresult_form.html'
    success_url = reverse_lazy('medical_records:testresult_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Test result created successfully!')
        return super().form_valid(form)

class DiagnosisListView(LoginRequiredMixin, ListView):
    model = Diagnosis
    template_name = 'medical_records/diagnosis_list.html'
    context_object_name = 'diagnoses'
    paginate_by = 20

class DiagnosisCreateView(LoginRequiredMixin, CreateView):
    model = Diagnosis
    form_class = DiagnosisForm
    template_name = 'medical_records/diagnosis_form.html'
    success_url = reverse_lazy('medical_records:diagnosis_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Diagnosis created successfully!')
        return super().form_valid(form)