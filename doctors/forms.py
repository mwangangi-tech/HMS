from django import forms
from .models import Doctor, Schedule

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['specialization', 'license_number', 'years_of_experience', 'qualification', 'consultation_fee', 'is_available']

class ScheduleForm(forms.ModelForm):
    class Meta:
        model = Schedule
        fields = ['day', 'start_time', 'end_time', 'max_patients']