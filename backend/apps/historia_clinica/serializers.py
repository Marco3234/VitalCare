from rest_framework import serializers
from .models import Paciente, ProfesionalSalud, Encuentro


class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = '__all__'
        read_only_fields = ['id_paciente', 'fecha_registro']


class ProfesionalSaludSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfesionalSalud
        fields = '__all__'
        read_only_fields = ['id_profesional', 'fecha_registro']


class EncuentroSerializer(serializers.ModelSerializer):
    paciente_info = PacienteSerializer(source='id_paciente', read_only=True)
    profesional_info = ProfesionalSaludSerializer(source='id_profesional', read_only=True)

    class Meta:
        model = Encuentro
        fields = '__all__'
        read_only_fields = ['id_encuentro', 'fecha_registro', 'fecha_actualizacion']
