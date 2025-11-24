from rest_framework import serializers
from .models import UsuarioSistema, Administrador, MainAdmin, SubAdmin


class UsuarioSistemaSerializer(serializers.ModelSerializer):
    class Meta:
        model = UsuarioSistema
        fields = '__all__'
        read_only_fields = ['id_usuario', 'fecha_creacion', 'fecha_ultimo_acceso']
        extra_kwargs = {
            'password_hash': {'write_only': True}
        }


class AdministradorSerializer(serializers.ModelSerializer):
    usuario_info = UsuarioSistemaSerializer(source='id_usuario', read_only=True)
    admin_superior_info = serializers.StringRelatedField(source='id_admin_superior', read_only=True)

    class Meta:
        model = Administrador
        fields = '__all__'
        read_only_fields = ['id_administrador', 'fecha_asignacion']


# Serializers legacy
class MainAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = MainAdmin
        fields = '__all__'


class SubAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubAdmin
        fields = '__all__'