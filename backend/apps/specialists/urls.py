from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SpecialistViewSet, SpecialistRoleViewSet

router = DefaultRouter()
router.register(r'', SpecialistViewSet, basename='specialist')
router.register(r'roles', SpecialistRoleViewSet, basename='specialist-role')

urlpatterns = [
    path('', include(router.urls)),
]