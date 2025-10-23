from django.contrib import admin
from .models import *

# Register your models here.
# -- INLINE ADMIN --
class ProfesorEspecialidadInline(admin.TabularInline):
    model = ProfesorEspecialidad
    extra = 1
    fields = ("Especialidad",)
    show_change_link = True
    verbose_name_plural = "Especialidades"

class ContratoInline(admin.TabularInline):
    model = Contrato
    extra = 1
    fields = ("TipoContrato","FechaInicio","FechaFin","Salario",)
    show_change_link = True
    verbose_name_plural = "Contratos"

class AsignacionMateriaInline(admin.TabularInline):
    model = AsignacionMateria
    extra = 1
    fields = ("Materia","Curso","FechaAsignacion","Estado",)
    show_change_link = True
    verbose_name_plural = "Materias"

class HorarioProfesorInline(admin.TabularInline):
    model = HorarioProfesor
    extra = 7
    fields = ("DiaSemana","HoraInicio","HoraFinal","Materia","Curso","Aula",)
    show_change_link = True
    verbose_name_plural = "Horarios"


# -- PRINCIPAL ADMIN --
@admin.register(Profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = ["Nombre","Apellido","Email","Telefono","FechaNacimiento","Genero","Municipio","Direccion","Estado","FechaIngreso","created_at","updated_at","created_by","updated_by",]

    fields = ("Nombre","Apellido","Email","Telefono","FechaNacimiento","Genero","Municipio","Direccion","Estado","FechaIngreso",)

    inlines = [ProfesorEspecialidadInline, ContratoInline, AsignacionMateriaInline, HorarioProfesorInline]

@admin.register(Especialidad)
class EspecialidadAdmin(admin.ModelAdmin):
    list_display = ["Nombre","Descripcion","created_at","updated_at","created_by","updated_by",]

@admin.register(ProfesorEspecialidad)
class ProfesorEspecialidadAdmin(admin.ModelAdmin):
    list_display = ["Profesor","Especialidad","created_at","updated_at","created_by","updated_by",]

@admin.register(Contrato)
class ContratoAdmin(admin.ModelAdmin):
    list_display = ["Profesor","TipoContrato","FechaInicio","FechaFin","Salario","created_at","updated_at","created_by","updated_by",]

@admin.register(AsignacionMateria)
class AsignacionMateriaAdmin(admin.ModelAdmin):
    list_display = ["Profesor","Materia","Curso","FechaAsignacion","Estado","created_at","updated_at","created_by","updated_by",]

@admin.register(HorarioProfesor)
class HorarioProfesorAdmin(admin.ModelAdmin):
    list_display = ["Profesor","DiaSemana","HoraInicio","HoraFinal","Materia","Curso","Aula","created_at","updated_at","created_by","updated_by",]

@admin.register(EvaluacionDocente)
class EvaluacionDocenteAdmin(admin.ModelAdmin):
    list_display = ["Profesor","Fecha","Evaluador","Puntaje","Observaciones","created_at","updated_at","created_by","updated_by",]
