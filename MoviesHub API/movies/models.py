
from django.db import models

class Genero(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class Pelicula(models.Model):
    titulo = models.CharField(max_length=200)
    director = models.CharField(max_length=100)
    anio_estreno = models.IntegerField()
    descripcion = models.TextField()

    genero = models.ForeignKey(
        Genero,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.titulo


class Resena(models.Model):
    autor = models.CharField(max_length=100)
    comentario = models.TextField()
    calificacion = models.IntegerField()

    pelicula = models.ForeignKey(
        Pelicula,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.autor