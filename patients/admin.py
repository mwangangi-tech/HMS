from django.contrib import admin
from .models import Patient, MedicalHistory, Allergy

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['user', 'blood_group', 'emergency_contact']
    list_filter = ['blood_group']
    search_fields = ['user__first_name', 'user__last_name', 'user__email']

@admin.register(MedicalHistory)
class MedicalHistoryAdmin(admin.ModelAdmin):
    list_display = ['patient', 'condition', 'diagnosis_date', 'severity']
    list_filter = ['severity', 'diagnosis_date']
    search_fields = ['patient__user__first_name', 'condition']

@admin.register(Allergy)
class AllergyAdmin(admin.ModelAdmin):
    list_display = ['patient', 'allergen', 'severity', 'diagnosed_date']
    list_filter = ['severity']
    search_fields = ['patient__user__first_name', 'allergen']