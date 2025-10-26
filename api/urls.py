from django.urls import path, include
from rest_framework.routers import DefaultRouter
from patients.api import PatientViewSet
from doctors.api import DoctorViewSet

router = DefaultRouter()
router.register('patients', PatientViewSet)
router.register('doctors', DoctorViewSet)

urlpatterns = [
    path('', include(router.urls)),
]