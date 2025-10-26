from django.views.generic import CreateView, UpdateView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LogoutView as DjangoLogoutView
from django.urls import reverse_lazy
from django.contrib import messages
from django.shortcuts import redirect
from .models import User
from .forms import UserRegistrationForm, ProfileForm
from doctors.models import Doctor
from patients.models import Patient

class CustomLogoutView(DjangoLogoutView):
    next_page = reverse_lazy('accounts:login')
    
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            messages.info(request, 'You have been successfully logged out.')
        return super().dispatch(request, *args, **kwargs)

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/profile.html'

class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = ProfileForm
    template_name = 'accounts/profile_edit.html'
    success_url = reverse_lazy('accounts:profile')
    
    def get_object(self):
        return self.request.user
    
    def form_valid(self, form):
        messages.success(self.request, 'Profile updated successfully!')
        return super().form_valid(form)

class UserCreateView(LoginRequiredMixin, CreateView):
    model = User
    form_class = UserRegistrationForm
    template_name = 'accounts/user_form.html'
    success_url = reverse_lazy('dashboard:index')
    
    def form_valid(self, form):
        response = super().form_valid(form)
        user = self.object
        
        # Create role-specific profiles
        if user.role == 'doctor':
            Doctor.objects.get_or_create(user=user)
            messages.success(self.request, f'Doctor account created successfully! A doctor profile has been created for {user.username}.')
        elif user.role == 'patient':
            Patient.objects.get_or_create(user=user)
            messages.success(self.request, f'Patient account created successfully! A patient profile has been created for {user.username}.')
        else:
            messages.success(self.request, f'User {user.username} created successfully with {user.get_role_display()} role.')
        
        return response