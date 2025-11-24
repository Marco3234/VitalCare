from rest_framework import serializers
from .models import AlertaAutomatica, Alert


class AlertaAutomaticaSerializer(serializers.ModelSerializer):
    paciente_info = serializers.StringRelatedField(source='id_paciente', read_only=True)
    dispositivo_info = serializers.StringRelatedField(source='id_dispositivo', read_only=True)
    especialista_info = serializers.StringRelatedField(source='id_especialista_asignado', read_only=True)

    class Meta:
        model = AlertaAutomatica
        fields = '__all__'
        read_only_fields = ['id_alerta', 'fecha_generacion']


class AlertSerializer(serializers.ModelSerializer):
    """Serializer legacy - usar AlertaAutomaticaSerializer para nuevos desarrollos"""
    class Meta:
        model = Alert
        fields = '__all__'