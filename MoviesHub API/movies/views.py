from rest_framework import viewsets

from .models import (
    Genero,
    Pelicula,
    Resena
)

from .serializers import (
    GeneroSerializer,
    PeliculaSerializer,
    ResenaSerializer
)

class GeneroViewSet(viewsets.ModelViewSet):
    queryset = Genero.objects.all()
    serializer_class = GeneroSerializer


class PeliculaViewSet(viewsets.ModelViewSet):
    queryset = Pelicula.objects.all()
    serializer_class = PeliculaSerializer
    filterset_fields = ['genero', 'anio_estreno']


class ResenaViewSet(viewsets.ModelViewSet):
    queryset = Resena.objects.all()
    serializer_class = ResenaSerializer
    filterset_fields = ['pelicula']