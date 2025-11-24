from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/historia-clinica/', include('apps.historia_clinica.urls')),
    path('api/admin/', include('apps.admin_manager.urls')),
    path('api/specialists/', include('apps.specialists.urls')),
    path('api/monitoring/', include('apps.monitoring.urls')),
    path('api/alerts/', include('apps.alerts.urls')),
]