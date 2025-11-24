from rest_framework import serializers
from .models import Specialist, SpecialistRole


class SpecialistSerializer(serializers.ModelSerializer):
    nombre_completo = serializers.SerializerMethodField()

    class Meta:
        model = Specialist
        fields = '__all__'
        read_only_fields = ['id_profesional', 'usuario_creacion', 'usuario_modificacion']

    def get_nombre_completo(self, obj):
        return f"{obj.nombres} {obj.apellidos}"


class SpecialistRoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = SpecialistRole
        fields = '__all__'