from django.db import models

class Video(models.Model):
    titulo = models.CharField(max_length=100)
    url = models.URLField()
    descripcion = models.TextField()

    def __str__(self):
        return self.titulo


class Usuario(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()

    def __str__(self):
        return self.nombre


