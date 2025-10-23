from django.db import models
from django.contrib.auth.models import User

from profesor.models import Profesor
from curso.models import Materia
from alumno.models import Alumno

# Create your models here.
class TipoActividad(models.Model):
    Nombre = models.CharField(max_length=50)
    Descripcion = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)


    def __str__(self):
        return self.Nombre

class Semestre(models.Model):
    ESTADO_CHOICES = (
        (1, 'Activo'),
        (2, 'Inactivo')
    )
    Nombre = models.CharField(max_length=100)
    FechaInicio = models.DateField()
    FechaFin = models.DateField()
    Estado = models.IntegerField(choices=ESTADO_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.Nombre

class Actividad(models.Model):
    ESTADO_CHOICES = (
        (1, 'Activa'),
        (2, 'Cerrada'),
        (3, 'Cancelada')
    )
    Titulo = models.CharField(max_length=100)
    Descripcion = models.TextField(blank=True, null=True)
    Tipo = models.ForeignKey(TipoActividad, on_delete=models.CASCADE)
    Materia = models.ForeignKey(Materia, on_delete=models.CASCADE)
    Profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE)
    Semestre = models.ForeignKey(Semestre, on_delete=models.CASCADE)
    FechaEntrega = models.DateField()
    Porcentaje = models.FloatField()
    Estado = models.IntegerField(choices=ESTADO_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.Titulo} - {self.Materia.Nombre}"

class NotaActividad(models.Model):
    Actividad = models.ForeignKey(Actividad, on_delete=models.CASCADE)
    Alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    Nota = models.FloatField()
    Observaciones = models.TextField(blank=True, null=True)
    FechaRegistro = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.Alumno.Nombre} - {self.Actividad.Titulo} ({self.Nota})"