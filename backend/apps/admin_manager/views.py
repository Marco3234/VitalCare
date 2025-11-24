from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action
from .models import UsuarioSistema, Administrador, MainAdmin, SubAdmin
from .serializers import (
    UsuarioSistemaSerializer, 
    AdministradorSerializer, 
    MainAdminSerializer, 
    SubAdminSerializer
)


class UsuarioSistemaViewSet(viewsets.ModelViewSet):
    queryset = UsuarioSistema.objects.all()
    serializer_class = UsuarioSistemaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre_usuario', 'email', 'primer_nombre', 'primer_apellido']
    ordering_fields = ['fecha_creacion', 'fecha_ultimo_acceso']

    def get_queryset(self):
        queryset = super().get_queryset()
        tipo_usuario = self.request.query_params.get('tipo_usuario', None)
        if tipo_usuario:
            queryset = queryset.filter(tipo_usuario=tipo_usuario)
        return queryset

    @action(detail=True, methods=['post'])
    def desbloquear(self, request, pk=None):
        """Desbloquear usuario y resetear intentos fallidos"""
        usuario = self.get_object()
        usuario.bloqueado = False
        usuario.intentos_fallidos = 0
        usuario.save()
        return Response({'status': 'usuario desbloqueado'})


class AdministradorViewSet(viewsets.ModelViewSet):
    queryset = Administrador.objects.all()
    serializer_class = AdministradorSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['id_usuario__nombre_usuario', 'area_responsabilidad']
    ordering_fields = ['fecha_asignacion', 'tipo_admin']

    def get_queryset(self):
        queryset = super().get_queryset()
        tipo_admin = self.request.query_params.get('tipo_admin', None)
        if tipo_admin:
            queryset = queryset.filter(tipo_admin=tipo_admin)
        return queryset

    @action(detail=True, methods=['get'])
    def subadministradores(self, request, pk=None):
        """Obtener subadministradores de un admin principal"""
        admin = self.get_object()
        subs = Administrador.objects.filter(id_admin_superior=admin)
        serializer = self.get_serializer(subs, many=True)
        return Response(serializer.data)


# ViewSets legacy - mantener para compatibilidad
class MainAdminViewSet(viewsets.ModelViewSet):
    queryset = MainAdmin.objects.all()
    serializer_class = MainAdminSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class SubAdminViewSet(viewsets.ModelViewSet):
    queryset = SubAdmin.objects.all()
    serializer_class = SubAdminSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)