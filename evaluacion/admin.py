from django.contrib import admin
from .models import *

# Register your models here.

# -- INLINE ADMIN --
class ActividadInline(admin.StackedInline):
    model = Actividad
    extra = 3
    fields = ("Titulo","Descripcion","Tipo","Materia","Profesor","FechaEntrega","Porcentaje",)
    show_change_link = True
    verbose_name_plural = "Actividades"


# -- PRINCIPAL ADMIN --
@admin.register(TipoActividad)
class TipoActividadAdmin(admin.ModelAdmin):
    list_display = ["Nombre","Descripcion","created_at","updated_at","created_by","updated_by",]

@admin.register(Semestre)
class SemestreAdmin(admin.ModelAdmin):
    list_display = ["Nombre","FechaInicio","FechaFin","Estado","created_at","updated_at","created_by","updated_by",]

    fields = ("Nombre","FechaInicio","FechaFin","Estado",)

    inlines = [ActividadInline]

@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    list_display = ["Titulo","Descripcion","Tipo","Materia","Profesor","Semestre","FechaEntrega","Porcentaje","Estado","created_at","updated_at","created_by","updated_by",]

@admin.register(NotaActividad)
class NotaActividadAdmin(admin.ModelAdmin):
    list_display = ["Actividad","Alumno","Nota","Observaciones","FechaRegistro","created_at","updated_at","created_by","updated_by",]