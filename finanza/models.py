from django.db import models
from django.contrib.auth.models import User

from alumno.models import Alumno

# Create your models here.
class Institucion(models.Model):

    TIPO_INSTITUCION_CHOICES = (
        (1, "ONG"),
        (2, "Gobierno"),
        (3, "Empresa Privada"),
        (4, "Propia"),
        (5, "Otros"),
    )

    Nombre = models.CharField(max_length=150)
    Descripcion = models.TextField()
    Tipo = models.IntegerField(choices=TIPO_INSTITUCION_CHOICES)
    Estado = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

class ContactoInstitucion(models.Model):
    Nombre = models.CharField(max_length=150)
    HoraInicio = models.TimeField()
    HoraFinal = models.TimeField()
    Descripcion = models.TextField()
    Institucion = models.ForeignKey(Institucion, on_delete=models.CASCADE, verbose_name="Institucion")
    Estado = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

class Beca(models.Model):
    Nombre = models.CharField(max_length=150)
    Descripcion = models.TextField()
    Institucion = models.ForeignKey(Institucion, on_delete=models.CASCADE, verbose_name="Institucion")
    Estado = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

class BecaAlumno(models.Model):
    Alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE, verbose_name="Alumno")
    Beca = models.ForeignKey(Beca, on_delete=models.CASCADE, verbose_name="Beca")
    FechaInicio = models.DateField()
    FechaFinal = models.DateField()
    Estado = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)

class Pago(models.Model):

    CONCEPTO_CHOICES = (
        (1, "Mensualidad"),
        (2, "Matricula"),
        (3, "Materiales"),
        (4, "Excursion"),
        (5, "Otro"),
    )
    ESTADO_PAGO_CHOICES = (
        (1, "Pagado"),
        (2, "Pendiente"),
        (3, "Vencido"),
        (4, "Otro"),
    )
    METODO_PAGO_CHOICES = (
        (1, "Efectivo"),
        (2, "Tarjeta de Credito"),
        (3, "Tarjeta de Debito"),
        (4, "Transferencia Bancaria"),
        (5, "Wallet Virtual"),
        (6, "Otro"),
    )

    Alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE, verbose_name="Alumno")
    Concepto = models.IntegerField(choices=CONCEPTO_CHOICES, null=True, blank=True)
    Monto = models.FloatField()
    FechaPago = models.DateTimeField()
    Estado = models.IntegerField(choices=ESTADO_PAGO_CHOICES)
    MetodoPago = models.IntegerField(choices=METODO_PAGO_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='created_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
    updated_by = models.ForeignKey(User, related_name='updated_%(class)s_set', on_delete=models.SET_NULL, null=True, blank=True)
