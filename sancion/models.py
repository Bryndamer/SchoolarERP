from django.db import models
from django.contrib.auth.models import User

from alumno.models import Alumno
from curso.models import Materia

# Create your models here.
class TipoSancion(models.Model):

    ESTADO_CHOICES = (
        (1, 'Activa'),
        (2, 'Inactiva')
    )

    Nombre = models.CharField(max_length=100)
    Descripcion = models.TextField(blank=True, null=True)
    Severidad = models.IntegerField(help_text="Valor numérico que representa el peso de la sanción")
    Estado = models.IntegerField(choices=ESTADO_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.Nombre} (Severidad: {self.Severidad})"

class SancionAlumno(models.Model):
    Alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    TipoSancion = models.ForeignKey(TipoSancion, on_delete=models.CASCADE)
    Materia = models.ForeignKey(Materia, on_delete=models.SET_NULL, null=True, blank=True)
    FechaSancion = models.DateTimeField()
    Observacion = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.Alumno} - {self.TipoSancion} ({self.FechaSancion})"