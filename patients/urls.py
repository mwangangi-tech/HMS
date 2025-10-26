from django.urls import path
from . import views

app_name = 'patients'

urlpatterns = [
    path('', views.PatientListView.as_view(), name='patient_list'),
    path('create/', views.PatientCreateView.as_view(), name='patient_create'),
    path('<int:pk>/', views.PatientDetailView.as_view(), name='patient_detail'),
    path('<int:pk>/edit/', views.PatientUpdateView.as_view(), name='patient_edit'),
    path('<int:pk>/delete/', views.PatientDeleteView.as_view(), name='patient_delete'),
    path('<int:pk>/medical-history/', views.MedicalHistoryListView.as_view(), name='medical_history_list'),
    path('<int:pk>/medical-history/create/', views.MedicalHistoryCreateView.as_view(), name='medical_history_create'),
    path('allergy/<int:pk>/delete/', views.AllergyDeleteView.as_view(), name='allergy_delete'),
]