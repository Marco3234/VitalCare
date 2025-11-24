from django.contrib import admin
from .models import Paciente, ProfesionalSalud, Encuentro


@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ['numero_documento', 'primer_nombre', 'primer_apellido', 'fecha_nacimiento', 'activo']
    list_filter = ['activo', 'sexo', 'grupo_sanguineo']
    search_fields = ['numero_documento', 'primer_nombre', 'primer_apellido', 'email']
    readonly_fields = ['fecha_registro']


@admin.register(ProfesionalSalud)
class ProfesionalSaludAdmin(admin.ModelAdmin):
    list_display = ['numero_documento', 'primer_nombre', 'primer_apellido', 'especialidad', 'registro_profesional', 'activo']
    list_filter = ['activo', 'especialidad']
    search_fields = ['numero_documento', 'primer_nombre', 'primer_apellido', 'registro_profesional', 'email']
    readonly_fields = ['fecha_registro']


@admin.register(Encuentro)
class EncuentroAdmin(admin.ModelAdmin):
    list_display = ['id_encuentro', 'id_paciente', 'id_profesional', 'fecha_encuentro', 'tipo_encuentro', 'estado']
    list_filter = ['estado', 'tipo_encuentro', 'fecha_encuentro']
    search_fields = ['id_paciente__numero_documento', 'id_profesional__numero_documento', 'motivo_consulta']
    readonly_fields = ['fecha_registro', 'fecha_actualizacion']
    date_hierarchy = 'fecha_encuentro'
