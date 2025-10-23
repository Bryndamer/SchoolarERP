from django.contrib import admin
from django.urls import path, reverse
from django.utils.html import format_html

from .admin_views import dashboard_alumnos
from .models import *
from sancion.models import SancionAlumno
from finanza.models import Pago

# Register your models here.

# -- INLINE ADMIN --
class FamiliarInline(admin.StackedInline):
    model = Familiar
    extra = 1
    fields = ("Nombre","Apellido","Parentesco","Contacto","Correo","Municipio","Direccion","ViveAlumno",)
    show_change_link = True
    verbose_name_plural = "Familiares"

class DireccionAlumnoInline(admin.TabularInline):
    model = DireccionAlumno
    extra = 1
    fields = ("Municipio","Alumno","Direccion","Telefono",)
    show_change_link = True
    verbose_name_plural = "Direcciones de Alumno"

class DocumentoAlumnoInline(admin.TabularInline):
    model = DocumentoAlumno
    extra = 1
    fields = ("Alumno","Titulo","TipoDocumento","Descripcion",)
    show_change_link = True
    verbose_name_plural = "Documentos"

class MunicipioInline(admin.TabularInline):
    model = Municipio
    extra = 1
    fields = ("Nombre",)
    show_change_link = True
    verbose_name_plural = "Municipios"

class SancionAlumnoInline(admin.TabularInline):
    model = SancionAlumno
    extra = 1
    fields = ("TipoSancion","Materia","FechaSancion","Observacion",)
    show_change_link = True
    verbose_name_plural = "Sanciones"

class PagoInline(admin.TabularInline):
    model = Pago
    extra = 1
    fields = ("Concepto","Monto","FechaPago","Estado","MetodoPago",)
    show_change_link = True
    verbose_name_plural = "Pagos"


# -- ADMIN PRINCIPAL --
@admin.register(Alumno)
class AlumnoAdmin(admin.ModelAdmin):
    list_display = ["Codigo","Nombre","Apellido","ver_dashboard","FechaNacimiento","Estado","Genero","Promedio","created_at","updated_at","created_by","updated_by",]

    fields = ("Codigo","Nombre","Apellido","FechaNacimiento","Estado","Genero","Promedio")

    inlines = [DocumentoAlumnoInline, DireccionAlumnoInline, FamiliarInline, SancionAlumnoInline, PagoInline]

    def ver_dashboard(self, obj):
        url = reverse("admin:dashboard_alumnos")
        return format_html('<a href="{}">Dashboard Alumno</>', url)

    ver_dashboard.short_description = "Dashboard"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path("dashboard/", self.admin_site.admin_view(dashboard_alumnos), name="dashboard_alumnos"),
        ]
        return custom_urls + urls

@admin.register(Departamento)
class DepartamentoAdmin(admin.ModelAdmin):
    list_display = ["Nombre","created_at","updated_at","created_by","updated_by",]

    fields = ("Nombre",)

    inlines = [MunicipioInline]

@admin.register(Municipio)
class MunicipioAdmin(admin.ModelAdmin):
    list_display = ["Nombre","Departamento","created_at","updated_at","created_by","updated_by",]

@admin.register(Familiar)
class FamiliarAdmin(admin.ModelAdmin):
    list_display = ["Nombre","Apellido","Parentesco","Contacto","Correo","Municipio","Direccion","Alumno","ViveAlumno","created_at","updated_at","created_by","updated_by",]

    fieldsets = (
        ("Informacion Familiar", {
            "fields": ("Nombre","Apellido","Contacto","Correo","Municipio","Direccion",)
        }),
        ("Relacion Familiar", {
            "fields": ("Parentesco", "ViveAlumno","Alumno",)
        })
    )

@admin.register(DireccionAlumno)
class DireccionAlumnoAdmin(admin.ModelAdmin):
    list_display = ["Municipio","Alumno","Direccion","Telefono","created_at","updated_at","created_by","updated_by",]

@admin.register(DocumentoAlumno)
class DocumentoAlumnoAdmin(admin.ModelAdmin):
    list_display = ["Alumno","Titulo","TipoDocumento","Descripcion","created_at","updated_at","created_by","updated_by",]
