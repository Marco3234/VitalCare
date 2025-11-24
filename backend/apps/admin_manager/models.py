from django.db import models
from django.contrib.auth.models import User


class UsuarioSistema(models.Model):
    """
    Modelo que mapea la tabla 'usuario_sistema' del esquema 'vitalcare_administracion'
    """
    id_usuario = models.BigAutoField(primary_key=True)
    nombre_usuario = models.CharField(max_length=50, unique=True)
    email = models.EmailField(max_length=100, unique=True)
    password_hash = models.CharField(max_length=255)
    tipo_usuario = models.CharField(max_length=20)  # admin_principal, subadmin, especialista
    primer_nombre = models.CharField(max_length=50)
    segundo_nombre = models.CharField(max_length=50, blank=True, null=True)
    primer_apellido = models.CharField(max_length=50)
    segundo_apellido = models.CharField(max_length=50, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_ultimo_acceso = models.DateTimeField(blank=True, null=True)
    intentos_fallidos = models.IntegerField(default=0)
    bloqueado = models.BooleanField(default=False)

    class Meta:
        db_table = 'usuario_sistema'
        managed = False
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f"{self.nombre_usuario} - {self.tipo_usuario}"


class Administrador(models.Model):
    """
    Modelo que mapea la tabla 'administrador' del esquema 'vitalcare_administracion'
    """
    id_administrador = models.BigAutoField(primary_key=True)
    id_usuario = models.OneToOneField(
        UsuarioSistema,
        on_delete=models.CASCADE,
        db_column='id_usuario',
        related_name='administrador'
    )
    tipo_admin = models.CharField(max_length=20)  # principal, subadmin
    id_admin_superior = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        db_column='id_admin_superior',
        blank=True,
        null=True,
        related_name='subadministradores'
    )
    permisos = models.JSONField(default=dict)
    area_responsabilidad = models.CharField(max_length=100, blank=True, null=True)
    fecha_asignacion = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'administrador'
        managed = False
        ordering = ['tipo_admin', '-fecha_asignacion']

    def __str__(self):
        return f"{self.tipo_admin} - {self.id_usuario.nombre_usuario}"


# Modelos legacy - mantener para compatibilidad
class MainAdmin(models.Model):
    """Modelo legacy - usar Administrador para nuevos desarrollos"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'admin_manager_mainadmin'


class SubAdmin(models.Model):
    """Modelo legacy - usar Administrador para nuevos desarrollos"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    main_admin = models.ForeignKey(MainAdmin, on_delete=models.CASCADE)
    permissions = models.JSONField()

    class Meta:
        db_table = 'admin_manager_subadmin'