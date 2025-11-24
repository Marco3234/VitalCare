from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UsuarioSistemaViewSet,
    AdministradorViewSet,
    MainAdminViewSet,
    SubAdminViewSet
)

router = DefaultRouter()
router.register(r'usuarios', UsuarioSistemaViewSet)
router.register(r'administradores', AdministradorViewSet)
router.register(r'main-admins', MainAdminViewSet)  # legacy
router.register(r'sub-admins', SubAdminViewSet)  # legacy

urlpatterns = [
    path('', include(router.urls)),
]