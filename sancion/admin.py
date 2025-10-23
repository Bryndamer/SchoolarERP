from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(TipoSancion)
class TipoSancionAdmin(admin.ModelAdmin):
    list_display = ["Nombre","Descripcion","Severidad","Estado","created_at","updated_at","created_by","updated_by",]

@admin.register(SancionAlumno)
class SancionAlumnoAdmin(admin.ModelAdmin):
    list_display = ["Alumno","TipoSancion","Materia","FechaSancion","Observacion","created_at","updated_at","created_by","updated_by",]
