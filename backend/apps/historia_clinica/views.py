from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from .models import Paciente, ProfesionalSalud, Encuentro
from .serializers import PacienteSerializer, ProfesionalSaludSerializer, EncuentroSerializer


class PacienteViewSet(viewsets.ModelViewSet):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['numero_documento', 'primer_nombre', 'primer_apellido', 'email']
    ordering_fields = ['fecha_registro', 'primer_apellido']


class ProfesionalSaludViewSet(viewsets.ModelViewSet):
    queryset = ProfesionalSalud.objects.all()
    serializer_class = ProfesionalSaludSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['numero_documento', 'primer_nombre', 'primer_apellido', 'especialidad']
    ordering_fields = ['especialidad', 'primer_apellido']


class EncuentroViewSet(viewsets.ModelViewSet):
    queryset = Encuentro.objects.all()
    serializer_class = EncuentroSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['id_paciente__numero_documento', 'id_profesional__numero_documento']
    ordering_fields = ['fecha_encuentro', 'fecha_registro']
