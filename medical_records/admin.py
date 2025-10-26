from django.contrib import admin
from .models import Prescription, TestResult, Diagnosis

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'medication_name', 'prescribed_date', 'is_active']
    list_filter = ['is_active', 'prescribed_date']
    search_fields = ['patient__user__first_name', 'medication_name']

@admin.register(TestResult)
class TestResultAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'test_type', 'test_name', 'test_date']
    list_filter = ['test_type', 'test_date']
    search_fields = ['patient__user__first_name', 'test_name']

@admin.register(Diagnosis)
class DiagnosisAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'condition', 'created_at']
    list_filter = ['created_at']
    search_fields = ['patient__user__first_name', 'condition']