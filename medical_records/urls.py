from django.urls import path
from . import views

app_name = 'medical_records'

urlpatterns = [
    path('prescriptions/', views.PrescriptionListView.as_view(), name='prescription_list'),
    path('prescriptions/create/', views.PrescriptionCreateView.as_view(), name='prescription_create'),
    path('test-results/', views.TestResultListView.as_view(), name='testresult_list'),
    path('test-results/create/', views.TestResultCreateView.as_view(), name='testresult_create'),
    path('diagnoses/', views.DiagnosisListView.as_view(), name='diagnosis_list'),
    path('diagnoses/create/', views.DiagnosisCreateView.as_view(), name='diagnosis_create'),
]