from django.db import models


class Paciente(models.Model):
    """
    Modelo que mapea la tabla 'paciente' del esquema 'historia_clinica'
    """
    id_paciente = models.BigAutoField(primary_key=True)
    tipo_documento = models.CharField(max_length=4)
    numero_documento = models.CharField(max_length=20, unique=True)
    primer_nombre = models.CharField(max_length=50)
    segundo_nombre = models.CharField(max_length=50, blank=True, null=True)
    primer_apellido = models.CharField(max_length=50)
    segundo_apellido = models.CharField(max_length=50, blank=True, null=True)
    fecha_nacimiento = models.DateField()
    sexo = models.CharField(max_length=1)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(max_length=100, blank=True, null=True)
    direccion = models.TextField(blank=True, null=True)
    ciudad = models.CharField(max_length=100, blank=True, null=True)
    departamento = models.CharField(max_length=100, blank=True, null=True)
    pais = models.CharField(max_length=100, default='Colombia')
    estado_civil = models.CharField(max_length=20, blank=True, null=True)
    grupo_sanguineo = models.CharField(max_length=3, blank=True, null=True)
    factor_rh = models.CharField(max_length=1, blank=True, null=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'paciente'
        managed = False  # Django no gestionará la tabla (ya existe)
        ordering = ['-fecha_registro']

    def __str__(self):
        return f"{self.numero_documento} - {self.primer_nombre} {self.primer_apellido}"


class ProfesionalSalud(models.Model):
    """
    Modelo que mapea la tabla 'profesional_salud' del esquema 'historia_clinica'
    """
    id_profesional = models.BigAutoField(primary_key=True)
    tipo_documento = models.CharField(max_length=4)
    numero_documento = models.CharField(max_length=20, unique=True)
    primer_nombre = models.CharField(max_length=50)
    segundo_nombre = models.CharField(max_length=50, blank=True, null=True)
    primer_apellido = models.CharField(max_length=50)
    segundo_apellido = models.CharField(max_length=50, blank=True, null=True)
    especialidad = models.CharField(max_length=100)
    registro_profesional = models.CharField(max_length=50, unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(max_length=100)
    activo = models.BooleanField(default=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'profesional_salud'
        managed = False
        ordering = ['especialidad', 'primer_apellido']

    def __str__(self):
        return f"{self.especialidad} - {self.primer_nombre} {self.primer_apellido}"


class Encuentro(models.Model):
    """
    Modelo que mapea la tabla 'encuentro' del esquema 'historia_clinica'
    Representa encuentros médicos entre pacientes y profesionales
    """
    id_encuentro = models.BigAutoField(primary_key=True)
    id_paciente = models.ForeignKey(
        Paciente,
        on_delete=models.CASCADE,
        db_column='id_paciente',
        related_name='encuentros'
    )
    id_profesional = models.ForeignKey(
        ProfesionalSalud,
        on_delete=models.CASCADE,
        db_column='id_profesional',
        related_name='encuentros'
    )
    fecha_encuentro = models.DateTimeField()
    tipo_encuentro = models.CharField(max_length=50)  # consulta, urgencia, control, etc.
    motivo_consulta = models.TextField()
    diagnostico = models.TextField(blank=True, null=True)
    tratamiento = models.TextField(blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)
    estado = models.CharField(max_length=20, default='programado')  # programado, realizado, cancelado
    fecha_registro = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'encuentro'
        managed = False
        ordering = ['-fecha_encuentro']

    def __str__(self):
        return f"Encuentro {self.id_encuentro} - {self.id_paciente} - {self.fecha_encuentro}"
