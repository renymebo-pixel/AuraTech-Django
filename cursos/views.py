from django.shortcuts import render
from .models import Curso 

# Cambia el nombre de 'registros' a 'cursos' para que coincida con tu URL
def cursos(request):
    # Traemos los datos de la base de datos
    cursos_db = Curso.objects.all() 
    
    # Enviamos los datos al template
    # IMPORTANTE: El nombre del archivo debe ser exacto a como está en tu carpeta
    return render(request, "cursos/cursos.html", {'cursos': cursos_db})