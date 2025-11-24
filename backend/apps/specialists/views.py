from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Specialist, SpecialistRole
from .serializers import SpecialistSerializer, SpecialistRoleSerializer


class SpecialistViewSet(viewsets.ModelViewSet):
    queryset = Specialist.objects.all()
    serializer_class = SpecialistSerializer
    permission_classes = [AllowAny]  # Cambiar a IsAuthenticated en producción
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['numero_documento', 'nombres', 'apellidos', 'especialidad', 'email']
    ordering_fields = ['apellidos', 'especialidad', 'estado']

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtrar por especialidad
        especialidad = self.request.query_params.get('especialidad', None)
        if especialidad:
            queryset = queryset.filter(especialidad__icontains=especialidad)
        
        # Filtrar por estado
        estado = self.request.query_params.get('estado', None)
        if estado:
            queryset = queryset.filter(estado=estado)
        
        # Filtrar solo activos
        activos_solo = self.request.query_params.get('activos', None)
        if activos_solo:
            queryset = queryset.filter(is_active=True, estado='ACTIVO')
        
        return queryset

    @action(detail=False, methods=['get'])
    def por_especialidad(self, request):
        """Listar especialistas agrupados por especialidad"""
        especialidades = Specialist.objects.filter(
            is_active=True
        ).values('especialidad').distinct()
        
        resultado = []
        for esp in especialidades:
            if esp['especialidad']:
                especialistas = Specialist.objects.filter(
                    especialidad=esp['especialidad'],
                    is_active=True
                )
                resultado.append({
                    'especialidad': esp['especialidad'],
                    'especialistas': SpecialistSerializer(especialistas, many=True).data
                })
        
        return Response(resultado)


class SpecialistRoleViewSet(viewsets.ModelViewSet):
    queryset = SpecialistRole.objects.all()
    serializer_class = SpecialistRoleSerializer
    permission_classes = [AllowAny]  # Cambiar a IsAuthenticated en producción