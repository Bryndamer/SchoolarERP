from django.contrib import admin
from .models import *

# Register your models here.

# -- INLINE ADMIN --
class MateriaInline(admin.TabularInline):
    model = Materia
    extra = 3
    fields = ("Nombre","Descripcion","Estado",)
    show_change_link = True
    verbose_name_plural = "Materias"

# -- PRINCIPAL ADMIN --
@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ["Nombre","Descripcion","Nivel","AnioAcademico","Estado","created_at","updated_at","created_by","updated_by",]

    fields = ("Nombre","Descripcion","Nivel","AnioAcademico","Estado",)

    inlines = [MateriaInline]

@admin.register(Materia)
class MateriaAdmin(admin.ModelAdmin):
    list_display = ["Nombre","Descripcion","Curso","Estado","created_at","updated_at","created_by","updated_by",]
