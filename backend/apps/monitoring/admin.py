from django.contrib import admin
from .models import DispositivoWearable, DatosWearable, PatientData


@admin.register(DispositivoWearable)
class DispositivoWearableAdmin(admin.ModelAdmin):
    list_display = ['numero_serie', 'tipo_dispositivo', 'marca', 'modelo', 'estado', 'nivel_bateria', 'activo']
    list_filter = ['tipo_dispositivo', 'marca', 'estado', 'activo']
    search_fields = ['numero_serie', 'marca', 'modelo', 'id_paciente__numero_documento']
    readonly_fields = ['fecha_asignacion', 'fecha_ultima_sincronizacion']


@admin.register(DatosWearable)
class DatosWearableAdmin(admin.ModelAdmin):
    list_display = ['id_dato', 'id_paciente', 'frecuencia_cardiaca', 'saturacion_oxigeno', 'timestamp']
    list_filter = ['timestamp', 'fecha_registro']
    search_fields = ['id_paciente__numero_documento', 'id_dispositivo__numero_serie']
    readonly_fields = ['fecha_registro']
    date_hierarchy = 'timestamp'


@admin.register(PatientData)
class PatientDataAdmin(admin.ModelAdmin):
    list_display = ['wearable_id', 'heart_rate', 'oxygen_saturation', 'timestamp']
    list_filter = ['timestamp']
    search_fields = ['wearable_id']