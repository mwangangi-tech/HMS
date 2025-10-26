from django import forms
from .models import Prescription, TestResult, Diagnosis

class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = ['appointment', 'patient', 'medication_name', 'dosage', 'frequency', 'duration', 'instructions']

class TestResultForm(forms.ModelForm):
    class Meta:
        model = TestResult
        fields = ['patient', 'doctor', 'test_type', 'test_name', 'result', 'normal_range', 'test_date', 'result_date', 'file', 'notes']
        widgets = {
            'test_date': forms.DateInput(attrs={'type': 'date'}),
            'result_date': forms.DateInput(attrs={'type': 'date'}),
        }

class DiagnosisForm(forms.ModelForm):
    class Meta:
        model = Diagnosis
        fields = ['appointment', 'patient', 'condition', 'description', 'symptoms', 'treatment_plan', 'follow_up_date']
        widgets = {
            'follow_up_date': forms.DateInput(attrs={'type': 'date'}),
        }