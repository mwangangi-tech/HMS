from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.signals import user_logged_in, user_logged_out
from .models import User, AuditLog
from doctors.models import Doctor
from patients.models import Patient

def get_client_ip(request):
    """Get the client IP address from request"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR', '0.0.0.0')
    return ip

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Automatically create role-specific profiles when user is created"""
    if created:
        if instance.role == 'doctor' and not hasattr(instance, 'doctor'):
            Doctor.objects.create(user=instance)
            print(f"Created doctor profile for {instance.username}")
        elif instance.role == 'patient' and not hasattr(instance, 'patient'):
            Patient.objects.create(user=instance)
            print(f"Created patient profile for {instance.username}")

@receiver(user_logged_in)
def user_logged_in_handler(sender, request, user, **kwargs):
    AuditLog.objects.create(
        user=user,
        action='login',
        model_name='User',
        object_id=str(user.id),
        details=f'User {user.username} logged in',
        ip_address=get_client_ip(request)
    )

@receiver(user_logged_out)
def user_logged_out_handler(sender, request, user, **kwargs):
    if user and hasattr(user, 'id'):
        AuditLog.objects.create(
            user=user,
            action='logout',
            model_name='User',
            object_id=str(user.id),
            details=f'User {user.username} logged out',
            ip_address=get_client_ip(request)
        )