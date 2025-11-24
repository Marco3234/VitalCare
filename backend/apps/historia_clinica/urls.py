from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PacienteViewSet, ProfesionalSaludViewSet, EncuentroViewSet

router = DefaultRouter()
router.register(r'pacientes', PacienteViewSet)
router.register(r'profesionales', ProfesionalSaludViewSet)
router.register(r'encuentros', EncuentroViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
