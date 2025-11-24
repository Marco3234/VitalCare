from django.db import models


class AlertaAutomatica(models.Model):
    """
    Modelo que mapea la tabla 'alertas_automaticas' del esquema 'vitalcare_monitoreo'
    """
    NIVEL_PRIORIDAD_CHOICES = [
        ('CRITICA', 'Crítica'),
        ('ALTA', 'Alta'),
        ('MEDIA', 'Media'),
        ('BAJA', 'Baja'),
    ]

    ESTADO_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('EN_PROCESO', 'En Proceso'),
        ('RESUELTA', 'Resuelta'),
        ('IGNORADA', 'Ignorada'),
    ]

    id_alerta = models.BigAutoField(primary_key=True)
    id_paciente = models.ForeignKey(
        'historia_clinica.Paciente',
        on_delete=models.CASCADE,
        db_column='id_paciente',
        related_name='alertas'
    )
    id_dispositivo = models.ForeignKey(
        'monitoring.DispositivoWearable',
        on_delete=models.CASCADE,
        db_column='id_dispositivo',
        related_name='alertas',
        blank=True,
        null=True
    )
    id_dato = models.ForeignKey(
        'monitoring.DatosWearable',
        on_delete=models.CASCADE,
        db_column='id_dato',
        related_name='alertas',
        blank=True,
        null=True
    )
    tipo_alerta = models.CharField(max_length=50)  # frecuencia_cardiaca, presion_arterial, etc.
    nivel_prioridad = models.CharField(max_length=10, choices=NIVEL_PRIORIDAD_CHOICES)
    mensaje = models.TextField()
    descripcion = models.TextField(blank=True, null=True)
    valor_detectado = models.CharField(max_length=100, blank=True, null=True)
    umbral_configurado = models.CharField(max_length=100, blank=True, null=True)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='PENDIENTE')
    fecha_generacion = models.DateTimeField(auto_now_add=True)
    fecha_notificacion = models.DateTimeField(blank=True, null=True)
    fecha_resolucion = models.DateTimeField(blank=True, null=True)
    id_especialista_asignado = models.ForeignKey(
        'specialists.Specialist',
        on_delete=models.SET_NULL,
        db_column='id_especialista_asignado',
        related_name='alertas_asignadas',
        blank=True,
        null=True
    )
    notificado = models.BooleanField(default=False)
    notas_resolucion = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'alertas_automaticas'
        managed = False
        ordering = ['-fecha_generacion', '-nivel_prioridad']
        indexes = [
            models.Index(fields=['-fecha_generacion']),
            models.Index(fields=['estado', '-fecha_generacion']),
            models.Index(fields=['nivel_prioridad', '-fecha_generacion']),
        ]

    def __str__(self):
        return f"{self.nivel_prioridad} - {self.tipo_alerta} - Paciente {self.id_paciente}"


# Modelo legacy - mantener para compatibilidad
class Alert(models.Model):
    """Modelo legacy - usar AlertaAutomatica para nuevos desarrollos"""
    ALERT_LEVEL_CHOICES = [
        ('CRITICAL', 'Critical'),
        ('MEDIUM', 'Medium'),
        ('LOW', 'Low'),
    ]

    patient_data = models.ForeignKey('monitoring.PatientData', on_delete=models.CASCADE)
    alert_level = models.CharField(max_length=10, choices=ALERT_LEVEL_CHOICES)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    specialist_notified = models.BooleanField(default=False)

    class Meta:
        db_table = 'alerts_alert'

    def __str__(self):
        return f"{self.alert_level} alert for {self.patient_data.wearable_id} at {self.timestamp}"