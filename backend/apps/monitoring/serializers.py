from rest_framework import serializers
from .models import DispositivoWearable, DatosWearable, PatientData


class DispositivoWearableSerializer(serializers.ModelSerializer):
    paciente_info = serializers.StringRelatedField(source='id_paciente', read_only=True)

    class Meta:
        model = DispositivoWearable
        fields = '__all__'
        read_only_fields = ['id_dispositivo', 'fecha_asignacion']


class DatosWearableSerializer(serializers.ModelSerializer):
    dispositivo_info = serializers.StringRelatedField(source='id_dispositivo', read_only=True)
    paciente_info = serializers.StringRelatedField(source='id_paciente', read_only=True)

    class Meta:
        model = DatosWearable
        fields = '__all__'
        read_only_fields = ['id_dato', 'fecha_registro']


class PatientDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientData
        fields = ['id', 'wearable_id', 'heart_rate', 'blood_pressure', 'oxygen_saturation', 'timestamp', 'assigned_specialist']