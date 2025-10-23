from django.db import models
from django.contrib.auth.models import User

# Create your models here.
from curso.models import Materia, Curso
from alumno.models import Municipio

class Profesor(models.Model):
    GENERO_CHOICES = (
        (1, "Masculino"),
        (2, "Feminino"),
        (3, "39 Tipos de Gay"),
    )
    ESTADO_CHOICES = (
        (1, "Activo"),
        (2, "Inactivo"),
        (3, "Suspendido"),
        (4, "Incapacitado"),
        (5, "Temporal"),
        (6, "Otro"),
    )
    Nombre = models.CharField(max_length=100)
    Apellido = models.CharField(max_length=100)
    Email = models.EmailField(unique=True)
    Telefono = models.CharField(max_length=20)
    FechaNacimiento = models.DateField()
    Genero = models.IntegerField(choices=GENERO_CHOICES)
    Municipio = models.ForeignKey(Municipio, on_delete=models.CASCADE, verbose_name="Municipio")
    Direccion = models.TextField()
    Estado = models.IntegerField(choices=ESTADO_CHOICES)
    FechaIngreso = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.Nombre} {self.Apellido}"

class Especialidad(models.Model):
    Nombre = models.CharField(max_length=100)
    Descripcion = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.Nombre

class ProfesorEspecialidad(models.Model):
    Profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE)
    Especialidad = models.ForeignKey(Especialidad, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.Profesor} - {self.Especialidad}"

class Contrato(models.Model):

    TIPO_CONTRATO_CHOICES = (
        (1, 'Temporal'),
        (2, 'Permanente'),
        (3, 'Por horas')
    )

    Profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE)
    TipoContrato = models.IntegerField(choices=TIPO_CONTRATO_CHOICES)
    FechaInicio = models.DateField()
    FechaFin = models.DateField(blank=True, null=True)
    Salario = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Contrato de {self.Profesor} ({self.TipoContrato})"

class AsignacionMateria(models.Model):
    ESTADO_CHOICES = (
        (1, 'Activo'),
        (2, 'Finalizado')
    )
    Profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE)
    Materia = models.ForeignKey(Materia, on_delete=models.CASCADE)
    Curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    FechaAsignacion = models.DateField()
    Estado = models.IntegerField(choices=ESTADO_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return f"{self.Profesor} - {self.Materia} ({self.Curso})"

class HorarioProfesor(models.Model):
    DIA_CHOICES = (
        (0, 'Lunes'),
        (1, 'Martes'),
        (2, 'Miércoles'),
        (3, 'Jueves'),
        (4, 'Viernes'),
        (5, 'Sábado'),
        (6, 'Domingo')
    )
    Profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE)
    DiaSemana = models.IntegerField(choices=DIA_CHOICES)
    HoraInicio = models.TimeField()
    HoraFinal = models.TimeField()
    Materia = models.ForeignKey(Materia, on_delete=models.CASCADE)
    Curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    Aula = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.Profesor} - {self.DiaSemana} {self.HoraInicio}-{self.HoraFinal}"

class EvaluacionDocente(models.Model):
    Profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE)
    Fecha = models.DateField()
    Evaluador = models.CharField(max_length=100)
    Puntaje = models.DecimalField(max_digits=5, decimal_places=2)
    Observaciones = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Evaluación de {self.Profesor} - {self.Fecha}"