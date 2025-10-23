from django.contrib import admin
from .models import *

# Register your models here.

# -- INLINE ADMIN --
class ContactoInstitucionInline(admin.StackedInline):
    model = ContactoInstitucion
    extra = 1
    fields = ("Nombre","HoraInicio","HoraFinal","Descripcion","Estado",)
    show_change_link = True
    verbose_name_plural = "Contactos"

class BecaInline(admin.TabularInline):
    model = Beca
    extra = 1
    fields = ("Nombre","Descripcion","Estado",)
    show_change_link = True
    verbose_name_plural = "Becas"


# -- PRINCIPAL ADMIN --
@admin.register(Institucion)
class InstitucionAdmin(admin.ModelAdmin):
    list_display = ["Nombre","Descripcion","Tipo","Estado","created_at","updated_at","created_by","updated_by",]

    fields = ("Nombre","Descripcion","Tipo","Estado",)

    inlines = [ContactoInstitucionInline, BecaInline]

@admin.register(ContactoInstitucion)
class ContactoInstitucionAdmin(admin.ModelAdmin):
    list_display = ["Nombre","HoraInicio","HoraFinal","Descripcion","Institucion","Estado","created_at","updated_at","created_by","updated_by",]

@admin.register(Beca)
class BecaAdmin(admin.ModelAdmin):
    list_display = ["Nombre","Descripcion","Institucion","Estado","created_at","updated_at","created_by","updated_by",]

@admin.register(BecaAlumno)
class BecaAlumnoAdmin(admin.ModelAdmin):
    list_display = ["Alumno","Beca","FechaInicio","FechaFinal","Estado","created_at","updated_at","created_by","updated_by",]

@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ["Alumno","Concepto","Monto","FechaPago","Estado","MetodoPago","created_at","updated_at","created_by","updated_by",]
