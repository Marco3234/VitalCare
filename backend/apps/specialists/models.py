from django.db import models


class Specialist(models.Model):
    """
    Modelo que mapea a la tabla profesional_salud existente en PostgreSQL.
    No crea nuevas tablas (managed=False).
    """
    id_profesional = models.BigAutoField(primary_key=True)
    tipo_documento = models.CharField(max_length=50)
    numero_documento = models.CharField(max_length=50, unique=True)
    nombres = models.CharField(max_length=200)
    apellidos = models.CharField(max_length=200)
    profesion = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100, null=True, blank=True)
    registro_medico = models.CharField(max_length=100, null=True, blank=True)
    tarjeta_profesional = models.CharField(max_length=100, null=True, blank=True)
    telefono = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    estado = models.CharField(max_length=20, default='ACTIVO')
    usuario_creacion = models.CharField(max_length=100, null=True, blank=True)
    usuario_modificacion = models.CharField(max_length=100, null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        managed = False  # No crear/modificar tabla
        db_table = '"historia_clinica"."profesional_salud"'

    def __str__(self):
        return f"{self.nombres} {self.apellidos} - {self.especialidad}"


class SpecialistRole(models.Model):
    """
    Modelo legacy - mantener para compatibilidad.
    Usar campo 'especialidad' en Specialist en su lugar.
    """
    name = models.CharField(max_length=100)
    permissions = models.JSONField(default=dict)

    def __str__(self):
        return self.name