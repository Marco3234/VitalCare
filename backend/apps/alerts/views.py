from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta
from .models import AlertaAutomatica, Alert
from .serializers import AlertaAutomaticaSerializer, AlertSerializer


class AlertaAutomaticaViewSet(viewsets.ModelViewSet):
    queryset = AlertaAutomatica.objects.all()
    serializer_class = AlertaAutomaticaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['tipo_alerta', 'mensaje', 'id_paciente__numero_documento']
    ordering_fields = ['fecha_generacion', 'nivel_prioridad', 'estado']

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtrar por nivel de prioridad
        nivel_prioridad = self.request.query_params.get('nivel_prioridad', None)
        if nivel_prioridad:
            queryset = queryset.filter(nivel_prioridad=nivel_prioridad)
        
        # Filtrar por estado
        estado = self.request.query_params.get('estado', None)
        if estado:
            queryset = queryset.filter(estado=estado)
        
        # Filtrar por paciente
        paciente_id = self.request.query_params.get('paciente_id', None)
        if paciente_id:
            queryset = queryset.filter(id_paciente=paciente_id)
        
        # Filtrar por especialista asignado
        especialista_id = self.request.query_params.get('especialista_id', None)
        if especialista_id:
            queryset = queryset.filter(id_especialista_asignado=especialista_id)
        
        return queryset

    @action(detail=False, methods=['get'])
    def criticas_pendientes(self, request):
        """Obtener alertas críticas pendientes"""
        alertas = self.queryset.filter(
            nivel_prioridad='CRITICA',
            estado='PENDIENTE'
        ).order_by('-fecha_generacion')
        serializer = self.get_serializer(alertas, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def sin_asignar(self, request):
        """Obtener alertas sin especialista asignado"""
        alertas = self.queryset.filter(
            id_especialista_asignado__isnull=True,
            estado='PENDIENTE'
        ).order_by('-nivel_prioridad', '-fecha_generacion')
        serializer = self.get_serializer(alertas, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def asignar_especialista(self, request, pk=None):
        """Asignar especialista a una alerta"""
        alerta = self.get_object()
        especialista_id = request.data.get('especialista_id')
        
        if especialista_id:
            from apps.specialists.models import Specialist
            try:
                especialista = Specialist.objects.get(id=especialista_id)
                alerta.id_especialista_asignado = especialista
                alerta.estado = 'EN_PROCESO'
                alerta.save()
                return Response({'status': 'especialista asignado'})
            except Specialist.DoesNotExist:
                return Response({'error': 'Especialista no encontrado'}, status=404)
        
        return Response({'error': 'especialista_id requerido'}, status=400)

    @action(detail=True, methods=['post'])
    def resolver(self, request, pk=None):
        """Marcar alerta como resuelta"""
        alerta = self.get_object()
        alerta.estado = 'RESUELTA'
        alerta.fecha_resolucion = timezone.now()
        alerta.notas_resolucion = request.data.get('notas_resolucion', '')
        alerta.save()
        return Response({'status': 'alerta resuelta'})


class AlertViewSet(viewsets.ModelViewSet):
    """ViewSet legacy - usar AlertaAutomaticaViewSet para nuevos desarrollos"""
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return super().get_queryset()