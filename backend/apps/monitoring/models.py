from django.db import models


class DispositivoWearable(models.Model):
    """
    Modelo que mapea la tabla 'dispositivo_wearable' del esquema 'vitalcare_monitoreo'
    """
    id_dispositivo = models.BigAutoField(primary_key=True)
    id_paciente = models.ForeignKey(
        'historia_clinica.Paciente',
        on_delete=models.CASCADE,
        db_column='id_paciente',
        related_name='dispositivos'
    )
    numero_serie = models.CharField(max_length=100, unique=True)
    tipo_dispositivo = models.CharField(max_length=50)  # smartwatch, pulsera, monitor, etc.
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    fecha_asignacion = models.DateTimeField(auto_now_add=True)
    fecha_ultima_sincronizacion = models.DateTimeField(blank=True, null=True)
    estado = models.CharField(max_length=20, default='activo')  # activo, inactivo, mantenimiento
    nivel_bateria = models.IntegerField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'dispositivo_wearable'
        managed = False
        ordering = ['-fecha_asignacion']

    def __str__(self):
        return f"{self.tipo_dispositivo} - {self.numero_serie}"


class DatosWearable(models.Model):
    """
    Modelo que mapea la tabla 'datos_wearable' del esquema 'vitalcare_monitoreo'
    Almacena los datos en tiempo real de los wearables
    """
    id_dato = models.BigAutoField(primary_key=True)
    id_dispositivo = models.ForeignKey(
        DispositivoWearable,
        on_delete=models.CASCADE,
        db_column='id_dispositivo',
        related_name='datos'
    )
    id_paciente = models.ForeignKey(
        'historia_clinica.Paciente',
        on_delete=models.CASCADE,
        db_column='id_paciente',
        related_name='datos_wearable'
    )
    frecuencia_cardiaca = models.IntegerField(blank=True, null=True)
    presion_arterial_sistolica = models.IntegerField(blank=True, null=True)
    presion_arterial_diastolica = models.IntegerField(blank=True, null=True)
    saturacion_oxigeno = models.IntegerField(blank=True, null=True)
    temperatura_corporal = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    pasos = models.IntegerField(blank=True, null=True)
    calorias = models.IntegerField(blank=True, null=True)
    distancia = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)  # en km
    nivel_estres = models.IntegerField(blank=True, null=True)  # escala 1-10
    calidad_sueno = models.IntegerField(blank=True, null=True)  # escala 1-100
    timestamp = models.DateTimeField()
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'datos_wearable'
        managed = False
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['-timestamp']),
            models.Index(fields=['id_paciente', '-timestamp']),
        ]

    def __str__(self):
        return f"Datos de {self.id_paciente} - {self.timestamp}"


# Mantener compatibilidad con modelo anterior
class PatientData(models.Model):
    """
    Modelo legacy - usar DatosWearable para nuevos desarrollos
    """
    wearable_id = models.CharField(max_length=100)
    heart_rate = models.IntegerField()
    blood_pressure = models.CharField(max_length=10)
    oxygen_saturation = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
    assigned_specialist = models.ForeignKey(
        'specialists.Specialist',
        on_delete=models.SET_NULL,
        null=True
    )

    class Meta:
        db_table = 'monitoring_patientdata'  # Tabla diferente para no conflictuar

    def __str__(self):
        return f"Data from {self.wearable_id} at {self.timestamp}"