from django.urls import path
from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from .models import Alumno
from sancion.models import SancionAlumno

@staff_member_required
def dashboard_alumnos(request):
    alumnos = Alumno.objects.all()
    # Aquí traemos sanciones agrupadas por alumno
    sanciones_por_alumno = (
        SancionAlumno.objects
        .select_related('Alumno', 'TipoSancion')
        .order_by('Alumno')
    )
    
    # Conteo de sanciones por alumno
    conteo_sanciones = {}
    for sancion in sanciones_por_alumno:
        conteo_sanciones.setdefault(sancion.Alumno.id, []).append(sancion)

    context = {
        "alumnos": alumnos,
        "conteo_sanciones": conteo_sanciones,
    }
    return render(request, "admin/dashboard_alumnos.html", context)
