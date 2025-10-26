from django import forms
from .models import Patient, MedicalHistory, Allergy

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['blood_group', 'height', 'weight', 'emergency_contact', 'insurance_info']

class MedicalHistoryForm(forms.ModelForm):
    class Meta:
        model = MedicalHistory
        fields = ['condition', 'diagnosis_date', 'severity', 'description']

class AllergyForm(forms.ModelForm):
    class Meta:
        model = Allergy
        fields = ['allergen', 'severity', 'reaction', 'diagnosed_date']