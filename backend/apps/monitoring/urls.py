from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DispositivoWearableViewSet, DatosWearableViewSet, PatientDataViewSet

router = DefaultRouter()
router.register(r'dispositivos', DispositivoWearableViewSet)
router.register(r'datos', DatosWearableViewSet)
router.register(r'patient-data', PatientDataViewSet)  # legacy endpoint

urlpatterns = [
    path('', include(router.urls)),
]