from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Recurs
from .serializers import RecursSerializer

class RecursViewSet(viewsets.ModelViewSet):
    queryset = Recurs.objects.all()
    serializer_class = RecursSerializer
    # Filtres i cerca
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['categoria']
    search_fields = ['titol', 'descripcio']
