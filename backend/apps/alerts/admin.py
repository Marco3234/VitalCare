from django.contrib import admin
from .models import AlertaAutomatica, Alert


@admin.register(AlertaAutomatica)
class AlertaAutomaticaAdmin(admin.ModelAdmin):
    list_display = ['id_alerta', 'nivel_prioridad', 'tipo_alerta', 'id_paciente', 'estado', 'notificado', 'fecha_generacion']
    list_filter = ['nivel_prioridad', 'estado', 'tipo_alerta', 'notificado', 'fecha_generacion']
    search_fields = ['id_paciente__numero_documento', 'tipo_alerta', 'mensaje']
    readonly_fields = ['fecha_generacion', 'fecha_notificacion', 'fecha_resolucion']
    date_hierarchy = 'fecha_generacion'
    
    fieldsets = (
        ('Información de Alerta', {
            'fields': ('tipo_alerta', 'nivel_prioridad', 'mensaje', 'descripcion')
        }),
        ('Datos Relacionados', {
            'fields': ('id_paciente', 'id_dispositivo', 'id_dato', 'valor_detectado', 'umbral_configurado')
        }),
        ('Estado y Asignación', {
            'fields': ('estado', 'id_especialista_asignado', 'notificado')
        }),
        ('Fechas', {
            'fields': ('fecha_generacion', 'fecha_notificacion', 'fecha_resolucion')
        }),
        ('Resolución', {
            'fields': ('notas_resolucion',)
        }),
    )


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    """Admin legacy"""
    list_display = ['id', 'alert_level', 'patient_data', 'timestamp', 'specialist_notified']
    search_fields = ['patient_data__wearable_id', 'message']
    list_filter = ['alert_level', 'specialist_notified', 'timestamp']
    ordering = ['-timestamp']