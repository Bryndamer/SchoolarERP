from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Alumno(models.Model):

    GENERO_CHOICES = (
        (1, "Masculino"),
        (2, "Feminino"),
        (3, "39 Tipos de Gay"),
    )

    Codigo = models.CharField(max_length=25)
    Nombre = models.CharField(max_length=150)
    Apellido = models.CharField(max_length=150)
    FechaNacimiento = models.DateField()
    Estado = models.BooleanField(default=True)
    Genero = models.IntegerField(choices=GENERO_CHOICES)
    Promedio = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

class Departamento(models.Model):
    Nombre = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

class Municipio(models.Model):
    Nombre = models.CharField(max_length=100)
    Departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE, verbose_name="Departamento")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

class Familiar(models.Model):

    PARENTESCO_CHOICES = (
        (1, "Mamá"),
        (2, "Papá"),
        (3, "Herman@"),
        (4, "Abuel@"),
        (5, "Ti@"),
        (6, "Otro"),
    )

    Nombre = models.CharField(max_length=100)
    Apellido = models.CharField(max_length=100)
    Parentesco = models.IntegerField(choices=PARENTESCO_CHOICES)
    Contacto = models.CharField(max_length=20)
    Correo = models.EmailField(unique=True)
    Municipio = models.ForeignKey(Municipio, on_delete=models.CASCADE, verbose_name="Municipio")
    Direccion = models.TextField()
    Alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE, verbose_name="Alumno")
    ViveAlumno = models.BooleanField(default=False, verbose_name="¿Vive con el Alumno?")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

class DireccionAlumno(models.Model):
    Municipio = models.ForeignKey(Municipio, on_delete=models.CASCADE, verbose_name="Municipio")
    Alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE, verbose_name="Alumno")
    Direccion = models.TextField()
    Telefono = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

class DocumentoAlumno(models.Model):

    TIPO_DOCUMENTO = (
        (1, "Partida de Nacimiento"),
        (2, "Certificado"),
        (3, "Condiciones Medicas"),
        (4, "Permisos"),
        (5, "Otros"),
    )

    Alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE, verbose_name="Alumno")
    Titulo = models.CharField(max_length=150)
    TipoDocumento = models.IntegerField()
    Descripcion = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)