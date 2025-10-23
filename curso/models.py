from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Curso(models.Model):

    NIVEL_CHOICES = (
        (1, 'Básico'),
        (2, 'Medio'),
        (3, 'Avanzado')
    )
    ESTADO_CHOICES = (
        (1, 'Activo'),
        (2, 'Inactivo'),
        (3, 'Finalizado')
    )

    Nombre = models.CharField(max_length=100)
    Descripcion = models.TextField(blank=True, null=True)
    Nivel = models.IntegerField(choices=NIVEL_CHOICES)
    AnioAcademico = models.IntegerField()
    Estado = models.IntegerField(choices=ESTADO_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.Nombre} ({self.AnioAcademico})"

class Materia(models.Model):

    ESTADO_CHOICES = (
        (1, 'Activa'),
        (2, 'Inactiva')
    )

    Nombre = models.CharField(max_length=100)
    Descripcion = models.TextField(blank=True, null=True)
    Curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='materias')
    Estado = models.IntegerField(choices=ESTADO_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.Nombre} - {self.Curso.Nombre}"
