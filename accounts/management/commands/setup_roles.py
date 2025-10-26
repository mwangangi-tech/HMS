from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from accounts.models import User
from patients.models import Patient, MedicalHistory, Allergy
from doctors.models import Doctor, Schedule
from appointments.models import Appointment
from medical_records.models import Prescription, TestResult, Diagnosis
from billing.models import Invoice, InvoiceItem, Payment

class Command(BaseCommand):
    help = 'Setup initial roles, groups, and permissions for Hospital Management System'
    
    def handle(self, *args, **options):
        self.stdout.write('Setting up roles and permissions...')
        
        # Create Groups
        admin_group, created = Group.objects.get_or_create(name='Admin')
        doctor_group, created = Group.objects.get_or_create(name='Doctor')
        nurse_group, created = Group.objects.get_or_create(name='Nurse')
        receptionist_group, created = Group.objects.get_or_create(name='Receptionist')
        patient_group, created = Group.objects.get_or_create(name='Patient')
        
        self.stdout.write('Created user groups')
        
        # Get all models and their permissions
        models = [
            (Patient, 'patient'),
            (MedicalHistory, 'medicalhistory'),
            (Allergy, 'allergy'),
            (Doctor, 'doctor'),
            (Schedule, 'schedule'),
            (Appointment, 'appointment'),
            (Prescription, 'prescription'),
            (TestResult, 'testresult'),
            (Diagnosis, 'diagnosis'),
            (Invoice, 'invoice'),
            (InvoiceItem, 'invoiceitem'),
            (Payment, 'payment'),
        ]
        
        # Admin: Full permissions
        for model, model_name in models:
            content_type = ContentType.objects.get_for_model(model)
            permissions = Permission.objects.filter(content_type=content_type)
            for perm in permissions:
                admin_group.permissions.add(perm)
        
        # Doctor permissions
        doctor_permissions = [
            'view_patient', 'change_patient',
            'view_appointment', 'change_appointment',
            'add_prescription', 'view_prescription', 'change_prescription',
            'add_testresult', 'view_testresult', 'change_testresult',
            'add_diagnosis', 'view_diagnosis', 'change_diagnosis',
            'view_medicalhistory', 'view_allergy',
        ]
        
        for perm_codename in doctor_permissions:
            try:
                perm = Permission.objects.get(codename=perm_codename)
                doctor_group.permissions.add(perm)
            except Permission.DoesNotExist:
                self.stdout.write(f"Permission {perm_codename} not found")
        
        # Nurse permissions
        nurse_permissions = [
            'view_patient', 'change_patient',
            'view_appointment',
            'view_prescription',
            'view_testresult', 'add_testresult',
            'view_medicalhistory', 'add_medicalhistory',
            'view_allergy', 'add_allergy',
        ]
        
        for perm_codename in nurse_permissions:
            try:
                perm = Permission.objects.get(codename=perm_codename)
                nurse_group.permissions.add(perm)
            except Permission.DoesNotExist:
                self.stdout.write(f"Permission {perm_codename} not found")
        
        # Receptionist permissions
        receptionist_permissions = [
            'view_patient', 'add_patient', 'change_patient',
            'view_appointment', 'add_appointment', 'change_appointment',
            'view_invoice', 'add_invoice', 'change_invoice',
            'view_payment', 'add_payment', 'change_payment',
        ]
        
        for perm_codename in receptionist_permissions:
            try:
                perm = Permission.objects.get(codename=perm_codename)
                receptionist_group.permissions.add(perm)
            except Permission.DoesNotExist:
                self.stdout.write(f"Permission {perm_codename} not found")
        
        # Patient permissions (limited to their own data)
        patient_permissions = [
            'view_patient', 'change_patient',
            'view_appointment', 'add_appointment',
            'view_prescription',
            'view_testresult',
            'view_diagnosis',
            'view_invoice', 'view_payment',
        ]
        
        for perm_codename in patient_permissions:
            try:
                perm = Permission.objects.get(codename=perm_codename)
                patient_group.permissions.add(perm)
            except Permission.DoesNotExist:
                self.stdout.write(f"Permission {perm_codename} not found")
        
        self.stdout.write(
            self.style.SUCCESS(
                'Successfully setup roles and permissions!\n'
                '- Admin: Full system access\n'
                '- Doctor: Patient care and medical records\n' 
                '- Nurse: Patient monitoring and basic records\n'
                '- Receptionist: Appointments and billing\n'
                '- Patient: Personal data and appointments'
            )
        )