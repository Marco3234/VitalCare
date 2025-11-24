from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AlertaAutomaticaViewSet, AlertViewSet

router = DefaultRouter()
router.register(r'alertas', AlertaAutomaticaViewSet)
router.register(r'alerts', AlertViewSet)  # legacy

urlpatterns = [
    path('', include(router.urls)),
]