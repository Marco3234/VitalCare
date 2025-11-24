from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta
from .models import DispositivoWearable, DatosWearable, PatientData
from .serializers import DispositivoWearableSerializer, DatosWearableSerializer, PatientDataSerializer


class DispositivoWearableViewSet(viewsets.ModelViewSet):
    queryset = DispositivoWearable.objects.all()
    serializer_class = DispositivoWearableSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['numero_serie', 'tipo_dispositivo', 'marca', 'modelo']
    ordering_fields = ['fecha_asignacion', 'fecha_ultima_sincronizacion']

    @action(detail=True, methods=['get'])
    def ultimos_datos(self, request, pk=None):
        """Obtener los últimos datos del dispositivo"""
        dispositivo = self.get_object()
        datos = DatosWearable.objects.filter(id_dispositivo=dispositivo).order_by('-timestamp')[:50]
        serializer = DatosWearableSerializer(datos, many=True)
        return Response(serializer.data)


class DatosWearableViewSet(viewsets.ModelViewSet):
    queryset = DatosWearable.objects.all()
    serializer_class = DatosWearableSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    ordering_fields = ['timestamp', 'fecha_registro']

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtrar por paciente
        paciente_id = self.request.query_params.get('paciente_id', None)
        if paciente_id:
            queryset = queryset.filter(id_paciente=paciente_id)
        
        # Filtrar por dispositivo
        dispositivo_id = self.request.query_params.get('dispositivo_id', None)
        if dispositivo_id:
            queryset = queryset.filter(id_dispositivo=dispositivo_id)
        
        # Filtrar por rango de fechas
        fecha_inicio = self.request.query_params.get('fecha_inicio', None)
        fecha_fin = self.request.query_params.get('fecha_fin', None)
        
        if fecha_inicio:
            queryset = queryset.filter(timestamp__gte=fecha_inicio)
        if fecha_fin:
            queryset = queryset.filter(timestamp__lte=fecha_fin)
        
        return queryset

    @action(detail=False, methods=['get'])
    def tiempo_real(self, request):
        """Obtener datos en tiempo real (últimas 24 horas)"""
        hace_24h = timezone.now() - timedelta(hours=24)
        datos = self.queryset.filter(timestamp__gte=hace_24h)
        serializer = self.get_serializer(datos, many=True)
        return Response(serializer.data)


class PatientDataViewSet(viewsets.ModelViewSet):
    """ViewSet legacy - mantener para compatibilidad"""
    queryset = PatientData.objects.all()
    serializer_class = PatientDataSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save()

    def perform_update(self, serializer):
        serializer.save()

    def perform_destroy(self, instance):
        instance.delete()