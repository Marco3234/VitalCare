from django.contrib import admin
from .models import UsuarioSistema, Administrador, MainAdmin, SubAdmin


@admin.register(UsuarioSistema)
class UsuarioSistemaAdmin(admin.ModelAdmin):
    list_display = ['nombre_usuario', 'email', 'tipo_usuario', 'activo', 'bloqueado', 'fecha_creacion']
    list_filter = ['tipo_usuario', 'activo', 'bloqueado']
    search_fields = ['nombre_usuario', 'email', 'primer_nombre', 'primer_apellido']
    readonly_fields = ['fecha_creacion', 'fecha_ultimo_acceso', 'password_hash']
    fieldsets = (
        ('Información de Usuario', {
            'fields': ('nombre_usuario', 'email', 'password_hash', 'tipo_usuario')
        }),
        ('Información Personal', {
            'fields': ('primer_nombre', 'segundo_nombre', 'primer_apellido', 'segundo_apellido', 'telefono')
        }),
        ('Estado y Seguridad', {
            'fields': ('activo', 'bloqueado', 'intentos_fallidos')
        }),
        ('Fechas', {
            'fields': ('fecha_creacion', 'fecha_ultimo_acceso')
        }),
    )


@admin.register(Administrador)
class AdministradorAdmin(admin.ModelAdmin):
    list_display = ['id_administrador', 'get_nombre_usuario', 'tipo_admin', 'area_responsabilidad', 'activo']
    list_filter = ['tipo_admin', 'activo', 'fecha_asignacion']
    search_fields = ['id_usuario__nombre_usuario', 'area_responsabilidad']
    readonly_fields = ['fecha_asignacion']

    def get_nombre_usuario(self, obj):
        return obj.id_usuario.nombre_usuario
    get_nombre_usuario.short_description = 'Usuario'


# Admin legacy
admin.site.register(MainAdmin)
admin.site.register(SubAdmin)